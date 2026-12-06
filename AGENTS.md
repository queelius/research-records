# Research records instructions

Read README.md, PUBLISHING.md, and the relevant record before making changes.
This repository is a public index and archive catalog, not the development
workspace or research queue for its source projects.

- Keep each record's structured facts in `records/<id>/record.json`.
  `catalog.json` locates records; README files explain the contribution.
- Keep proofs, code, experiment logs, failures, and open research questions
  in the owning project. Curate one central record per coherent contribution,
  reuse its stable ID, and add that ID and central URL to the project handoff.
  A complete partial contribution may belong to a still-open larger problem.
- Derive future search and summary views from the structured records. Do not
  maintain a second claim inventory or mirror every experiment here.
- Verify the exact statement, source pins, attribution, license, reproduction
  evidence, and publication authorization before adding a public artifact.
- Reuse existing Zenodo records. Create a new version for changed archived
  files; do not create a second concept record for the same contribution.
- Record original public disclosure, verification, upstream acceptance, and
  DOI publication as separate events. Do not infer one from another.
- Use Alexander Richard Towell's canonical name and ORCID from the global
  instructions. Credit predecessors and disclose substantial AI assistance.
- Never commit credentials, local configuration, private research logs,
  unrelated source files, or raw authenticated account responses.
- Keep archival payloads deterministic and record SHA-256 hashes. Verify a
  public download against the local artifact after publication.
- Do not silently replace a published archive. Preserve earlier versions
  and explain corrections in a linked successor.
- For metadata-only edits, parse all changed JSON, verify local links and
  hashes, and inspect the diff. For new software, add meaningful unit and
  integration tests. Run the relevant source checks before first archival
  publication; state exactly what those checks establish.

## Searchable GitHub Pages catalog, visibility, and auto-sync

- Pushing to `main` runs `.github/workflows/pages.yml`, which executes `make test`
  and `scripts/build_site.py` to publish the searchable static catalog at
  `https://queelius.github.io/research-records/` (`data.json`, `pubs.bib`,
  `feed.xml`, `llms.txt`, and per-record pages `records/<id>/`).
- **Visibility gating (`visibility` / `pages_publish`):** Records default to
  `"visibility": "public"`. Setting `"visibility": "anonymous"`, `"private"`,
  `"unlisted"`, `"hidden"`, `"draft"`, `"anonymous": true`, or
  `"pages_publish": false` in either `record.json` or `catalog.json` excludes
  the record from all generated GitHub Pages artifacts (HTML, JSON, BibTeX,
  Atom, `llms.txt`, and `site/records/`). Never commit truly private or
  double-blind material while the repository itself is public; keep those in
  private owning repos or `../pubs`. If the repository is made private (GitHub
  Pro), the workflow automatically sets `PRIVATE_REPO=true` and omits GitHub
  repository links from public Pages.
- **Makefile & systemd user timer:** Run `make test` before committing, `make build`
  or `make serve` to preview `site/` locally, `make sync-dry` / `make sync` for
  validated pull-rebase + commit + push, and `make start` / `make stop` /
  `make status` / `make logs` / `make restart` (`SYNC_INTERVAL=1h` default) to
  manage the `research-records-sync.timer` systemd user unit. Do WIP edits on a
  separate branch or commit atomically so the timer does not pick up partial work.
