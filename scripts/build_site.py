#!/usr/bin/env python3
"""Build a searchable static GitHub Pages catalog from catalog.json and records/*/record.json.

Single source of truth: all views (index.html, data.json, pubs.bib, feed.xml) are derived
purely from structured repository records using the Python standard library.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import pathlib
import re
import shutil
import xml.etree.ElementTree as ET
from collections import Counter
from typing import Any

REPO_URL = "https://github.com/queelius/research-records"
SITE_URL = "https://queelius.github.io/research-records/"
ORCID_URL = "https://orcid.org/0000-0001-6443-9897"
DATE_RE = re.compile(r"(?<!\d)(\d{4}(?:-\d{2}(?:-\d{2})?)?)(?!\d)")
NON_PUBLIC_VISIBILITIES = frozenset({"anonymous", "private", "unlisted", "hidden", "draft"})


def is_pages_public(cat_entry: dict[str, Any], raw: dict[str, Any]) -> bool:
    """Return True iff the record is authorized for the public GitHub Pages site.

    Any record explicitly marked anonymous, private, unlisted, hidden, draft,
    `anonymous: true`, or `pages_publish: false` (in either catalog.json or
    record.json) is strictly excluded from all public site artifacts.
    """
    for src in (cat_entry, raw):
        if src.get("pages_publish") is False:
            return False
        if src.get("anonymous") is True:
            return False
        vis = src.get("visibility")
        if vis is not None:
            norm = str(vis).strip().lower()
            if norm in NON_PUBLIC_VISIBILITIES or norm != "public":
                return False
    return True


def extract_authors(record: dict[str, Any]) -> list[dict[str, str]]:
    """Normalize author(s) from either `authors` (list) or legacy singular `author`."""
    raw = record.get("authors")
    if raw is None and record.get("author") is not None:
        raw = [record["author"]]
    if isinstance(raw, (str, dict)):
        raw = [raw]
    out: list[dict[str, str]] = []
    for item in raw or []:
        if isinstance(item, str):
            out.append({"name": item})
        elif isinstance(item, dict):
            name = item.get("name") or item.get("canonical_name") or "Alexander Richard Towell"
            entry: dict[str, str] = {"name": str(name)}
            if item.get("orcid"):
                entry["orcid"] = str(item["orcid"])
            if item.get("affiliation"):
                entry["affiliation"] = str(item["affiliation"])
            out.append(entry)
    if not out:
        out.append({"name": "Alexander Richard Towell", "orcid": "0000-0001-6443-9897"})
    return out


def extract_summary(record: dict[str, Any]) -> str:
    """Extract a clean human-readable summary/claim from any record variant."""
    for key in ("summary", "claim"):
        val = record.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()

    contrib = record.get("contribution")
    if isinstance(contrib, dict):
        if isinstance(contrib.get("claim"), str) and contrib["claim"].strip():
            return contrib["claim"].strip()
        if isinstance(contrib.get("summary"), str) and contrib["summary"].strip():
            return contrib["summary"].strip()
    elif isinstance(contrib, str) and contrib.strip():
        return contrib.strip()

    claims = record.get("claims")
    if isinstance(claims, list) and claims:
        parts: list[str] = []
        for c in claims[:3]:
            if isinstance(c, str) and c.strip():
                parts.append(c.strip())
            elif isinstance(c, dict):
                st = c.get("statement") or c.get("claim") or c.get("summary")
                if isinstance(st, str) and st.strip():
                    parts.append(st.strip())
        if parts:
            return " ".join(parts)

    return str(record.get("title") or record.get("id") or "")


def _first_date(*values: Any) -> str | None:
    for v in values:
        if not v:
            continue
        m = DATE_RE.search(str(v))
        if m:
            return m.group(1)
    return None


def extract_publication_info(record: dict[str, Any]) -> dict[str, Any]:
    """Extract primary DOI, concept DOI, version, date, venue, and companion/consolidated DOIs."""
    pub = record.get("publication") if isinstance(record.get("publication"), dict) else {}
    arch = record.get("archival_status") if isinstance(record.get("archival_status"), dict) else {}
    cit = record.get("citation") if isinstance(record.get("citation"), dict) else {}
    lt = record.get("lifecycle_tracker") if isinstance(record.get("lifecycle_tracker"), dict) else {}

    version_doi = pub.get("version_doi") or arch.get("version_doi")
    concept_doi = pub.get("concept_doi") or arch.get("concept_doi") or cit.get("concept_doi")
    external_doi = pub.get("doi") or (cit.get("doi") if not version_doi else None)
    primary_doi = version_doi or external_doi
    # An earlier edition's failure must not suppress the current DOI.
    edition = pub if pub.get("version_doi") else arch
    resolution = edition.get("doi_resolution")
    unresolved = bool(
        version_doi
        and isinstance(resolution, dict)
        and resolution.get("status") == "unresolved"
        and resolution.get("resolver") == f"https://doi.org/{version_doi}"
    )

    version = pub.get("version") or arch.get("version") or cit.get("version")

    # Determine date (prefer archive/publication date, then disclosure, then venue events, then indexed_on)
    disc_date = None
    pd = record.get("public_disclosure") or record.get("first_public_disclosure")
    if isinstance(pd, dict):
        disc_date = pd.get("date")
    elif isinstance(record.get("public_disclosures"), list) and record["public_disclosures"]:
        first_pd = record["public_disclosures"][0]
        if isinstance(first_pd, dict):
            disc_date = first_pd.get("date") or first_pd.get("timestamp")

    last_event_date = None
    venue_events = lt.get("venue_events")
    if isinstance(venue_events, list) and venue_events:
        last_event_date = venue_events[-1].get("date")

    last_history_date = None
    hist = record.get("history")
    if isinstance(hist, list) and hist:
        last_h = hist[-1]
        if isinstance(last_h, dict):
            last_history_date = last_h.get("at") or last_h.get("date")

    ver_date = None
    ver = record.get("verification")
    if isinstance(ver, dict):
        ver_date = ver.get("date") or ver.get("verified_at")

    date = _first_date(
        pub.get("archive_publication_date"),
        pub.get("publication_date"),
        pub.get("published_at"),
        pub.get("first_public_formalization_date"),
        arch.get("publication_date"),
        pub.get("resubmitted_on"),
        pub.get("submitted_on"),
        disc_date,
        last_event_date,
        last_history_date,
        ver_date,
        record.get("indexed_on"),
        cit.get("year"),
    )
    year = int(date[:4]) if date and date[:4].isdigit() else None

    doi_url = f"https://doi.org/{primary_doi}" if primary_doi else None
    urls = (pub.get("zenodo_record"), pub.get("url"), arch.get("url"), doi_url, cit.get("url"))
    # A missing archive URL must not recreate the unavailable DOI link.
    url = next((link for link in urls if link and not (unresolved and link == doi_url)), None)

    venue = pub.get("venue") or pub.get("journal") or cit.get("venue")
    if not venue and isinstance(venue_events, list) and venue_events:
        # Pick the most recent non-Zenodo venue if any
        for ev in reversed(venue_events):
            vname = ev.get("venue")
            if vname and "zenodo" not in vname.lower():
                venue = vname
                break

    consolidated_dois: list[dict[str, str]] = []
    for alt in pub.get("consolidated_concept_deposits") or []:
        if isinstance(alt, dict) and alt.get("latest_version_doi"):
            consolidated_dois.append({
                "doi": str(alt["latest_version_doi"]),
                "concept_doi": str(alt.get("concept_doi") or ""),
                "date": str(alt.get("publication_date") or ""),
                "title": str(alt.get("title") or ""),
            })

    companion_dois: list[dict[str, str]] = []
    for comp in pub.get("companion_archives") or []:
        if isinstance(comp, dict) and comp.get("latest_version_doi"):
            companion_dois.append({
                "doi": str(comp["latest_version_doi"]),
                "concept_doi": str(comp.get("concept_doi") or ""),
                "date": str(comp.get("publication_date") or ""),
                "title": str(comp.get("title") or ""),
            })

    return {
        "primary_doi": primary_doi,
        "doi_unresolved": unresolved,
        "version_doi": version_doi,
        "concept_doi": concept_doi,
        "external_doi": external_doi if external_doi != version_doi else None,
        "version": str(version) if version is not None else None,
        "date": date,
        "year": year,
        "url": url,
        "venue": venue,
        "consolidated_dois": consolidated_dois,
        "companion_dois": companion_dois,
    }


def is_formal_verified(record: dict[str, Any]) -> bool:
    """Derive structurally whether the record includes machine-checked formal proofs (e.g., Lean 4)."""
    ss = record.get("scientific_status") if isinstance(record.get("scientific_status"), dict) else {}
    rev = record.get("review") if isinstance(record.get("review"), dict) else {}
    ver = record.get("verification") if isinstance(record.get("verification"), dict) else {}
    scope = record.get("mathematical_scope")
    if isinstance(scope, dict) and scope.get("formal_proof") is True:
        return True
    if ss.get("formal_verification") is True or rev.get("formal_verification") is True:
        return True
    if ver.get("formal_kernel_proof") is True:
        return True
    if record.get("formal_targets") or record.get("formal_target"):
        return True
    ctype = str(record.get("contribution_type") or "").lower()
    title = str(record.get("title") or "").lower()
    if "lean" in ctype or "lean 4" in title or "formalization" in ctype:
        return True
    return False


def is_peer_reviewed(record: dict[str, Any]) -> bool:
    """Derive structurally whether the work is accepted/published in a peer-reviewed venue."""
    ss = record.get("scientific_status") if isinstance(record.get("scientific_status"), dict) else {}
    hpr = ss.get("human_peer_review")
    if hpr is True or hpr == "peer_reviewed_venue_accepted_or_published":
        return True
    lt = record.get("lifecycle_tracker") if isinstance(record.get("lifecycle_tracker"), dict) else {}
    lt_status = str(lt.get("status_as_of_2026_12_06") or "").lower()
    if lt_status in ("published", "in press"):
        # Distinguish peer-reviewed venues from theses
        if lt.get("kind") != "thesis":
            return True
    return False


def derive_status(record: dict[str, Any], pub_info: dict[str, Any]) -> tuple[str, str]:
    """Return (status_code, human_label) structurally derived from record fields."""
    lt = record.get("lifecycle_tracker") if isinstance(record.get("lifecycle_tracker"), dict) else {}
    lt_status = str(lt.get("status_as_of_2026_12_06") or "").lower()

    if is_peer_reviewed(record):
        if "in press" in lt_status:
            return ("in-press", "In press (peer-reviewed)")
        return ("peer-reviewed", "Peer-reviewed")
    if "under review" in lt_status:
        return ("under-review", "Under review")
    if "seeking venue" in lt_status:
        return ("seeking-venue", "Preprint (seeking venue)")
    if "retired" in lt_status:
        return ("retired", "Archived preprint (retired)")
    if lt.get("kind") == "thesis" or "thesis" in str(record.get("contribution_type") or "").lower():
        return ("thesis", "Thesis / MS project")
    if pub_info.get("primary_doi"):
        if is_formal_verified(record):
            return ("formalized", "Archived formalization (DOI)")
        return ("archived", "Archived (DOI)")
    return ("metadata-only", "Indexed (no DOI yet)")


def derive_category(record: dict[str, Any]) -> str:
    """Use explicit `category` when present; otherwise derive structurally from record fields."""
    if isinstance(record.get("category"), str) and record["category"].strip():
        return record["category"].strip()

    lt = record.get("lifecycle_tracker") if isinstance(record.get("lifecycle_tracker"), dict) else {}
    prog = str(lt.get("program") or "").lower()
    if "cognitive-mri" in prog:
        return "Cognitive MRI & AI conversation networks"
    if "masked" in prog or "coarsen" in prog:
        return "Masked series systems & coarsening at random"
    if "trapdoor" in prog or "encrypted" in prog:
        return "Encrypted search, trapdoor computing & Bernoulli model"

    if is_formal_verified(record):
        return "Formal verification & Lean 4 proofs"

    # Check structured keywords, title, contribution_type, and owning project
    bag = " ".join([
        str(record.get("id") or ""),
        str(record.get("title") or ""),
        str(record.get("contribution_type") or ""),
        " ".join(str(k) for k in (record.get("keywords") or [])),
        str((record.get("sources") or {}).get("owning_project") if isinstance(record.get("sources"), dict) else ""),
        str((record.get("source") or {}).get("owning_project") if isinstance(record.get("source"), dict) else ""),
    ]).lower()

    if any(t in bag for t in ("bayestar", "harv2020", "geomagnetic", "nih", "meteor", "bird", "migration", "bibliometric")):
        return "Empirical & observational studies"
    if any(t in bag for t in ("masked", "coarsen", "series system", "weibull", "reliability")):
        return "Masked series systems & coarsening at random"
    if any(t in bag for t in ("bernoulli", "cipher", "trapdoor", "encrypted", "gbfplus", "ribbon", "okvs", "prefix decoder", "amq", "hash", "codec-controlled", "retrieval")):
        return "Encrypted search, trapdoor computing & Bernoulli model"
    if any(t in bag for t in ("hnsw", "expert iteration", "dreamlog", "logic programming", "wake-sleep")):
        return "AI, search & systems"
    if any(t in bag for t in ("rado", "ramsey", "schur", "saturation", "sandpile", "zarankiewicz", "boolean", "hadamard", "sidorenko", "family", "connector", "tetrahedron", "coprime", "walsh", "cogirth", "davenport", "knot", "erdos", "sampling", "house of graphs", "hog-witness")):
        return "Combinatorics, number theory & discrete mathematics"
    return "Research records"


def bibtex_escape(text: str) -> str:
    """Escape characters that break BibTeX field values."""
    return (
        text.replace("\\", "\\\\")
        .replace("{", "\\{")
        .replace("}", "\\}")
        .replace("&", "\\&")
        .replace("%", "\\%")
        .replace("_", "\\_")
        .replace("\n", " ")
    )


def make_bibtex(entry: dict[str, Any]) -> str:
    """Generate a clean BibTeX entry from a normalized record."""
    rid = entry["id"]
    year = entry.get("year") or "n.d."
    cite_key = entry.get("cite_key")
    if not cite_key:
        slug = re.sub(r"[^a-z0-9]+", "", rid.lower())[:28]
        first_last = entry["authors"][0]["name"].split()[-1].lower()
        first_last = re.sub(r"[^a-z]+", "", first_last) or "towell"
        cite_key = f"{first_last}{year}{slug}"

    status = entry["status_code"]
    if status == "thesis":
        btype = "mastersthesis"
    elif status in ("peer-reviewed", "in-press") and entry.get("venue"):
        btype = "inproceedings"
    else:
        btype = "misc"

    authors_bib = " and ".join(a["name"] for a in entry["authors"])
    fields = [
        ("author", authors_bib),
        ("title", "{" + bibtex_escape(entry["title"]) + "}"),
        ("year", str(year)),
    ]
    if btype == "mastersthesis":
        fields.append(("school", "Southern Illinois University Edwardsville"))
    elif entry.get("venue"):
        key = "booktitle" if btype == "inproceedings" else "howpublished"
        fields.append((key, bibtex_escape(entry["venue"])))
    elif entry.get("version_doi"):
        fields.append(("publisher", "Zenodo"))

    if entry.get("version"):
        fields.append(("version", bibtex_escape(str(entry["version"]))))
    if entry.get("primary_doi"):
        fields.append(("doi", entry["primary_doi"]))
    if entry.get("url"):
        fields.append(("url", entry["url"]))

    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in fields)
    return f"@{btype}{{{cite_key},\n{body}\n}}"


def normalize_record(cat_entry: dict[str, Any], raw: dict[str, Any]) -> dict[str, Any]:
    """Produce a normalized, UI-ready dictionary for one record."""
    rid = str(cat_entry["id"])
    title = str(raw.get("title") or rid).strip()
    authors = extract_authors(raw)
    summary = extract_summary(raw)
    pub_info = extract_publication_info(raw)
    status_code, status_label = derive_status(raw, pub_info)
    category = derive_category(raw)

    lt = raw.get("lifecycle_tracker") if isinstance(raw.get("lifecycle_tracker"), dict) else {}
    keywords = [str(k) for k in (raw.get("keywords") or []) if str(k).strip()]

    entry: dict[str, Any] = {
        "id": rid,
        "title": title,
        "authors": authors,
        "summary": summary,
        "category": category,
        "contribution_type": str(raw.get("contribution_type") or ""),
        "status_code": status_code,
        "status_label": status_label,
        "peer_reviewed": is_peer_reviewed(raw),
        "formal_verified": is_formal_verified(raw),
        "date": pub_info["date"],
        "year": pub_info["year"],
        "primary_doi": pub_info["primary_doi"],
        "doi_unresolved": pub_info["doi_unresolved"],
        "version_doi": pub_info["version_doi"],
        "concept_doi": pub_info["concept_doi"],
        "external_doi": pub_info["external_doi"],
        "version": pub_info["version"],
        "url": pub_info["url"],
        "venue": pub_info["venue"],
        "keywords": keywords,
        "consolidated_dois": pub_info["consolidated_dois"],
        "companion_dois": pub_info["companion_dois"],
        "pubs_status": lt.get("status_as_of_2026_12_06"),
        "pubs_url": lt.get("record_url"),
        "cite_key": lt.get("cite_key") or (raw.get("citation") or {}).get("cite_key"),
        "page_url": f"records/{rid}/",
        "page_json_url": f"records/{rid}/record.json",
        "record_github_url": f"{REPO_URL}/tree/main/records/{rid}",
        "readme_github_url": f"{REPO_URL}/blob/main/{cat_entry['readme']}",
        "json_github_url": f"{REPO_URL}/blob/main/{cat_entry['metadata']}",
    }
    entry["bibtex"] = make_bibtex(entry)
    return entry


def build_atom_feed(records: list[dict[str, Any]], generated_at: str) -> str:
    """Build a valid Atom 1.0 XML feed sorted newest-first."""
    ns = "http://www.w3.org/2005/Atom"
    ET.register_namespace("", ns)
    feed = ET.Element(f"{{{ns}}}feed")
    ET.SubElement(feed, f"{{{ns}}}id").text = SITE_URL
    ET.SubElement(feed, f"{{{ns}}}title").text = "Research Records — Alexander Richard Towell"
    ET.SubElement(feed, f"{{{ns}}}updated").text = generated_at

    link_self = ET.SubElement(feed, f"{{{ns}}}link")
    link_self.set("href", SITE_URL + "feed.xml")
    link_self.set("rel", "self")
    link_alt = ET.SubElement(feed, f"{{{ns}}}link")
    link_alt.set("href", SITE_URL)
    link_alt.set("rel", "alternate")

    author = ET.SubElement(feed, f"{{{ns}}}author")
    ET.SubElement(author, f"{{{ns}}}name").text = "Alexander Richard Towell"
    ET.SubElement(author, f"{{{ns}}}uri").text = ORCID_URL

    for rec in records:
        ent = ET.SubElement(feed, f"{{{ns}}}entry")
        ET.SubElement(ent, f"{{{ns}}}id").text = rec["record_github_url"]
        ET.SubElement(ent, f"{{{ns}}}title").text = rec["title"]
        lnk = ET.SubElement(ent, f"{{{ns}}}link")
        lnk.set("href", rec.get("url") or rec["readme_github_url"])
        d = rec.get("date") or "2026-01-01"
        if len(d) == 4:
            iso = f"{d}-01-01T00:00:00Z"
        elif len(d) == 7:
            iso = f"{d}-01T00:00:00Z"
        else:
            iso = f"{d}T00:00:00Z"
        ET.SubElement(ent, f"{{{ns}}}updated").text = iso
        ET.SubElement(ent, f"{{{ns}}}summary").text = rec["summary"]
        cat_el = ET.SubElement(ent, f"{{{ns}}}category")
        cat_el.set("term", rec["category"])

    return '<?xml version="1.0" encoding="utf-8"?>\n' + ET.tostring(feed, encoding="unicode") + "\n"


def render_html(payload: dict[str, Any]) -> str:
    """Render a self-contained, accessible, instant-search static HTML page."""
    # Escape </script> inside embedded JSON safely
    embedded_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    total = payload["stats"]["total"]
    with_doi = payload["stats"]["with_doi"]
    peer_rev = payload["stats"]["peer_reviewed"]
    formal = payload["stats"]["formal_verified"]
    updated_display = html.escape(payload["generated_at"][:10])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Research Records — Alexander Richard Towell</title>
  <meta name="description" content="Searchable catalog of {total} research publications, preprints, formal proofs, and reproducible archives by Alexander Richard Towell (ORCID 0000-0001-6443-9897).">
  <link rel="alternate" type="application/atom+xml" title="Research Records Atom Feed" href="feed.xml">
  <style>
    :root {{
      --bg: #fafafa;
      --surface: #ffffff;
      --surface-2: #f3f4f6;
      --border: #e2e8f0;
      --text: #111827;
      --muted: #4b5563;
      --accent: #1d4ed8;
      --accent-soft: #eff6ff;
      --badge-green-bg: #dcfce7;
      --badge-green-fg: #166534;
      --badge-blue-bg: #dbeafe;
      --badge-blue-fg: #1e40af;
      --badge-amber-bg: #fef3c7;
      --badge-amber-fg: #92400e;
      --badge-purple-bg: #f3e8ff;
      --badge-purple-fg: #6b21a8;
      --badge-gray-bg: #f3f4f6;
      --badge-gray-fg: #374151;
      --shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
      --radius: 10px;
    }}
    @media (prefers-color-scheme: dark) {{
      :root {{
        --bg: #0b0f17;
        --surface: #111827;
        --surface-2: #1f2937;
        --border: #263244;
        --text: #f3f4f6;
        --muted: #9ca3af;
        --accent: #60a5fa;
        --accent-soft: #172554;
        --badge-green-bg: #052e16;
        --badge-green-fg: #86efac;
        --badge-blue-bg: #172554;
        --badge-blue-fg: #93c5fd;
        --badge-amber-bg: #451a03;
        --badge-amber-fg: #fcd34d;
        --badge-purple-bg: #3b0764;
        --badge-purple-fg: #d8b4fe;
        --badge-gray-bg: #1f2937;
        --badge-gray-fg: #d1d5db;
        --shadow: 0 1px 3px rgba(0, 0, 0, 0.35);
      }}
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, Helvetica, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }}
    a {{ color: var(--accent); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    .wrap {{ max-width: 1120px; margin: 0 auto; padding: 28px 20px 64px; }}
    header {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-end;
      gap: 16px;
      padding-bottom: 20px;
      border-bottom: 1px solid var(--border);
    }}
    h1 {{ margin: 0 0 6px; font-size: 1.85rem; letter-spacing: -0.02em; }}
    .subtitle {{ margin: 0; color: var(--muted); font-size: 0.96rem; max-width: 720px; }}
    .header-links {{ display: flex; flex-wrap: wrap; gap: 10px; font-size: 0.88rem; }}
    .header-links a {{
      padding: 6px 11px;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: var(--surface);
      color: var(--text);
    }}
    .header-links a:hover {{ border-color: var(--accent); text-decoration: none; }}

    .stats {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 12px;
      margin: 20px 0;
    }}
    .stat {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 12px 16px;
      box-shadow: var(--shadow);
    }}
    .stat-num {{ font-size: 1.5rem; font-weight: 700; line-height: 1.2; }}
    .stat-lbl {{ font-size: 0.82rem; color: var(--muted); }}

    .controls {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px;
      box-shadow: var(--shadow);
      margin-bottom: 18px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }}
    .search-row {{
      display: grid;
      grid-template-columns: 1fr auto auto auto;
      gap: 10px;
    }}
    @media (max-width: 820px) {{
      .search-row {{ grid-template-columns: 1fr 1fr; }}
      .search-row input {{ grid-column: 1 / -1; }}
    }}
    input[type="search"], select {{
      font: inherit;
      font-size: 0.94rem;
      padding: 9px 12px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: var(--bg);
      color: var(--text);
    }}
    input[type="search"]:focus, select:focus {{
      outline: 2px solid var(--accent);
      outline-offset: 1px;
    }}
    .chips {{ display: flex; flex-wrap: wrap; gap: 7px; }}
    .chip {{
      font: inherit;
      font-size: 0.82rem;
      padding: 5px 10px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--surface-2);
      color: var(--text);
      cursor: pointer;
    }}
    .chip.active {{
      background: var(--accent);
      border-color: var(--accent);
      color: #ffffff;
    }}
    .results-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 12px;
      font-size: 0.9rem;
      color: var(--muted);
    }}
    .btn-link {{
      background: none;
      border: none;
      color: var(--accent);
      cursor: pointer;
      font: inherit;
      padding: 0;
    }}
    .btn-link:hover {{ text-decoration: underline; }}

    .list {{ display: flex; flex-direction: column; gap: 12px; }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px 18px;
      box-shadow: var(--shadow);
    }}
    .card-top {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 12px;
      flex-wrap: wrap;
    }}
    .card-title {{ margin: 0; font-size: 1.07rem; font-weight: 650; line-height: 1.35; }}
    .card-meta {{
      margin: 5px 0 8px;
      font-size: 0.86rem;
      color: var(--muted);
      display: flex;
      flex-wrap: wrap;
      gap: 6px 14px;
    }}
    .badges {{ display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 9px; }}
    .badge {{
      display: inline-flex;
      align-items: center;
      font-size: 0.76rem;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 999px;
      background: var(--badge-gray-bg);
      color: var(--badge-gray-fg);
    }}
    .badge.green {{ background: var(--badge-green-bg); color: var(--badge-green-fg); }}
    .badge.blue {{ background: var(--badge-blue-bg); color: var(--badge-blue-fg); }}
    .badge.amber {{ background: var(--badge-amber-bg); color: var(--badge-amber-fg); }}
    .badge.purple {{ background: var(--badge-purple-bg); color: var(--badge-purple-fg); }}
    .summary {{ margin: 0 0 10px; font-size: 0.92rem; color: var(--text); }}
    .actions {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px 12px;
      font-size: 0.84rem;
    }}
    .btn-sm {{
      font: inherit;
      font-size: 0.8rem;
      padding: 4px 9px;
      border-radius: 6px;
      border: 1px solid var(--border);
      background: var(--surface-2);
      color: var(--text);
      cursor: pointer;
    }}
    .btn-sm:hover {{ border-color: var(--accent); }}
    details.extra {{ margin-top: 10px; font-size: 0.85rem; color: var(--muted); }}
    details.extra summary {{ cursor: pointer; color: var(--accent); user-select: none; }}
    .kw-list {{ display: flex; flex-wrap: wrap; gap: 5px; margin-top: 8px; }}
    .kw {{
      font-size: 0.75rem;
      padding: 2px 7px;
      border-radius: 5px;
      background: var(--surface-2);
      color: var(--muted);
      cursor: pointer;
    }}
    .kw:hover {{ color: var(--accent); }}
    pre.bib {{
      margin: 8px 0 0;
      padding: 10px;
      border-radius: 8px;
      background: var(--surface-2);
      overflow-x: auto;
      font-size: 0.78rem;
      color: var(--text);
    }}
    .empty {{
      text-align: center;
      padding: 48px 20px;
      color: var(--muted);
      background: var(--surface);
      border: 1px dashed var(--border);
      border-radius: var(--radius);
    }}
    footer {{
      margin-top: 40px;
      padding-top: 16px;
      border-top: 1px solid var(--border);
      font-size: 0.84rem;
      color: var(--muted);
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <div>
        <h1>Research Records</h1>
        <p class="subtitle">
          Public, citable research contributions, preprints, peer-reviewed papers, and formal proofs by
          <strong>Alexander Richard Towell</strong>
          (<a href="{ORCID_URL}">ORCID 0000-0001-6443-9897</a>, SIUE),
          derived automatically from structured Git records.
        </p>
      </div>
      <nav class="header-links" aria-label="Catalog exports and links">
        <a href="pubs.bib" download>BibTeX (.bib)</a>
        <a href="data.json">JSON API</a>
        <a href="feed.xml">Atom Feed</a>
        <a href="llms.txt">llms.txt</a>
        {"" if payload.get("omit_github_links") else f'<a href="{REPO_URL}">GitHub Repo</a>'}
      </nav>
    </header>

    <section class="stats" aria-label="Catalog summary">
      <div class="stat"><div class="stat-num">{total}</div><div class="stat-lbl">Total records</div></div>
      <div class="stat"><div class="stat-num">{with_doi}</div><div class="stat-lbl">With persistent DOI</div></div>
      <div class="stat"><div class="stat-num">{peer_rev}</div><div class="stat-lbl">Peer-reviewed / in press</div></div>
      <div class="stat"><div class="stat-num">{formal}</div><div class="stat-lbl">Machine-checked (Lean)</div></div>
    </section>

    <section class="controls" aria-label="Search and filter records">
      <div class="search-row">
        <input id="q" type="search" placeholder="Search titles, claims, DOIs, keywords, venues, authors..." aria-label="Search research records">
        <select id="status" aria-label="Filter by status">
          <option value="">All statuses</option>
          <option value="peer-reviewed-any">Peer-reviewed / In press</option>
          <option value="under-review">Under review</option>
          <option value="formal-only">Machine-checked (Lean)</option>
          <option value="has-doi">Has DOI</option>
          <option value="archived">Archived (Zenodo DOI)</option>
          <option value="seeking-venue">Seeking venue</option>
          <option value="thesis">Thesis / MS project</option>
          <option value="retired">Retired preprint</option>
          <option value="metadata-only">Indexed (no DOI yet)</option>
        </select>
        <select id="year" aria-label="Filter by year">
          <option value="">All years</option>
        </select>
        <select id="sort" aria-label="Sort order">
          <option value="date-desc">Newest first</option>
          <option value="date-asc">Oldest first</option>
          <option value="title-asc">Title A–Z</option>
        </select>
      </div>
      <div id="cat-chips" class="chips" role="group" aria-label="Filter by category"></div>
    </section>

    <div class="results-bar">
      <span id="result-count">Loading records...</span>
      <div>
        <button id="copy-visible-bib" class="btn-link" type="button">Copy BibTeX for shown records</button>
        &middot;
        <button id="reset-filters" class="btn-link" type="button">Reset filters</button>
      </div>
    </div>

    <main id="results" class="list" aria-live="polite"></main>

    <footer>
      <span>Generated automatically from <code>catalog.json</code> and <code>records/*/record.json</code> on {updated_display}.</span>
      <span>A DOI identifies an archived version; peer review and formal verification are marked explicitly on each record.</span>
    </footer>
  </div>

  <script id="catalog-data" type="application/json">{embedded_json}</script>
  <script>
  (() => {{
    const DATA = JSON.parse(document.getElementById("catalog-data").textContent);
    const RECORDS = DATA.records;

    const qInput = document.getElementById("q");
    const statusSel = document.getElementById("status");
    const yearSel = document.getElementById("year");
    const sortSel = document.getElementById("sort");
    const chipsEl = document.getElementById("cat-chips");
    const listEl = document.getElementById("results");
    const countEl = document.getElementById("result-count");
    const resetBtn = document.getElementById("reset-filters");
    const copyVisibleBtn = document.getElementById("copy-visible-bib");

    let activeCategory = "";
    let lastVisible = RECORDS;

    // Precompute lowercase search text per record
    for (const r of RECORDS) {{
      r._hay = [
        r.id,
        r.title,
        r.summary,
        r.category,
        r.contribution_type,
        r.venue || "",
        r.primary_doi || "",
        r.concept_doi || "",
        r.status_label,
        ...(r.keywords || []),
        ...(r.authors || []).map(a => a.name),
        ...(r.consolidated_dois || []).map(x => x.doi + " " + x.concept_doi),
        ...(r.companion_dois || []).map(x => x.doi + " " + x.title),
      ].join(" ").toLowerCase();
    }}

    // Populate year filter
    const years = [...new Set(RECORDS.map(r => r.year).filter(Boolean))].sort((a, b) => b - a);
    for (const y of years) {{
      const opt = document.createElement("option");
      opt.value = String(y);
      opt.textContent = String(y);
      yearSel.appendChild(opt);
    }}

    // Populate category chips with counts
    const catCounts = new Map();
    for (const r of RECORDS) {{
      catCounts.set(r.category, (catCounts.get(r.category) || 0) + 1);
    }}
    const cats = [...catCounts.entries()].sort((a, b) => b[1] - a[1]);

    function renderChips() {{
      chipsEl.innerHTML = "";
      const mkChip = (label, value, count) => {{
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "chip" + (activeCategory === value ? " active" : "");
        btn.textContent = count !== undefined ? `${{label}} (${{count}})` : label;
        btn.addEventListener("click", () => {{
          activeCategory = value;
          renderChips();
          syncUrlAndRender();
        }});
        return btn;
      }};
      chipsEl.appendChild(mkChip("All", "", RECORDS.length));
      for (const [c, n] of cats) {{
        chipsEl.appendChild(mkChip(c, c, n));
      }}
    }}

    function esc(s) {{
      return String(s ?? "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
    }}

    function badgeClass(r) {{
      if (r.status_code === "peer-reviewed" || r.status_code === "in-press") return "green";
      if (r.formal_verified) return "purple";
      if (r.status_code === "under-review") return "amber";
      if (r.primary_doi) return "blue";
      return "";
    }}

    function copyText(text, btn) {{
      const orig = btn.textContent;
      navigator.clipboard.writeText(text).then(() => {{
        btn.textContent = "Copied!";
        setTimeout(() => {{ btn.textContent = orig; }}, 1400);
      }}).catch(() => {{
        btn.textContent = "Copy failed";
        setTimeout(() => {{ btn.textContent = orig; }}, 1400);
      }});
    }}

    function filterRecords() {{
      const rawQ = qInput.value.trim().toLowerCase();
      const terms = rawQ ? rawQ.split(/\\s+/) : [];
      const st = statusSel.value;
      const yr = yearSel.value;

      let out = RECORDS.filter(r => {{
        if (activeCategory && r.category !== activeCategory) return false;
        if (yr && String(r.year || "") !== yr) return false;
        if (st === "peer-reviewed-any" && !r.peer_reviewed) return false;
        else if (st === "formal-only" && !r.formal_verified) return false;
        else if (st === "has-doi" && !r.primary_doi) return false;
        else if (st && !["peer-reviewed-any", "formal-only", "has-doi"].includes(st) && r.status_code !== st) return false;
        for (const t of terms) {{
          if (!r._hay.includes(t)) return false;
        }}
        return true;
      }});

      const mode = sortSel.value;
      out = [...out].sort((a, b) => {{
        if (mode === "title-asc") return a.title.localeCompare(b.title);
        const da = a.date || "0000-00-00";
        const db = b.date || "0000-00-00";
        if (da !== db) return mode === "date-asc" ? da.localeCompare(db) : db.localeCompare(da);
        return a.title.localeCompare(b.title);
      }});
      return out;
    }}

    function renderList() {{
      const items = filterRecords();
      lastVisible = items;
      countEl.textContent = `Showing ${{items.length}} of ${{RECORDS.length}} records`;
      if (!items.length) {{
        listEl.innerHTML = `<div class="empty">No matching records. Try broadening your search or resetting filters.</div>`;
        return;
      }}

      const frag = document.createDocumentFragment();
      for (const r of items) {{
        const card = document.createElement("article");
        card.className = "card";
        card.id = "rec-" + r.id;

        const authorsHtml = r.authors.map(a =>
          a.orcid ? `${{esc(a.name)}}` : esc(a.name)
        ).join(", ");

        const titleHref = r.url || r.page_url;
        const shortSum = r.summary.length > 340 ? r.summary.slice(0, 340).replace(/\\s+\\S*$/, "") + "..." : r.summary;

        const badges = [];
        badges.push(`<span class="badge ${{badgeClass(r)}}">${{esc(r.status_label)}}</span>`);
        if (r.formal_verified && r.status_code !== "formalized") {{
          badges.push(`<span class="badge purple">Lean 4 verified</span>`);
        }}
        badges.push(`<span class="badge">${{esc(r.category)}}</span>`);
        if (r.venue) {{
          badges.push(`<span class="badge">${{esc(r.venue)}}</span>`);
        }}

        const links = [];
        if (r.doi_unresolved) {{
          links.push(`<span>Edition ${{esc(r.primary_doi)}} (DOI unresolved)</span>`);
        }} else if (r.primary_doi) {{
          links.push(`<a href="https://doi.org/${{encodeURIComponent(r.primary_doi)}}">DOI: ${{esc(r.primary_doi)}}</a>`);
        }}
        if (r.concept_doi && r.concept_doi !== r.primary_doi) {{
          links.push(`<a href="https://doi.org/${{encodeURIComponent(r.concept_doi)}}">Concept DOI</a>`);
        }}
        links.push(`<a href="${{esc(r.page_url)}}">Details</a>`);
        links.push(`<a href="${{esc(r.page_json_url)}}">JSON</a>`);
        if (!DATA.omit_github_links) {{
          links.push(`<a href="${{esc(r.readme_github_url)}}">GitHub README</a>`);
        }}
        if (r.pubs_url && !DATA.omit_github_links) {{
          links.push(`<a href="${{esc(r.pubs_url)}}">pubs (${{esc(r.pubs_status || "tracked")}})</a>`);
        }}

        let extraHtml = "";
        if (r.summary.length > 340) {{
          extraHtml += `<p style="margin:8px 0;color:var(--text)">${{esc(r.summary)}}</p>`;
        }}
        if (r.consolidated_dois && r.consolidated_dois.length) {{
          extraHtml += `<div style="margin-top:6px"><strong>Consolidated Zenodo deposits:</strong> ` +
            r.consolidated_dois.map(x => `<a href="https://doi.org/${{encodeURIComponent(x.doi)}}">${{esc(x.doi)}}</a> (${{esc(x.date)}})`).join(", ") +
            `</div>`;
        }}
        if (r.companion_dois && r.companion_dois.length) {{
          extraHtml += `<div style="margin-top:6px"><strong>Companion archives:</strong> ` +
            r.companion_dois.map(x => `<a href="https://doi.org/${{encodeURIComponent(x.doi)}}">${{esc(x.doi)}}</a> — ${{esc(x.title)}}`).join("; ") +
            `</div>`;
        }}
        if (r.keywords && r.keywords.length) {{
          extraHtml += `<div class="kw-list">` +
            r.keywords.map(k => `<span class="kw" data-kw="${{esc(k)}}">#${{esc(k)}}</span>`).join("") +
            `</div>`;
        }}
        extraHtml += `<pre class="bib">${{esc(r.bibtex)}}</pre>`;

        card.innerHTML = `
          <div class="card-top">
            <h2 class="card-title"><a href="${{esc(titleHref)}}">${{esc(r.title)}}</a></h2>
          </div>
          <div class="card-meta">
            <span>${{authorsHtml}}</span>
            ${{r.date ? `<span>Date: ${{esc(r.date)}}</span>` : ""}}
            ${{r.version ? `<span>Version: ${{esc(r.version)}}</span>` : ""}}
            <span>ID: <code>${{esc(r.id)}}</code></span>
          </div>
          <div class="badges">${{badges.join("")}}</div>
          <p class="summary">${{esc(shortSum)}}</p>
          <div class="actions">
            ${{links.join(" &middot; ")}}
            <button type="button" class="btn-sm copy-bib">Copy BibTeX</button>
            ${{r.primary_doi ? `<button type="button" class="btn-sm copy-doi">Copy DOI</button>` : ""}}
          </div>
          <details class="extra">
            <summary>Details &amp; BibTeX</summary>
            ${{extraHtml}}
          </details>
        `;

        card.querySelector(".copy-bib").addEventListener("click", (e) => copyText(r.bibtex, e.currentTarget));
        const doiBtn = card.querySelector(".copy-doi");
        if (doiBtn) doiBtn.addEventListener("click", (e) => copyText(r.primary_doi, e.currentTarget));
        for (const kwEl of card.querySelectorAll(".kw")) {{
          kwEl.addEventListener("click", () => {{
            qInput.value = kwEl.dataset.kw;
            syncUrlAndRender();
          }});
        }}
        frag.appendChild(card);
      }}
      listEl.innerHTML = "";
      listEl.appendChild(frag);
    }}

    function syncUrlAndRender() {{
      const params = new URLSearchParams();
      if (qInput.value.trim()) params.set("q", qInput.value.trim());
      if (activeCategory) params.set("cat", activeCategory);
      if (statusSel.value) params.set("status", statusSel.value);
      if (yearSel.value) params.set("year", yearSel.value);
      if (sortSel.value !== "date-desc") params.set("sort", sortSel.value);
      const qs = params.toString();
      history.replaceState(null, "", qs ? "?" + qs : location.pathname);
      renderList();
    }}

    // Hydrate from URL query params
    const init = new URLSearchParams(location.search);
    if (init.get("q")) qInput.value = init.get("q");
    if (init.get("cat") && catCounts.has(init.get("cat"))) activeCategory = init.get("cat");
    if (init.get("status")) statusSel.value = init.get("status");
    if (init.get("year")) yearSel.value = init.get("year");
    if (init.get("sort")) sortSel.value = init.get("sort");

    qInput.addEventListener("input", syncUrlAndRender);
    statusSel.addEventListener("change", syncUrlAndRender);
    yearSel.addEventListener("change", syncUrlAndRender);
    sortSel.addEventListener("change", syncUrlAndRender);
    resetBtn.addEventListener("click", () => {{
      qInput.value = "";
      activeCategory = "";
      statusSel.value = "";
      yearSel.value = "";
      sortSel.value = "date-desc";
      renderChips();
      syncUrlAndRender();
    }});
    copyVisibleBtn.addEventListener("click", () => {{
      const allBib = lastVisible.map(r => r.bibtex).join("\\n\\n");
      copyText(allBib, copyVisibleBtn);
    }});

    renderChips();
    renderList();
  }})();
  </script>
</body>
</html>
"""


