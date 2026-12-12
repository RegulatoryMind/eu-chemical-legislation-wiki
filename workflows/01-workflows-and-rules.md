---
title: EU Chemical Legislation Wiki - workflows and rules
version: 1.0 (public edition)
last_updated: 2026-12-12
---

# EU Chemical Legislation Wiki – Workflows and Rules

> The single operating guide for building and maintaining this wiki with an AI assistant. Give this file (or [AGENTS.md](../AGENTS.md), its short version) to your assistant before any change. It works with any assistant that can read and write files: Claude Code, GitHub Copilot, Cursor, Codex, ChatGPT with file access, and others.
>
> **Live example of the result:** [legislationwiki.com](https://legislationwiki.com/)

**Roles used below**
- **Maintainer** – you, the human expert. You choose the sources, ask the questions and take the decisions.
- **Assistant** – the AI that writes and maintains the wiki pages, following these rules.

## Contents
1. [Purpose](#1-purpose)
2. [Repository layout](#2-repository-layout)
3. [The three layers](#3-the-three-layers)
4. [Wiki structure](#4-wiki-structure)
5. [Page rules](#5-page-rules)
6. [Adding legal texts (PDF → Markdown)](#6-adding-legal-texts-pdf--markdown)
7. [Ingest workflow](#7-ingest-workflow)
8. [Large ingests with parallel AI agents](#8-large-ingests-with-parallel-ai-agents)
9. [Query workflow](#9-query-workflow)
10. [Lint workflow](#10-lint-workflow)
11. [HTML edition](#11-html-edition)
12. [Versioning and the log](#12-versioning-and-the-log)
13. [Adapting the wiki to your organisation](#13-adapting-the-wiki-to-your-organisation)

---

## 1. Purpose

A compounding knowledge base on EU chemical legislation. Every new source makes the existing pages better instead of producing an isolated summary. It covers two layers:

- **Core horizontal legislation** – laws that apply to chemicals whatever the sector:
  - *mandatory part*: REACH (and its restrictions), CLP (with its revision, ATPs and new hazard classes), SDS format, test methods, the common chemicals data platform, BPR, POPs, PIC, F-gas, ozone-depleting substances, mercury, worker protection (CAD, CMRD), the General Product Safety Regulation, drug and explosives precursors, Seveso III, ADR, EQS, ESPR, the Waste Framework Directive and the List of Waste;
  - *voluntary part*: the **EU Ecolabel** (Regulation (EC) No 66/2010 and the criteria Decisions per product group).
- **Industry (sector) legislation** – 16 industries, each with sector laws that build on, replace, exclude or tighten the core laws.

The wiki is built from official EU legal texts converted from PDF to Markdown, using the **[LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** by Andrej Karpathy: the maintainer adds raw sources; the assistant writes and maintains an interlinked Markdown wiki. **It is a research aid, not legal advice.** Critical points are confirmed on EUR-Lex.

## 2. Repository layout

| What | Location |
|---|---|
| Legal texts in Markdown (immutable) | `legal-texts/core-horizontal/` and `legal-texts/industries/`, each with `images/<slug>/` |
| Wiki pages (assistant-owned) | `wiki/` |
| Short schema for AI assistants | `AGENTS.md` (keep it consistent with this file) |
| Workflows, writer brief, prompts | `workflows/` |
| Build and check tools | `tools/build_html.py`, `tools/template.html`, `tools/check_wiki.py` |
| HTML edition (generated, not committed) | `build/EU Chemical Legislations Wiki.html` |
| Original PDFs | keep them outside the repository (they are on EUR-Lex), e.g. in a local `pdf/` folder listed in `.gitignore` |

The repository root is also an **Obsidian vault**: open the folder in Obsidian and every `[[wikilink]]` – to wiki pages and to legal texts – resolves.

## 3. The three layers

1. **`legal-texts/`** – the legal texts in Markdown. **Immutable.** Never edit, rename, move or delete a text (except to fix a conversion error, which is then logged). New texts are added as new files.
2. **`wiki/`** – Markdown pages written by the assistant. The maintainer reads, asks and decides; the assistant writes.
3. **`AGENTS.md` + `workflows/`** – the schema and the rules. Every structural decision is recorded here.

## 4. Wiki structure

```
wiki/
├── index.md            catalogue of every page (updated on every ingest)
├── overview.md         synthesis of the layers, combined timeline, known gaps
├── log.md              append-only chronological log
├── open-questions.md   contradictions, gaps, partial/duplicate/misnamed texts (numbered, grouped by area)
├── sources/
│   ├── Chemical core horizontal law/   one "<legal text file name> - summary.md" per text
│   └── Chemical industries law/        same, incl. the EU Ecolabel criteria files
├── legislation/
│   ├── Core horizontal/                one page per mandatory core act
│   │   └── EU Ecolabel (voluntary)/    one page per criteria Decision (+ Regulation (EC) No 66/2010)
│   └── Industries/                     one page per sector act
├── concepts/           cross-cutting topics, plus "Acronyms and glossary"
├── entities/           authorities, committees, conventions
└── analyses/
    ├── Core horizontal legislation/    flat, in this order:
    │     core start here · core decision-making bodies and timeline ·
    │     EU Ecolabel start here · EU Ecolabel decision-making bodies and timeline ·
    │     how the core laws fit together · core deadlines and action checklist ·
    │     core topic analyses A–Z (BPR, CLP, ESPR, Seveso III/ADR/EQS, REACH, trade controls, waste, worker protection) ·
    │     EU Ecolabel analyses (integration, criteria architecture, product groups and validity, comparison across industries)
    └── Industries/                     Industries - start here · alignment matrix with core horizontal legislation
        └── <Industry>/                 three pages per industry
```

**Industries (16):** Agrochemicals and fertilisers · Automotive and mobile air-conditioning · Construction products · Cosmetics and personal care · Detergents and cleaning products · Drinking water and water treatment · Electrical and electronic equipment · Food chain hygiene and residues · Food contact materials · Medical devices · Medicinal products · Packaging · Paints, coatings and solvents · Pulp, paper and board · Textiles · Toys.

**Each industry folder has three pages:**
1. **`<Industry> - start here`** – the industry in one paragraph; **Major requirements at a glance** (Requirement | Legal basis | Who must comply | When | Core law it relies on, 8–15 rows); reading order; question-to-page table; detailed pages; bodies involved; EU Ecolabel link.
2. **`<Industry> - alignment with core horizontal legislation`** – **Alignment map** (Core law | Relationship | How the sector law uses or interprets it | Sector-law article | Practical consequence) with the relationship codes below, plus a row "EU Ecolabel (voluntary core part)"; **Interpretation insights** (5–10); **EU Ecolabel relationship** (product groups, criteria table, insights – or why none applies); gaps and frictions; what to check when a core law changes.
3. **`<Industry> - deadlines and action checklist`** – timeline table (Date | What happens | Legal basis | Source) and a `- [ ]` checklist grouped *Now / Next 12 months / Later*.

**Relationship codes** used in every alignment map:

| Code | Meaning |
|---|---|
| Builds on | The sector law cross-references the core law |
| Lex specialis | A sector rule replaces the core rule |
| Excluded | The sector product is excluded from the core law |
| Stricter | The sector law goes further than the core law |
| Parallel | Both apply side by side |
| Trigger | A core classification (e.g. a CLP CMR class) triggers a sector consequence |

**Adding a new industry:** a new folder with the same three pages, a row in *Industries - start here* and a row in the alignment matrix.
**Adding a new EU Ecolabel product group:** a legislation page in `legislation/Core horizontal/EU Ecolabel (voluntary)/`, rows in the EU Ecolabel analyses (incl. *EU Ecolabel - comparison across industries*) and an update of the EU Ecolabel section of the related industry's alignment page.
**Adding a major core law:** its own analysis page in the core group (like REACH, CLP, BPR, ESPR), with an industry table kept in line with the industry alignment pages.

## 5. Page rules

- **File names:** plain titles. Source summaries are named exactly `<legal text file name> - summary.md`. Replace "/" in legal numbers with "-" (e.g. `REACH Regulation (EC) No 1907-2006`). Never use `\ / : * ? " < > |`.
- **Links:** plain Obsidian wikilinks `[[Page Name]]` or `[[Page Name|shown text]]`; no folder prefixes, no `.md`, no Markdown links between wiki pages. Source summaries link their legal text as `[[<legal text file name>]]`.
- **Frontmatter on every page:**
  ```yaml
  ---
  type: source | legislation | concept | entity | analysis | hub
  title: <Page Name>
  status: in force | amended | repealed | proposed | adopted (not yet published) | guidance | n/a
  jurisdiction: EU
  reference: <e.g. Regulation (EU) 2026/405; OJ L, 2026/405>
  effective_date: <YYYY-MM-DD or n/a>
  last_verified: <YYYY-MM-DD>
  sources: [[<summary page>]], [[...]]
  tags: [core-horizontal | industry | ecolabel, <industry tag>, <topic tags>]
  ---
  ```
- **Legislation pages** start with a group note – `> **Group:** Core horizontal legislation | Industry: <industry> | EU Ecolabel. **New to this area?** Start at [[...]]. Acronyms: [[Acronyms and glossary]]` – and cover: in one paragraph; scope and exclusions; key obligations (table with article and date); definitions; dates and deadlines; amendments and what supersedes what; **how it links to core horizontal legislation** (sector and Ecolabel acts) or **how sector laws build on it** (core acts); relevance for formulators and suppliers; related acts. EU Ecolabel criteria pages add **Link to sector and core law** with criterion numbers.
- **Analysis pages** open, directly under the H1, with a **Key takeaways** blockquote: one italic line saying what the page is for, then 3–5 bullets with a bold label (Status · Impact on products, labels or dossiers · Deadlines · Link to core law · Open risk). Every bullet is grounded in the page; no citations inside the box; refresh it whenever the page changes.
- **Citations:** every factual claim cites a page with article/criterion and PDF page: `(Source: [[<text> - summary]], Art. 5(2), PDF p. 12)`. Source summaries cite the legal text the same way. PDF pages come from the `<!-- page N -->` markers.
- **Accuracy:** quote exact article numbers, values, H-statements and dates. **Never rely on the assistant's memory** – write only what the texts say. Anything uncertain, inferred or calculated goes to `open-questions.md`. Record whether a text is the original or a consolidated version.
- **Contradictions:** flag them explicitly; never silently overwrite. Mark old claims "superseded by … (date)".
- **One page per topic.** When pages overlap, keep one main page and add `> **Main page for this topic:** [[...]]` to the detailed page.
- **Keep the navigation pages current on every ingest:** start pages, decision-making overviews, the alignment matrix, the EU Ecolabel integration page, the deadline checklists and the timelines (incl. the combined timeline in `overview.md`).
- **Language:** English; keep the original legal titles and reference numbers.
- **Privacy:** no personal data (names of private individuals, e-mails, phone numbers, internal paths or company-confidential information) on any page.
- **Renaming breaks wikilinks:** change the `title` and H1 instead, unless every link is rewritten in the same pass.

## 6. Adding legal texts (PDF → Markdown)

1. Download the act from [EUR-Lex](https://eur-lex.europa.eu/) – prefer the **consolidated version** when one exists.
2. Convert the PDF to Markdown with any converter that keeps page boundaries (for example `pymupdf4llm`, `marker`, `docling` or an AI assistant). Required conventions:
   - a `<!-- page N -->` marker before each PDF page (N = PDF page number);
   - tables as Markdown tables where possible;
   - figures and pages without a text layer saved as images in `images/<slug>/` next to the file and linked from the page;
   - if the PDF holds less than the file name promises, or duplicates another file, add a `> **Note:**` line at the top.
3. Name the file with the act's short name and number, e.g. `Detergents Reg. 648 2004.md`, and save it in `legal-texts/core-horizontal/` or `legal-texts/industries/` (EU Ecolabel criteria go to `industries/`).
4. Spot-check: headings, article numbers, a few tables and the last page.

## 7. Ingest workflow

*Trigger: the maintainer adds texts to `legal-texts/` and says "Ingest" (see the [prompt library](03-prompt-library.md)).*

1. **Find new texts:** a text is new when `wiki/sources/<folder>/` has no `<file name> - summary.md` for it.
2. **Check each new text:** which act(s) it really contains (file names can promise more than the PDF holds), original or consolidated, duplicates (byte-identical copies), garbled tables. Record findings in the summary and in `open-questions.md`.
3. **Read the hubs** (`index.md`, `overview.md`, `open-questions.md`) to know what already exists.
4. **Write source summaries:** identity (act type, number, dates, what it amends or repeals); structure with PDF page ranges; key content; key dates; relevance; links core ↔ industry; transcription notes; related pages. For large texts, do not read end to end: list headings and articles, then read the articles that matter.
5. **Create or update knowledge pages** in `legislation/`, `concepts/`, `entities/` and `analyses/`; add every new act to the right group (core / industry / EU Ecolabel) and every new sector act to its industry's three pages, the alignment matrix and, if relevant, the EU Ecolabel integration page.
6. **Update the hubs:** `index.md`, `overview.md` (synthesis and combined timeline), `log.md` (append `## [YYYY-MM-DD] ingest | <title>`), `open-questions.md` (new numbered items), *Acronyms and glossary*.
7. **Keep changes focused:** change existing pages only where the new texts change status, dates, obligations or criteria (about 25 pages at most per ingest); put the rest in new pages or open questions.
8. **Lint quickly:** `python tools/check_wiki.py` – no broken wikilinks, no orphan pages, frontmatter present, Key takeaways box on every analysis page.
9. **Rebuild the HTML edition** if you use it (section 11).
10. **Report to the maintainer:** texts ingested, pages created and updated, new open questions, check results.

## 8. Large ingests with parallel AI agents

For more than ~15 new texts, split the work across several AI agents (sub-agents, parallel sessions or several chats):

1. Write a **page registry**: a table of every page to create, with the agent ID that owns it. Each agent writes only its own pages.
2. Give every agent the same **[writer brief](02-writer-brief-template.md)**, with its ID and its list of texts.
3. Each agent also writes a **contribution file** (`contrib/<ID>.md`) with: index lines, acronyms, open questions, timeline events, an overview paragraph, core alignment notes, EU Ecolabel links and notes for other writers.
4. **Cross-link pass:** each agent reads the other agents' "notes for other writers" and applies them to its own pages.
5. **Integration pass:** one agent writes the navigation pages and merges the contribution files into the hubs (index, open questions, glossary, timeline, overview).
6. Run `python tools/check_wiki.py` and fix what it reports. The `contrib/` folder is a working folder and does not need to be published.

## 9. Query workflow

- Read `index.md` first, then the relevant pages; open the legal text when detail is needed.
- Answer with citations to wiki pages (and articles / PDF pages).
- Offer to save valuable answers as a new page in `analyses/`. If saved: add it to the index, log it, and keep its Key takeaways box.

## 10. Lint workflow

On request (e.g. monthly, or after a big ingest):
- contradictions; stale or superseded claims (e.g. sector or Ecolabel texts citing repealed acts); acts whose dates have now passed;
- orphan pages; concepts mentioned without a page; missing cross-references;
- newer consolidated texts worth adding.

Fix and log the findings; run `python tools/check_wiki.py`.

## 11. HTML edition

`python tools/build_html.py` builds **one self-contained file** (`build/EU Chemical Legislations Wiki.html`) from the full `wiki/` folder: all pages embedded as JSON, a built-in Markdown renderer, a sidebar tree by folder with collapsible groups, full-text search, a "Linked from" panel, a frontmatter box, Back / Alt+Left, mobile and print styles. It works offline.

Design rules kept by `build_html.py` and `template.html`:
- Sidebar order: analyses (core group in the order of section 4, then Industries), legislation (Core horizontal with the EU Ecolabel sub-group, then Industries), concepts, entities, sources.
- Pinned order inside a group: start here → decision-making overview / alignment matrix → alignment / how the core laws fit together → deadlines and action checklist → the rest A–Z. Only "start here" and "overview of decision-making bodies" pages are shown in blue.
- Links to legal texts open the Markdown file (↗); links to missing pages show as dotted red text.
- An amber "Please read: how this wiki was built" notice on the home page (AI-assisted, converted from PDF, may be incomplete; research aid, not legal advice; check EUR-Lex).
- Use `--previous <old.html>` so existing page addresses (`#pN`) stay stable: new pages are appended at the end.
- After the build, the script reports duplicate page names and unresolved links; both must stay at 0.

## 12. Versioning and the log

- `wiki/log.md` is **append-only**: one entry per ingest, lint, saved analysis or structural change, headed `## [YYYY-MM-DD] <type> | <title>`, with the texts, pages created and updated, and decisions taken.
- Record every structural decision in this file and in `AGENTS.md`, and raise the version in the frontmatter of this file (minor for content and rule changes, major for a structural change).
- With Git, commit after every ingest with a message like `ingest: 5 new REACH restrictions`.

## 13. Adapting the wiki to your organisation

- **Point of view:** the analyses are written for chemical formulators and suppliers. To make them yours, ask the assistant to rewrite the Key takeaways boxes "for <your role / product portfolio>" (see the prompt library).
- **New sector:** add the sector laws to `legal-texts/industries/` and follow section 4 ("Adding a new industry").
- **New jurisdiction:** copy the structure (e.g. `UK`, `US`), set `jurisdiction:` in the frontmatter, and keep a separate core-horizontal layer for that jurisdiction.
- **Keep confidential material out:** internal positions, customer data and association working documents belong in a separate, private wiki. Link to it in your answers, never copy it into this one.
