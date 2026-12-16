# Prove2Me formalization collection

[Version 1.3.0](https://doi.org/10.5281/zenodo.25263868) · 16 December 2026 · [Download the ZIP](https://zenodo.org/records/25263868/files/prove2me-verified-collection-v1.3.0.zip?download=1) · [All editions](https://doi.org/10.5281/zenodo.23590810)

Alexander Richard Towell (queelius, [ORCID](https://orcid.org/0000-0001-6443-9897))
directed this collection of Lean formalizations. It records **941 accepted
submissions for 940 targets**. Prove2Me accepted the same proof twice for
one target. The archive includes 912 proofs and 13 disproofs with exact
Lean sources, full-type audits, transcripts and 796 platform modules.

## Find a result

Open `collection.json` in the ZIP and search for a theorem name or Prove2Me
ID. Each entry gives the formal target, source credit, acceptance dates,
submission IDs and file digests. For a complete packet, follow `files`
to the proof, audit and evidence. Read each claim with its hypotheses.
An accepted milestone can leave the larger problem open.

One coding theory target and fourteen Cook–Levin dependents have metadata
and hashes only. Their import chains contain material whose redistribution
terms remain unresolved. See `exclusions.json` for the affected targets.
The original archive material uses Apache-2.0. Fifteen inherited Lean files
retain MIT terms. See `component-licenses.json` and `NOTICE.md` for credits
and the applicable notices.

## Changes and verification

All 654 complete packets from [v1.2.0](versions/1.2.0/README.md) return
unchanged. The 271 additions include 41 recovered results. The
[Moreau consistency proof](https://prove2.me/theorems/4cbba069-5534-4b5e-9d85-84dd50de975b)
already appeared in v1.2.0. The earlier catalog entry described its status
at v1.1.0. The exact source location is in [the record](record.json).

A fresh Lean 4.33.1 replay and a second run from the distributed technical
files both passed all 925 audits and 796 module builds. After normalizing
paths, all 1,721 compiler logs matched. The runs used pinned Lean and Mathlib
caches. In the ZIP, `REPRODUCE.md` gives commands and `verification/`
contains the replay evidence. Deliberate proof corruption and an untrusted
axiom both failed verification.

The [publication receipt](publication.json) covers the three public downloads
and 7,839 ZIP entries. The ZIP contains 40,413,251 bytes and has SHA-256
`913676f1e234d99c4532331db14ca14fffc898615b1b9425461ddfd2b7849b19`. Its internal publication fields reflect
the earlier DOI reservation. Zenodo records publication on 2026-12-16.

Towell used substantial OpenAI Codex assistance with formalization,
recovery, verification and publication. Claude Code helped plan the
collection. Antigravity (Gemini) finalized v1.2.0. The original authors,
platform formalizers and proof contributors retain individual credit.
No mathematical novelty or independent human peer review is claimed.

## Citation and history

Use [CITATION.cff](CITATION.cff) for this edition. The focused publications
in `publication-links.json` retain their individual citations.

| Edition | Published | Complete packets | Metadata only | Earlier record |
|---|---|---:|---:|---|
| [1.2.0](https://doi.org/10.5281/zenodo.24888173) | 2026-12-06 | 654 | 1 | [Record](versions/1.2.0/record.json) |
| [1.1.0](https://doi.org/10.5281/zenodo.23606989) | 2026-10-23 | 354 | 3 | [Record](versions/1.1.0/record.json) |
| [1.0.0](https://doi.org/10.5281/zenodo.23590811) | 2026-10-23 | 288 | 3 | [Record](versions/1.0.0/record.json) |
