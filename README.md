# Needle — OSINT Investigation File: *Affaire Picard*

> A complete open-source intelligence (OSINT) investigation, from the client's mandate to a sourced final report, built on 42 archived pieces of evidence and an Obsidian mindmap.

![Markdown](https://img.shields.io/badge/Markdown-000000?style=flat&logo=markdown&logoColor=white)
![Obsidian](https://img.shields.io/badge/Obsidian-7C3AED?style=flat&logo=obsidian&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![OSINT](https://img.shields.io/badge/OSINT-investigation-2E7D32?style=flat)
![Epitech](https://img.shields.io/badge/Epitech-Bachelor%202028-0055A4?style=flat)

---

## Overview

**Needle** (from the assignment title *"Needle in a haystack"*) is the deliverable of a third-year security project at Epitech: an OSINT investigation carried out for a fictional client.

The client's mandate: her car is being used without her knowledge (unexplained diesel consumption, extra mileage, worn tyres, seat and radio settings changed, car parked elsewhere). The mechanic found no leak. The question is **who uses the car, why, and who knows about it**, using open sources only and the client's Mastodon account as the sole starting point.

The repository holds everything produced during the investigation:

- the **report delivered to the client** (Markdown + PDF);
- a **single consolidated report** (`report.md`) gathering the client report, the full investigation file, the evidence register and the mindmap export;
- an **Obsidian vault** (mindmap) with one note per person, account, piece of evidence and hypothesis;
- the **raw archived evidence** (API dumps, captures, git bundles, HTML pages, PDFs), indexed and dated.

The written material is in French.

## Features

- **Intelligence-cycle methodology** — tasking, collection, processing, analysis, dissemination, with nine explicit hypotheses (H1 to H9) each marked as established, probable, open or ruled out.
- **Evidence register P-01 to P-42** — every claim in the report points to a numbered piece of evidence giving what the source shows, the original URL, the collection method, the collection date, a confidence level and the archived file.
- **Four confidence levels** — *Established / Probable / Lead-Hypothesis / Ruled out*.
- **Account attribution rules** — each online account is linked to a person through at least two independent elements.
- **Obsidian mindmap** — notes for 8 people, 24 accounts, 42 pieces of evidence, 9 hypotheses and 7 methodology notes, plus a visual canvas (`Affaire Picard.canvas`).
- **Reproducible collection** — the generic form of every request and command used is documented in the report (section 11).
- **Ethical framework** — read-only collection, no contact with the people involved, no login to third-party accounts, no attacks or bypassing of protections (e.g. a CAPTCHA-protected document was deliberately not bypassed). Borderline cases and out-of-scope findings are flagged and kept out of the client report.
- **Dead ends documented** — leads that gave nothing (rabbit holes, decoys) are listed with the reason they were dropped.

## Techniques and tools

| Technique / tool | Used for |
|---|---|
| Mastodon public API (lookup, statuses, followers, following, edit history) | Collecting accounts without logging in; recovering earlier versions of edited posts |
| Wayback Machine (CDX API) | Recovering deleted posts and checking archived profiles |
| OpenStreetMap API v0.6 (changesets, osmChange, node history) | Places and times of map edits |
| Google Lens (reverse image search) | Geolocating photos, identifying a car model, detecting reused pictures |
| crt.sh and RDAP | Listing a domain's hosts through certificate transparency; domain registration date |
| Web IRC client + read-only Python websocket client (IRCv3 `CHATHISTORY`) | Reading channel history without sending messages |
| GitHub API + `git clone --mirror` / `git log -p` | Profiles, forks and commit history (including leaked data in old commits) |
| Sherlock | Username search across ~400 sites, every hit checked by hand |
| yt-dlp, ffprobe, ffmpeg, OpenCV | Comparing a video against its original (streams, spectrograms, audio fingerprint) |
| img2pdf, screenshots | Archiving pages and documents |

## Tech stack

- **Markdown** — reports, evidence index and investigation log
- **Obsidian** (Markdown notes + JSON Canvas) — mindmap
- **PDF** — final report delivered to the client
- **Python** — small helper scripts kept as evidence (e.g. `evidence/10_divers/script_dump_mastodon.py` for the Mastodon export)
- **HTML / JSON / XML** — raw archived sources (web pages, API responses, OSM changesets)

## Project structure

```
needle/
├── report.md                  # Single consolidated report (graded deliverable)
├── rapport/
│   ├── rapport_enquete.md     # Report delivered to the client (source)
│   └── rapport_enquete.pdf    # Report delivered to the client (PDF)
├── mindmap/                   # Obsidian notes (not sent to the client)
│   ├── 00 Affaire Picard.md   # Entry point
│   ├── Affaire Picard.canvas  # Visual canvas
│   ├── Chronologie.md         # Consolidated timeline
│   ├── Registre des preuves.md
│   ├── Personnes/             # One note per person
│   ├── Comptes/               # One note per online account
│   ├── Preuves/               # P-01 … P-42
│   ├── Hypothèses/            # H1 … H9
│   ├── Méthodologie/          # Intelligence cycle, pivots, ethics, tools, dead ends
│   └── export/                # PNG export of the canvas
├── evidence/                  # Raw archived evidence (≈ 335 files)
│   ├── INDEX.md               # Description of every archived file
│   ├── journal_preuves.md     # Chronological investigation log
│   └── 00_mandat/ … 17_rpicard5/   # One folder per source or lead
└── .obsidian/                 # Vault settings
```

## Getting started

There is nothing to build or install: the project is a documented investigation file.

### Prerequisites

- Git
- A Markdown viewer (GitHub's renderer is enough for `report.md`)
- [Obsidian](https://obsidian.md/) (optional) to browse the mindmap and its canvas
- A PDF reader for the client report

### Get the files

```bash
git clone https://github.com/mathis091/needle.git
cd needle
```

## Usage

- **Read the full investigation:** open [`report.md`](report.md). Part I is the client report, Part II the full investigation file, followed by the evidence register (Annex A), the evidence layout (Annex B), the investigation log (Annex C) and a glossary (Annex D).
- **Read only the client report:** open [`rapport/rapport_enquete.pdf`](rapport/rapport_enquete.pdf) (source: [`rapport/rapport_enquete.md`](rapport/rapport_enquete.md)).
- **Explore the mindmap:** in Obsidian, choose *Open folder as vault* and select **the repository root** (not `mindmap/`), so that links to `evidence/` resolve. Start from `mindmap/00 Affaire Picard.md`, open `mindmap/Affaire Picard.canvas` for the visual view, or use the Graph view (colours by note type).
- **Check a piece of evidence:** look up its `P-xx` number in Annex A of `report.md` or in `mindmap/Preuves/`, then find the archived file through [`evidence/INDEX.md`](evidence/INDEX.md).

### Conventions

- Every item has a **P-xx** identifier shared by the report (Annex A) and the mindmap (`mindmap/Preuves/`).
- All times are given in Paris time (UTC sources were converted).
- Items outside the mandate (unrelated to the car) appear only in the mindmap and the evidence, flagged *"Hors mandat"*.

## Screenshots

Export of the Obsidian canvas: one column per person with their evidence (green = established, yellow = probable / lead, grey = out of scope), the main chain of pivots and the timeline.

![Mindmap of the investigation (Obsidian canvas export)](docs/assets/mindmap.png)

The full-resolution export is available at [`mindmap/export/mindmap_affaire_picard.png`](mindmap/export/mindmap_affaire_picard.png).

## Timeline

| Date | Milestone |
|---|---|
| 2026-12-01 → 02 | Evidence collection |
| 2026-12-06 | Final delivery: report, mindmap and evidence (`59a3604`) |
| 2026-12-09 | Single consolidated `report.md` and mindmap export added (`f7f723f`) |

## Team

- **mathis091** — [@mathis091](https://github.com/mathis091)

## Context

This repository is a school project from **Epitech Montpellier** (Bachelor, class of 2028), made for a third-year security module on OSINT. The case, its client and the people involved belong to the exercise scenario. The work relies only on publicly accessible sources and is shared for educational purposes.