def build_llms_txt(payload: dict[str, Any]) -> str:
    """Build a machine-friendly llms.txt summary for agentic LLMs and crawlers."""
    st = payload["stats"]
    records = payload["records"]
    cat_counts = Counter(r["category"] for r in records)

    lines = [
        "# Research Records — Alexander Richard Towell",
        "",
        f"> Public, citable catalog of {st['total']} research publications, preprints, formal proofs, "
        f"and reproducible archives by Alexander Richard Towell (ORCID: 0000-0001-6443-9897, "
        f"Southern Illinois University Edwardsville). Updated {payload['generated_at']}.",
        "",
        "## Machine-Readable Endpoints",
        "",
        f"- [Full JSON catalog]({SITE_URL}data.json): all {st['total']} public records with normalized metadata, DOIs, statuses, categories, and BibTeX.",
        f"- [BibTeX bibliography]({SITE_URL}pubs.bib): ready-to-import BibTeX entries for every public record.",
        f"- [Atom feed]({SITE_URL}feed.xml): Atom 1.0 feed ordered newest-first.",
        f"- [Searchable web UI]({SITE_URL}): instant search and faceted filtering (supports `?q=...&cat=...&status=...&year=...`).",
        f"- Per-record static pages & JSON: `{SITE_URL}records/<id>/` and `{SITE_URL}records/<id>/record.json`.",
        "",
        "## Summary Statistics",
        "",
        f"- Public records: {st['total']}",
        f"- With persistent DOI: {st['with_doi']}",
        f"- Peer-reviewed / in press: {st['peer_reviewed']}",
        f"- Machine-checked formal proofs (Lean 4): {st['formal_verified']}",
        "",
        "## Citation and Verification Semantics",
        "",
        "- Cite the exact **version DOI** (`version_doi`) for specific archived snapshots; use `concept_doi` for evolving version families.",
        "- A Zenodo DOI identifies a durable archived snapshot; it does NOT imply external peer review, mathematical correctness, or novelty.",
        "- Check `peer_reviewed` (boolean), `formal_verified` (boolean), `status_code`, and `limitations` in each `record.json` to distinguish written proofs, formal kernel proofs, finite computation, AI review, and peer-reviewed publication.",
        "- Records marked `visibility: anonymous | private | unlisted` or `pages_publish: false` are excluded from this public site.",
        "",
        "## Categories",
        "",
    ]
    for cat_name, count in cat_counts.most_common():
        lines.append(f"- {cat_name}: {count}")

    lines.extend(["", "## Recent Public Records", ""])
    for rec in records[:25]:
        doi_part = f" (DOI: {rec['primary_doi']})" if rec.get("primary_doi") else ""
        date_part = f" [{rec['date']}]" if rec.get("date") else ""
        lines.append(f"- [{rec['title']}]({SITE_URL}records/{rec['id']}/){date_part}{doi_part} — {rec['status_label']}")

    return "\n".join(lines) + "\n"


