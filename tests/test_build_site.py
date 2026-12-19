"""Unit and integration tests for scripts/build_site.py."""

from __future__ import annotations

import json
import pathlib
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import build_site  # noqa: E402


class TestExtractionHelpers(unittest.TestCase):
    def test_extract_authors_variants(self) -> None:
        self.assertEqual(
            build_site.extract_authors({"author": {"name": "Alex Towell", "orcid": "0000-0001-6443-9897"}}),
            [{"name": "Alex Towell", "orcid": "0000-0001-6443-9897"}],
        )
        self.assertEqual(
            build_site.extract_authors({"authors": ["Alice Smith", {"name": "Bob Jones", "affiliation": "SIUE"}]}),
            [{"name": "Alice Smith"}, {"name": "Bob Jones", "affiliation": "SIUE"}],
        )
        # Fallback when missing
        fallback = build_site.extract_authors({})
        self.assertEqual(fallback[0]["orcid"], "0000-0001-6443-9897")

    def test_extract_summary_variants(self) -> None:
        self.assertEqual(build_site.extract_summary({"summary": "  S  "}), "S")
        self.assertEqual(build_site.extract_summary({"claim": "C"}), "C")
        self.assertEqual(build_site.extract_summary({"contribution": {"claim": "CC"}}), "CC")
        self.assertEqual(build_site.extract_summary({"contribution": "CS"}), "CS")
        self.assertEqual(
            build_site.extract_summary({"claims": [{"statement": "A."}, {"claim": "B."}]}),
            "A. B.",
        )
        self.assertEqual(build_site.extract_summary({"title": "Fallback Title"}), "Fallback Title")

    def test_extract_publication_info_variants(self) -> None:
        rec = {
            "archival_status": {
                "version_doi": "10.5281/zenodo.99999999",
                "concept_doi": "10.5281/zenodo.99999998",
                "version": "1.2.0",
                "publication_date": "2026-11-01",
                "url": "https://zenodo.org/records/99999999",
            }
        }
        info = build_site.extract_publication_info(rec)
        self.assertEqual(info["primary_doi"], "10.5281/zenodo.99999999")
        self.assertEqual(info["concept_doi"], "10.5281/zenodo.99999998")
        self.assertEqual(info["year"], 2026)
        self.assertEqual(info["date"], "2026-11-01")

        # Timestamp in public_disclosures fallback
        rec2 = {
            "public_disclosures": [{"timestamp": "2026-10-20T15:06:45Z"}],
            "publication": {
                "consolidated_concept_deposits": [
                    {"latest_version_doi": "10.5281/zenodo.111", "concept_doi": "10.5281/zenodo.110", "publication_date": "2025-01-01", "title": "Old"}
                ],
                "companion_archives": [
                    {"latest_version_doi": "10.5281/zenodo.222", "concept_doi": "10.5281/zenodo.221", "publication_date": "2026-02-01", "title": "Code"}
                ],
            },
        }
        info2 = build_site.extract_publication_info(rec2)
        self.assertEqual(info2["date"], "2026-10-20")
        self.assertEqual(len(info2["consolidated_dois"]), 1)
        self.assertEqual(len(info2["companion_dois"]), 1)

    def test_unresolved_version_keeps_archive_and_concept_links(self) -> None:
        pub = {
            "version_doi": "10.5281/zenodo.42",
            "concept_doi": "10.5281/zenodo.40",
            "url": "https://zenodo.org/records/42",
            "doi_resolution": {"status": "unresolved", "resolver": "https://doi.org/10.5281/zenodo.42"},
        }
        for key in ("archival_status", "publication"):
            with self.subTest(key=key):
                raw = {"id": "x", "title": "X", key: pub}
                entry = build_site.normalize_record({"id": "x", "readme": "records/x/README.md", "metadata": "records/x/record.json"}, raw)
                page = build_site.render_detail_html(entry, raw)
                self.assertTrue(entry["doi_unresolved"])
                self.assertIn("10.5281/zenodo.42 (DOI unresolved)", page)
                self.assertNotIn('href="https://doi.org/10.5281/zenodo.42"', page)
                self.assertIn('href="https://doi.org/10.5281/zenodo.40"', page)
                self.assertIn('href="https://zenodo.org/records/42"', page)
                for event in (None, {}, {"status": "resolved"}, {"status": "unresolved", "resolver": "https://doi.org/10.5281/zenodo.41"}):
                    updated = {**raw, key: {**pub, "doi_resolution": event}}
                    self.assertFalse(build_site.extract_publication_info(updated)["doi_unresolved"])

    def test_unresolved_doi_cannot_become_the_primary_archive_link(self) -> None:
        doi = "10.5281/zenodo.42"
        resolver = f"https://doi.org/{doi}"
        edition = {"version_doi": doi, "doi_resolution": {"status": "unresolved", "resolver": resolver}}
        for key in ("archival_status", "publication"):
            for url in (None, resolver):
                with self.subTest(key=key, url=url):
                    raw = {key: {**edition, "url": url}}
                    self.assertIsNone(build_site.extract_publication_info(raw)["url"])
                    alternate = "https://zenodo.org/records/42"
                    raw["citation"] = {"url": alternate}
                    self.assertEqual(build_site.extract_publication_info(raw)["url"], alternate)
                    raw[key]["doi_resolution"] = {"status": "resolved", "resolver": resolver}
                    self.assertEqual(build_site.extract_publication_info(raw)["url"], resolver)

    def test_status_and_category_derivation(self) -> None:
        peer = {
            "id": "p1",
            "title": "T",
            "scientific_status": {"human_peer_review": "peer_reviewed_venue_accepted_or_published"},
            "lifecycle_tracker": {"status_as_of_2026_12_06": "in press", "program": "cognitive-mri"},
        }
        code, _ = build_site.derive_status(peer, {"primary_doi": None})
        self.assertEqual(code, "in-press")
        self.assertEqual(build_site.derive_category(peer), "Cognitive MRI & AI conversation networks")

        lean_rec = {
            "id": "l1",
            "title": "Lean 4 proof of X",
            "formal_targets": [{"theorem_name": "X"}],
        }
        self.assertTrue(build_site.is_formal_verified(lean_rec))
        code2, _ = build_site.derive_status(lean_rec, {"primary_doi": "10.5281/zenodo.1"})
        self.assertEqual(code2, "formalized")
        self.assertEqual(build_site.derive_category(lean_rec), "Formal verification & Lean 4 proofs")

        scoped = {"title": "Cylinder isomorphism", "mathematical_scope": {"formal_proof": True}}
        self.assertEqual(build_site.derive_status(scoped, {"primary_doi": "10.5281/zenodo.1"})[0], "formalized")
        scoped["mathematical_scope"]["formal_proof"] = False
        self.assertEqual(build_site.derive_status(scoped, {"primary_doi": "10.5281/zenodo.1"})[0], "archived")

        meta_only = {"id": "m1", "title": "Draft", "contribution_type": "note"}
        code3, _ = build_site.derive_status(meta_only, {"primary_doi": None})
        self.assertEqual(code3, "metadata-only")

    def test_bibtex_escaping_and_script_tag_safety(self) -> None:
        entry = {
            "id": "test-id",
            "title": "100% Exact & Safe_Title {v1}",
            "authors": [{"name": "Alexander Richard Towell"}],
            "year": 2026,
            "status_code": "peer-reviewed",
            "venue": "IEEE CloudCom & Friends",
            "primary_doi": "10.1109/test",
            "url": "https://doi.org/10.1109/test",
        }
        bib = build_site.make_bibtex(entry)
        self.assertTrue(bib.startswith("@inproceedings{towell2026testid,"))
        self.assertIn("100\\% Exact \\& Safe\\_Title \\{v1\\}", bib)

        payload = {
            "schema_version": 1,
            "title": "Test",
            "author_orcid": "0000-0001-6443-9897",
            "generated_at": "2026-12-06T00:00:00Z",
            "stats": {"total": 1, "with_doi": 1, "peer_reviewed": 1, "formal_verified": 0},
            "records": [{
                **entry,
                "summary": "Breakout </script><script>alert(1)</script>",
                "category": "Test",
                "contribution_type": "paper",
                "status_label": "Peer-reviewed",
                "peer_reviewed": True,
                "formal_verified": False,
                "date": "2026-12-06",
                "version_doi": None,
                "concept_doi": None,
                "external_doi": "10.1109/test",
                "version": None,
                "keywords": [],
                "consolidated_dois": [],
                "companion_dois": [],
                "pubs_status": None,
                "pubs_url": None,
                "cite_key": None,
                "record_github_url": "https://github.com/queelius/research-records/tree/main/records/test-id",
                "readme_github_url": "https://github.com/queelius/research-records/blob/main/records/test-id/README.md",
                "json_github_url": "https://github.com/queelius/research-records/blob/main/records/test-id/record.json",
                "bibtex": bib,
            }],
        }
        rendered = build_site.render_html(payload)
        self.assertNotIn("</script><script>alert(1)", rendered)
        self.assertIn("<\\/script>", rendered)


