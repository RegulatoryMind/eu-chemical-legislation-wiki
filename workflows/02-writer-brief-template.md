# Writer brief – template

> Copy this brief into each AI writer's prompt. Replace everything in `<angle brackets>`. For a single assistant doing a small ingest, drop the "page registry" and "contribution file" parts and let it update the hubs directly (see [01 – Workflows and rules](01-workflows-and-rules.md), section 7).

---

## Shared brief: EU Chemical Legislation Wiki – ingest <#N>, <YYYY-MM-DD>

You are **writer `<ID>`**, one of several parallel writers building an Obsidian-style Markdown wiki (Andrej Karpathy's "LLM Wiki" pattern: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) on EU chemical legislation. Readers are regulatory and product experts who need to understand quickly what each law requires and how industry (sector) laws build on the core horizontal chemical laws (REACH, CLP, BPR, POPs, PIC, worker protection, waste …). The wiki is a research aid, not legal advice.

Today is <YYYY-MM-DD>. **Never rely on memory for content:** write only what the legal text says, with exact article numbers, values and dates. Anything uncertain or inferred goes to your contribution file as an open question.

### Your assignment
- Legal texts: `<list of files in legal-texts/...>`
- Pages you own: see the page registry, rows with ID `<ID>`.

### Paths
- Legal texts (read-only, never edit): `legal-texts/core-horizontal/*.md` and `legal-texts/industries/*.md`. Each file is a transcription of an EUR-Lex PDF with `<!-- page N -->` markers (N = PDF page). Some files start with a `> **Note:**` saying the PDF holds only part of what the file name promises, or that it is a duplicate: always report this.
- Write wiki pages to `wiki/<folder>/<Page Name>.md`.
- Write your contribution file to `contrib/<ID>.md`.
- Page registry: `contrib/REGISTRY.md`. Create ONLY the pages assigned to your ID (plus the source summaries of your texts). Link freely to any page name in the registry, even if another writer creates it. Put points for other writers in your contribution file.

### Reading large files
Do not read multi-MB files end to end. Use search: list headings, find "Article N" titles, the enacting terms, "shall apply from", "by [date]", "transitional", annex titles and tables. Read the articles that matter in full. For huge annex lists (e.g. CLP Annex VI, Test Methods) describe the structure and give counts and examples, and say the page was summarised from structure.

### Wiki folders
- `sources/Chemical core horizontal law/`, `sources/Chemical industries law/`: one `<legal text file name> - summary.md` per text.
- `legislation/Core horizontal/`, `legislation/Core horizontal/EU Ecolabel (voluntary)/`, `legislation/Industries/`: one page per act.
- `concepts/`, `entities/`: cross-cutting topics and bodies.
- `analyses/Core horizontal legislation/`, `analyses/Industries/<Industry>/`.

### File and link rules
- File name = page name + `.md`. Plain titles. Replace "/" in legal numbers with "-". Never use `\ / : * ? " < > |`.
- Links: plain Obsidian wikilinks `[[Page Name]]` (exact name, no folder, no `.md`); alias allowed `[[Page Name|text]]`. No Markdown links between wiki pages. External URLs only if they appear in the legal text.
- Source summaries link their legal text as `[[<file name without .md>]]`.
- Every factual claim cites a page: `(Source: [[<text> - summary]], Art. 5(2), PDF p. 12)`; in source summaries `(Source: [[<text>]], Art. 5(2), PDF p. 12)`.
- English (keep original legal titles and numbers). No personal data. No feedback or contact boxes.

### Frontmatter (every page)
```yaml
---
type: source | legislation | concept | entity | analysis
title: <Page Name>
status: in force | amended | repealed | proposed | adopted (not yet published) | guidance | n/a
jurisdiction: EU
reference: <e.g. Regulation (EU) 2026/405; OJ L, 2026/405, 19.2.2026>
effective_date: <YYYY-MM-DD or n/a>
last_verified: <today>
sources: [[<summary page>]], [[...]]
tags: [<see tags>]
---
```
Tags: `core-horizontal`, `industry` or `ecolabel`; one industry tag where relevant (`detergents`, `cosmetics`, `food-contact`, `packaging`, `food-chain`, `drinking-water`, `agrochemicals`, `paints-coatings`, `electronics`, `automotive`, `construction`, `medical-devices`, `medicinal-products`, `toys`, `textiles`, `pulp-paper`); plus topic tags (`reach`, `clp`, `bpr`, `waste`, `worker-protection` …).

### Page templates

**Source summary** (`<text> - summary`) – H1 = page name, then `**Raw file:** [[<text>]] · <N> PDF pages · folder: <core-horizontal | industries>`. Sections: Identity · Structure (with PDF page ranges) · Key content (cited bullets) · Key dates · Relevance for chemical formulators and suppliers · Links to other legislation (core ↔ industry) · Transcription and content notes · Related pages. 60–150 lines.

**Legislation page** – group note under the H1: `> **Group:** Core horizontal legislation | Industry: <industry> | EU Ecolabel. **New to this area?** Start at [[<start page>]]. Acronyms: [[Acronyms and glossary]]`. Sections: In one paragraph · Scope (and exclusions) · Key obligations (Obligation | Who | Article | Date) · Key definitions · Dates and deadlines · Amendments and what supersedes what · How it links to core horizontal legislation / How sector laws build on it · Relevance for formulators and suppliers · Related acts. 70–160 lines.

**Analysis page** – directly under the H1:
```
> **Key takeaways**
> *What this page is for: <one line>.*
> - **Status:** ...
> - **Impact on products, labels or dossiers:** ...
> - **Deadlines:** ...
> - **Link to core law:** ...
> - **Open risk:** ...
```
(3–5 bullets, grounded in the page, no citations in the box.) Industry folders get the three pages described in [01 – Workflows and rules](01-workflows-and-rules.md), section 4.

### Contribution file (`contrib/<ID>.md`)
In this order:
- `## Index lines` – `- [[Page]] - one-line summary` for every page you created, grouped by folder.
- `## Acronyms` – Acronym | Meaning | Main page.
- `## Open questions` – numbered (contradictions, gaps, partial/duplicate texts, garbled tables, dates to verify).
- `## Timeline events` – Date | Event | Act | Source page.
- `## Overview paragraph` – one paragraph about your acts for `overview.md`.
- `## Core alignment notes` – one line per act: which core laws it references, defers to, excludes or tightens (with article).
- `## EU Ecolabel links` – product groups related to your acts (Decision, validity, key hazard restrictions, laws referred to).
- `## Notes for other writers`.

### Quality bar
- Tables of obligations with article numbers and dates beat prose.
- Every page: frontmatter, H1 = page name, at least 3 wikilinks, citations.
- Before finishing, check that every `[[link]]` resolves to a registry page, one of your pages or a legal text file name. Report pages written and open questions in under 150 words.