def render_detail_html(entry: dict[str, Any], raw: dict[str, Any], *, omit_github_links: bool = False) -> str:
    """Render a self-contained static HTML detail page for a single public record."""
    title_esc = html.escape(entry["title"])
    authors_str = ", ".join(
        f"{html.escape(a['name'])} (ORCID {html.escape(a['orcid'])})" if a.get("orcid") else html.escape(a["name"])
        for a in entry["authors"]
    )
    meta_bits = [f"<strong>Authors:</strong> {authors_str}"]
    if entry.get("date"):
        meta_bits.append(f"<strong>Date:</strong> {html.escape(entry['date'])}")
    if entry.get("version"):
        meta_bits.append(f"<strong>Version:</strong> {html.escape(entry['version'])}")
    meta_bits.append(f"<strong>Status:</strong> {html.escape(entry['status_label'])}")
    meta_bits.append(f"<strong>Category:</strong> {html.escape(entry['category'])}")
    if entry.get("venue"):
        meta_bits.append(f"<strong>Venue:</strong> {html.escape(entry['venue'])}")
    if entry.get("primary_doi"):
        doi_e = html.escape(entry["primary_doi"])
        if entry.get("doi_unresolved"):
            meta_bits.append(f'<strong>Edition</strong> {doi_e} (DOI unresolved)')
        else:
            meta_bits.append(f'<strong>DOI:</strong> <a href="https://doi.org/{doi_e}">{doi_e}</a>')
    if entry.get("concept_doi") and entry.get("concept_doi") != entry.get("primary_doi"):
        cdoi_e = html.escape(entry["concept_doi"])
        meta_bits.append(f'<strong>Concept DOI:</strong> <a href="https://doi.org/{cdoi_e}">{cdoi_e}</a>')

    links = ['<a href="../../">&larr; All Research Records</a>', '<a href="record.json">Raw record.json</a>']
    if entry.get("url"):
        links.append(f'<a href="{html.escape(entry["url"])}">Primary Archive / Publication</a>')
    if not omit_github_links:
        links.append(f'<a href="{html.escape(entry["readme_github_url"])}">GitHub README</a>')
        if entry.get("pubs_url"):
            links.append(f'<a href="{html.escape(entry["pubs_url"])}">pubs tracker</a>')

    extra_sections: list[str] = []
    if entry.get("consolidated_dois"):
        items = "".join(
            f'<li><a href="https://doi.org/{html.escape(x["doi"])}">{html.escape(x["doi"])}</a>'
            f' ({html.escape(x["date"])}): {html.escape(x["title"])}</li>'
            for x in entry["consolidated_dois"]
        )
        extra_sections.append(f"<h2>Consolidated Zenodo Deposits</h2><ul>{items}</ul>")

    if entry.get("companion_dois"):
        items = "".join(
            f'<li><a href="https://doi.org/{html.escape(x["doi"])}">{html.escape(x["doi"])}</a>'
            f' ({html.escape(x["date"])}): {html.escape(x["title"])}</li>'
            for x in entry["companion_dois"]
        )
        extra_sections.append(f"<h2>Companion Archives</h2><ul>{items}</ul>")

    lims = raw.get("limitations")
    if isinstance(lims, list) and lims:
        items = "".join(f"<li>{html.escape(str(x))}</li>" for x in lims)
        extra_sections.append(f"<h2>Scope and Limitations</h2><ul>{items}</ul>")

    if entry.get("keywords"):
        kws = " ".join(f'<span class="kw">#{html.escape(k)}</span>' for k in entry["keywords"])
        extra_sections.append(f"<h2>Keywords</h2><p>{kws}</p>")

    bib_esc = html.escape(entry["bibtex"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title_esc} — Research Records</title>
  <meta name="description" content="{html.escape(entry['summary'][:240])}">
  <style>
    :root {{ --bg:#fafafa; --surface:#fff; --surface-2:#f3f4f6; --border:#e2e8f0; --text:#111827; --muted:#4b5563; --accent:#1d4ed8; }}
    @media (prefers-color-scheme: dark) {{
      :root {{ --bg:#0b0f17; --surface:#111827; --surface-2:#1f2937; --border:#263244; --text:#f3f4f6; --muted:#9ca3af; --accent:#60a5fa; }}
    }}
    body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Inter,sans-serif; background:var(--bg); color:var(--text); line-height:1.6; }}
    a {{ color:var(--accent); text-decoration:none; }} a:hover {{ text-decoration:underline; }}
    .wrap {{ max-width:860px; margin:0 auto; padding:28px 20px 56px; }}
    .nav {{ display:flex; flex-wrap:wrap; gap:12px; font-size:0.9rem; margin-bottom:20px; }}
    article {{ background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:24px; }}
    h1 {{ margin:0 0 12px; font-size:1.55rem; line-height:1.3; }}
    h2 {{ margin:22px 0 8px; font-size:1.05rem; }}
    ul.meta {{ list-style:none; padding:0; margin:0 0 16px; display:flex; flex-direction:column; gap:4px; font-size:0.92rem; color:var(--muted); }}
    pre {{ background:var(--surface-2); padding:12px; border-radius:8px; overflow-x:auto; font-size:0.82rem; }}
    .kw {{ display:inline-block; font-size:0.78rem; padding:2px 7px; margin:2px 4px 2px 0; border-radius:5px; background:var(--surface-2); color:var(--muted); }}
  </style>
</head>
<body>
  <div class="wrap">
    <nav class="nav">{" &middot; ".join(links)}</nav>
    <article>
      <h1>{title_esc}</h1>
      <ul class="meta">{"".join(f"<li>{b}</li>" for b in meta_bits)}</ul>
      <h2>Summary</h2>
      <p>{html.escape(entry["summary"])}</p>
      {"".join(extra_sections)}
      <h2>BibTeX</h2>
      <pre>{bib_esc}</pre>
    </article>
  </div>
</body>
</html>
"""


def build_site(
    repo_root: pathlib.Path,
    output_dir: pathlib.Path,
    *,
    omit_github_links: bool = False,
) -> dict[str, Any]:
    """Generate index.html, data.json, pubs.bib, feed.xml, llms.txt, and per-record pages into output_dir."""
    catalog_path = repo_root / "catalog.json"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))

    records: list[dict[str, Any]] = []
    public_raw_by_id: dict[str, dict[str, Any]] = {}
    seen_ids: set[str] = set()
    for cat_entry in catalog["records"]:
        rid = str(cat_entry["id"])
        if rid in seen_ids:
            raise ValueError(f"Duplicate record ID in catalog.json: {rid}")
        seen_ids.add(rid)
        meta_path = repo_root / cat_entry["metadata"]
        raw = json.loads(meta_path.read_text(encoding="utf-8"))
        if str(raw.get("id")) != rid:
            raise ValueError(f"Record ID mismatch in {meta_path}: {raw.get('id')} != {rid}")
        if not is_pages_public(cat_entry, raw):
            continue
        records.append(normalize_record(cat_entry, raw))
        public_raw_by_id[rid] = raw

    # Sort default order newest-first, then title A-Z
    records.sort(key=lambda r: (r.get("date") or "0000-00-00", r["title"]), reverse=True)

    generated_at = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    stats = {
        "total": len(records),
        "with_doi": sum(1 for r in records if r.get("primary_doi")),
        "peer_reviewed": sum(1 for r in records if r.get("peer_reviewed")),
        "formal_verified": sum(1 for r in records if r.get("formal_verified")),
    }
    payload = {
        "schema_version": 1,
        "title": catalog.get("title", "Research records"),
        "author_orcid": catalog.get("author_orcid", "0000-0001-6443-9897"),
        "generated_at": generated_at,
        "omit_github_links": omit_github_links,
        "stats": stats,
        "records": records,
    }

    output_dir.mkdir(parents=True, exist_ok=True)
    # Clean stale per-record outputs so newly hidden/anonymous records never linger
    records_out = output_dir / "records"
    if records_out.exists():
        shutil.rmtree(records_out)
    records_out.mkdir(parents=True, exist_ok=True)

    for rec in records:
        rid = rec["id"]
        rdir = records_out / rid
        rdir.mkdir(parents=True, exist_ok=True)
        (rdir / "record.json").write_text(
            json.dumps(public_raw_by_id[rid], indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        (rdir / "index.html").write_text(
            render_detail_html(rec, public_raw_by_id[rid], omit_github_links=omit_github_links),
            encoding="utf-8",
        )

    (output_dir / "data.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (output_dir / "pubs.bib").write_text("\n\n".join(r["bibtex"] for r in records) + "\n", encoding="utf-8")
    (output_dir / "feed.xml").write_text(build_atom_feed(records, generated_at), encoding="utf-8")
    (output_dir / "llms.txt").write_text(build_llms_txt(payload), encoding="utf-8")
    (output_dir / "index.html").write_text(render_html(payload), encoding="utf-8")
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build static GitHub Pages site from research-records.")
    parser.add_argument("--repo-root", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parent.parent)
    parser.add_argument("--output", type=pathlib.Path, default=pathlib.Path("site"))
    parser.add_argument(
        "--omit-github-links",
        action="store_true",
        default=os.environ.get("PRIVATE_REPO", "").lower() in ("1", "true", "yes"),
        help="Omit links to the GitHub repository (for private-repo + public-Pages setups).",
    )
    args = parser.parse_args(argv)
    payload = build_site(
        args.repo_root.resolve(),
        args.output.resolve(),
        omit_github_links=args.omit_github_links,
    )
    st = payload["stats"]
    print(
        f"Built site in {args.output}: {st['total']} public records "
        f"({st['with_doi']} DOI, {st['peer_reviewed']} peer-reviewed/in-press, {st['formal_verified']} Lean-verified)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