class TestBuildSiteIntegration(unittest.TestCase):
    def test_synthetic_repo_build_and_error_checks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            rec_dir = root / "records" / "sample-paper"
            rec_dir.mkdir(parents=True)
            (rec_dir / "README.md").write_text("# Sample\n", encoding="utf-8")
            (rec_dir / "record.json").write_text(
                json.dumps({
                    "schema_version": 1,
                    "id": "sample-paper",
                    "title": "A Sample Paper",
                    "authors": [{"name": "Alexander Richard Towell", "orcid": "0000-0001-6443-9897"}],
                    "summary": "Sample contribution summary.",
                    "publication": {
                        "state": "published",
                        "version": "1.0.0",
                        "version_doi": "10.5281/zenodo.123456",
                        "concept_doi": "10.5281/zenodo.123455",
                        "archive_publication_date": "2026-12-06",
                    },
                }),
                encoding="utf-8",
            )
            (root / "catalog.json").write_text(
                json.dumps({
                    "schema_version": 1,
                    "title": "Test Catalog",
                    "author_orcid": "0000-0001-6443-9897",
                    "records": [{
                        "id": "sample-paper",
                        "metadata": "records/sample-paper/record.json",
                        "readme": "records/sample-paper/README.md",
                    }],
                }),
                encoding="utf-8",
            )
            out = root / "site"
            payload = build_site.build_site(root, out)
            self.assertEqual(payload["stats"]["total"], 1)
            self.assertEqual(payload["stats"]["with_doi"], 1)
            for fname in ("index.html", "data.json", "pubs.bib", "feed.xml", "llms.txt", ".nojekyll"):
                self.assertTrue((out / fname).exists(), f"Missing {fname}")
            self.assertTrue((out / "records" / "sample-paper" / "index.html").exists())
            self.assertTrue((out / "records" / "sample-paper" / "record.json").exists())
            # Parse Atom feed XML
            tree = ET.fromstring((out / "feed.xml").read_text(encoding="utf-8"))
            self.assertTrue(tree.tag.endswith("feed"))
            self.assertIn("Research Records", (out / "llms.txt").read_text(encoding="utf-8"))

            # Visibility filtering: anonymous, private, unlisted, pages_publish=false must never leak
            hidden_cases = [
                ("anon-paper", {"visibility": "anonymous"}, {}),
                ("priv-paper", {"visibility": "private"}, {}),
                ("unlisted-paper", {"visibility": "unlisted"}, {}),
                ("nopages-paper", {"pages_publish": False}, {}),
                ("cat-hidden", {}, {"visibility": "anonymous"}),
                ("anon-flag", {"anonymous": True}, {}),
            ]
            cat_records = [{
                "id": "sample-paper",
                "metadata": "records/sample-paper/record.json",
                "readme": "records/sample-paper/README.md",
            }]
            for hid, rec_extra, cat_extra in hidden_cases:
                hdir = root / "records" / hid
                hdir.mkdir(parents=True)
                (hdir / "README.md").write_text(f"# {hid}\n", encoding="utf-8")
                (hdir / "record.json").write_text(
                    json.dumps({
                        "schema_version": 1,
                        "id": hid,
                        "title": f"SECRET_TITLE_{hid}",
                        "summary": f"SECRET_SUMMARY_{hid}",
                        **rec_extra,
                    }),
                    encoding="utf-8",
                )
                cat_records.append({
                    "id": hid,
                    "metadata": f"records/{hid}/record.json",
                    "readme": f"records/{hid}/README.md",
                    **cat_extra,
                })

            (root / "catalog.json").write_text(
                json.dumps({"schema_version": 1, "records": cat_records}),
                encoding="utf-8",
            )
            payload_filtered = build_site.build_site(root, out, omit_github_links=True)
            self.assertEqual(payload_filtered["stats"]["total"], 1)
            self.assertEqual([r["id"] for r in payload_filtered["records"]], ["sample-paper"])
            for artifact in ("index.html", "data.json", "pubs.bib", "feed.xml", "llms.txt"):
                txt = (out / artifact).read_text(encoding="utf-8")
                for hid, _, _ in hidden_cases:
                    self.assertNotIn(hid, txt, f"{hid} leaked into {artifact}")
                    self.assertNotIn(f"SECRET_TITLE_{hid}", txt, f"Title of {hid} leaked into {artifact}")
            for hid, _, _ in hidden_cases:
                self.assertFalse((out / "records" / hid).exists(), f"Detail dir created for hidden {hid}")
            # omit_github_links hides github repo link from header and detail page
            self.assertNotIn("GitHub Repo", (out / "index.html").read_text(encoding="utf-8"))
            self.assertNotIn("GitHub README", (out / "records" / "sample-paper" / "index.html").read_text(encoding="utf-8"))

            # Duplicate ID check
            (root / "catalog.json").write_text(
                json.dumps({
                    "schema_version": 1,
                    "records": [
                        {"id": "sample-paper", "metadata": "records/sample-paper/record.json", "readme": "records/sample-paper/README.md"},
                        {"id": "sample-paper", "metadata": "records/sample-paper/record.json", "readme": "records/sample-paper/README.md"},
                    ],
                }),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                build_site.build_site(root, out)

            # ID mismatch check
            (root / "catalog.json").write_text(
                json.dumps({
                    "schema_version": 1,
                    "records": [
                        {"id": "wrong-id", "metadata": "records/sample-paper/record.json", "readme": "records/sample-paper/README.md"},
                    ],
                }),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                build_site.build_site(root, out)

    def test_live_repository_build_completeness(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "site"
            payload = build_site.build_site(REPO_ROOT, out)
            catalog = json.loads((REPO_ROOT / "catalog.json").read_text(encoding="utf-8"))
            self.assertEqual(payload["stats"]["total"], len(catalog["records"]))
            self.assertGreaterEqual(payload["stats"]["total"], 103)

            for rec in payload["records"]:
                self.assertTrue(rec["id"])
                self.assertTrue(rec["title"])
                self.assertTrue(rec["authors"])
                self.assertTrue(rec["summary"], f"Empty summary for {rec['id']}")
                self.assertTrue(rec["date"], f"Missing date for {rec['id']}")
                self.assertNotEqual(rec["category"], "Research records", f"Fallback category for {rec['id']}")
                self.assertTrue(rec["bibtex"].startswith("@"))

            # Verify valid XML Atom feed and valid JSON data
            ET.fromstring((out / "feed.xml").read_text(encoding="utf-8"))
            data_roundtrip = json.loads((out / "data.json").read_text(encoding="utf-8"))
            self.assertEqual(len(data_roundtrip["records"]), len(catalog["records"]))
            html_out = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("Research Records", html_out)
            self.assertIn("catalog-data", html_out)
            self.assertIn("llms.txt", html_out)
            llms_out = (out / "llms.txt").read_text(encoding="utf-8")
            self.assertIn("https://queelius.github.io/research-records/data.json", llms_out)
            for rec in payload["records"]:
                self.assertTrue((out / "records" / rec["id"] / "index.html").is_file())
                self.assertTrue((out / "records" / rec["id"] / "record.json").is_file())

    def test_live_repository_catalog_and_readme_parity(self) -> None:
        catalog = json.loads((REPO_ROOT / "catalog.json").read_text(encoding="utf-8"))
        catalog_entries = catalog["records"]
        catalog_id_list = [entry["id"] for entry in catalog_entries]
        self.assertEqual(len(catalog_id_list), len(set(catalog_id_list)), "Duplicate IDs in catalog.json")

        catalog_ids = set(catalog_id_list)
        disk_ids = {p.name for p in (REPO_ROOT / "records").iterdir() if p.is_dir()}
        self.assertEqual(disk_ids, catalog_ids, "Mismatch between records/ directories and catalog.json")

        for entry in catalog_entries:
            self.assertTrue((REPO_ROOT / entry["metadata"]).is_file(), f"Missing metadata for {entry['id']}")
            self.assertTrue((REPO_ROOT / entry["readme"]).is_file(), f"Missing README for {entry['id']}")

        readme_text = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        readme_ids = set(re.findall(r"\(records/([a-z0-9-]+)/README\.md\)", readme_text))
        self.assertEqual(readme_ids, catalog_ids, "Mismatch between README.md record links and catalog.json")


if __name__ == "__main__":
    unittest.main()
