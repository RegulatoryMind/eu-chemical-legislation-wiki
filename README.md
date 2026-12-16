<div align="center">

# 🧪 EU Chemical Legislation Wiki

**101 EU chemical laws in clean Markdown + a 330-page, AI-built, fully cited wiki that explains how they fit together.**

Built for regulatory affairs experts, product stewards, formulators and anyone building **AI tools on EU chemical law**.

[![Live website](https://img.shields.io/badge/🌐_Live_website-legislationwiki.com-0a66c2?style=for-the-badge)](https://legislationwiki.com/)

![Legal texts](https://img.shields.io/badge/legal_texts-101-2e7d32)
![Wiki pages](https://img.shields.io/badge/wiki_pages-330-6a1b9a)
![Industries](https://img.shields.io/badge/industries-16-ef6c00)
![Acronyms](https://img.shields.io/badge/acronyms-408-00838f)
![Broken links](https://img.shields.io/badge/broken_links-0-brightgreen)
![Format](https://img.shields.io/badge/format-Markdown_%7C_Obsidian-black)

[**Get the legal texts**](#1-download-the-legal-texts-for-your-ai-project) · [**Use the wiki**](#2-use-the-wiki-and-its-analyses) · [**Build your own**](#3-build-and-grow-your-own-wiki-with-ai) · [**See it live**](https://legislationwiki.com/) · [**US edition**](https://github.com/RegulatoryMind/us-chemical-legislation-wiki) · [**UK edition**](https://github.com/RegulatoryMind/uk-chemical-legislation-wiki)

</div>

---

## Why this exists

EU chemical compliance is spread over dozens of acts that reference, override and tighten each other: REACH, CLP, the BPR, POPs, the new Detergents Regulation, toy safety, food contact, the EU Ecolabel… The official texts are long PDFs that neither people nor AI models read well.

This repository gives you three things, free to reuse:

| | What you get | Who it is for |
|---|---|---|
| 📄 | **[`legal-texts/`](legal-texts/)** – 101 EU legal acts converted from PDF to Markdown, with page markers and tables (≈18 MB of text) | Anyone building RAG, chatbots, agents or search over EU chemical law |
| 🧠 | **[`wiki/`](wiki/index.md)** – 330 interlinked pages: summaries of every act, 97 legislation pages, 48 concepts, 68 analyses across 16 industries, every claim cited to article and PDF page | Regulatory experts who want the analysis, not just the text |
| ⚙️ | **[`workflows/`](workflows/) + [`tools/`](tools/)** – the exact method used to build and maintain the wiki with an AI assistant, ready to copy | Experts who want to build the same thing for their own sector or country |

🌐 **See the finished result online at [legislationwiki.com](https://legislationwiki.com/)** – the same knowledge base published as a searchable website.

🇺🇸 **Sister repository:** [US Chemical Legislation Wiki](https://github.com/RegulatoryMind/us-chemical-legislation-wiki) – 190 US federal texts (TSCA, OSHA HazCom, FIFRA, EPCRA, RCRA, Clean Air/Water Acts, SDWA …) with the same structure, also online at [legislationwiki.com/us](https://legislationwiki.com/us/chemicals/).

🇬🇧 **Sister repository:** [UK Chemical Legislation Wiki](https://github.com/RegulatoryMind/uk-chemical-legislation-wiki) – 67 UK texts (UK REACH, GB CLP, GB BPR, COSHH, COMAH, waste and water law …) with a Great Britain / Northern Ireland / EU divergence analysis, also online at [legislationwiki.com/uk](https://legislationwiki.com/uk/chemicals/).

---

## What's covered

### Core horizontal legislation (applies to every sector)

**Mandatory:** REACH (incl. Annex XVII restrictions: D4/D5/D6, PFAS in firefighting foams, diisocyanates, formaldehyde) · CLP + 2024 revision + Omnibus VI + new hazard classes (ED, PBT/vPvB, PMT/vPvM) · SDS format · Test Methods · Common chemicals data platform · Biocidal Products Regulation · POPs · PIC · F-gas · Ozone-depleting substances · Mercury · Chemical Agents & CMR Directives · General Product Safety Regulation · Drug and explosives precursors · Seveso III · ADR · Environmental Quality Standards · Ecodesign (ESPR) · Waste Framework Directive & List of Waste

**Voluntary:** the **EU Ecolabel** – Regulation (EC) No 66/2010 and 19 criteria Decisions, mapped to the mandatory and sector laws they rely on.

### 16 industries

Each industry has three ready-to-use analysis pages: **start here** (major requirements at a glance), **alignment with core horizontal legislation** (how the sector law builds on, replaces, excludes or tightens REACH, CLP, BPR …) and **deadlines and action checklist**.

| | | |
|---|---|---|
| [Agrochemicals and fertilisers](wiki/analyses/Industries/Agrochemicals%20and%20fertilisers/Agrochemicals%20and%20fertilisers%20-%20start%20here.md) | [Automotive and mobile air-conditioning](wiki/analyses/Industries/Automotive%20and%20mobile%20air-conditioning/Automotive%20and%20mobile%20air-conditioning%20-%20start%20here.md) | [Construction products](wiki/analyses/Industries/Construction%20products/Construction%20products%20-%20start%20here.md) |
| [Cosmetics and personal care](wiki/analyses/Industries/Cosmetics%20and%20personal%20care/Cosmetics%20and%20personal%20care%20-%20start%20here.md) | [Detergents and cleaning products](wiki/analyses/Industries/Detergents%20and%20cleaning%20products/Detergents%20and%20cleaning%20products%20-%20start%20here.md) | [Drinking water and water treatment](wiki/analyses/Industries/Drinking%20water%20and%20water%20treatment/Drinking%20water%20and%20water%20treatment%20-%20start%20here.md) |
| [Electrical and electronic equipment](wiki/analyses/Industries/Electrical%20and%20electronic%20equipment/Electrical%20and%20electronic%20equipment%20-%20start%20here.md) | [Food chain hygiene and residues](wiki/analyses/Industries/Food%20chain%20hygiene%20and%20residues/Food%20chain%20hygiene%20and%20residues%20-%20start%20here.md) | [Food contact materials](wiki/analyses/Industries/Food%20contact%20materials/Food%20contact%20materials%20-%20start%20here.md) |
| [Medical devices](wiki/analyses/Industries/Medical%20devices/Medical%20devices%20-%20start%20here.md) | [Medicinal products](wiki/analyses/Industries/Medicinal%20products/Medicinal%20products%20-%20start%20here.md) | [Packaging](wiki/analyses/Industries/Packaging/Packaging%20-%20start%20here.md) |
| [Paints, coatings and solvents](wiki/analyses/Industries/Paints%2C%20coatings%20and%20solvents/Paints%2C%20coatings%20and%20solvents%20-%20start%20here.md) | [Pulp, paper and board](wiki/analyses/Industries/Pulp%2C%20paper%20and%20board/Pulp%2C%20paper%20and%20board%20-%20start%20here.md) | [Textiles](wiki/analyses/Industries/Textiles/Textiles%20-%20start%20here.md) |
| [Toys](wiki/analyses/Industries/Toys/Toys%20-%20start%20here.md) | | |

The full list of the 101 legal texts is in **[legal-texts/README.md](legal-texts/README.md)**.

---

## 1. Download the legal texts for your AI project

The fastest way: **Code → Download ZIP** at the top of this page, then take the `legal-texts/` folder.

Or with Git:

```bash
git clone https://github.com/RegulatoryMind/eu-chemical-legislation-wiki.git
```

Every file keeps `<!-- page N -->` markers, so your AI can cite the **article and PDF page** – ideal for chunking:

```python
import pathlib, re

for f in pathlib.Path("legal-texts").rglob("*.md"):
    text = f.read_text(encoding="utf-8")
    for page, chunk in re.findall(r"<!-- page (\d+) -->\n(.*?)(?=<!-- page |\Z)", text, re.S):
        doc = {"act": f.stem, "pdf_page": int(page), "text": chunk}
        # -> embed `doc` into your vector store, with act + page as metadata
```

Tip: the wiki's **source summaries** (`wiki/sources/`) make excellent high-level chunks to retrieve first, before the full legal text.

## 2. Use the wiki and its analyses

**Option A – Read on GitHub.** Start at [`wiki/index.md`](wiki/index.md) or one of these:

- 🧭 [Core horizontal legislation – start here](wiki/analyses/Core%20horizontal%20legislation/Core%20horizontal%20legislation%20-%20start%20here.md)
- 🔗 [How the core laws fit together](wiki/analyses/Core%20horizontal%20legislation/Core%20horizontal%20legislation%20-%20how%20the%20core%20laws%20fit%20together.md)
- 🏭 [Industries – start here](wiki/analyses/Industries/Industries%20-%20start%20here.md) and the [alignment matrix](wiki/analyses/Industries/Industries%20-%20alignment%20matrix%20with%20core%20horizontal%20legislation.md)
- 📅 [Core deadlines and action checklist](wiki/analyses/Core%20horizontal%20legislation/Core%20horizontal%20legislation%20-%20deadlines%20and%20action%20checklist.md)
- 🌿 [EU Ecolabel – start here](wiki/analyses/Core%20horizontal%20legislation/EU%20Ecolabel%20-%20start%20here.md)
- 🔤 [Acronyms and glossary](wiki/concepts/Acronyms%20and%20glossary.md) (408 acronyms) · ❓ [Open questions](wiki/open-questions.md) (447 known gaps and contradictions)

> GitHub does not turn `[[wikilinks]]` into links. For clickable navigation use Option B or C.

**Option B – Open in Obsidian (recommended).** Install [Obsidian](https://obsidian.md/) (free) → *Open folder as vault* → choose this repository folder. All 330 pages and 101 legal texts are linked, with graph view and backlinks.

**Option C – One offline HTML file.** With Python 3 installed:

```bash
python tools/build_html.py
```

This creates `build/EU Chemical Legislations Wiki.html`: a single file with sidebar, full-text search and backlinks that opens in any browser, offline.

**Option D – Ask an AI.** Open the folder in Claude Code, GitHub Copilot, Cursor or Codex. The [`AGENTS.md`](AGENTS.md) file tells the assistant how the wiki is organised, so you can simply ask *"Which REACH restrictions affect our cosmetics, and by when?"* and get an answer with citations. More ready-made prompts are in the [prompt library](workflows/03-prompt-library.md).

### What a page looks like

Every analysis page opens with a **Key takeaways** box, then cites every fact:

> **Key takeaways**
> *What this page is for: explain how the Toy Safety Regulation uses CLP classes for bans and how it sits next to REACH Annex XVII, POPs, the BPR, cosmetics law and the GPSR.*
> - **Status:** The Regulation layers generic, hazard-based bans (keyed to CLP Annex VI harmonised classifications) on top of REACH and other core law.
> - **Impact on products, labels or dossiers:** A new harmonised CLP classification of an ingredient can make it unusable in toys without any toy-specific act.
> - **Deadlines:** Bans apply from 1 August 2030; ECHA exemption requests are possible since 1 January 2026.
> - **Link to core law:** Trigger (CLP), Builds on (REACH Annex XVII), Stricter (BPR), Parallel (GPSR).

*(from [Toys – alignment with core horizontal legislation](wiki/analyses/Industries/Toys/Toys%20-%20alignment%20with%20core%20horizontal%20legislation.md))*

## 3. Build and grow your own wiki with AI

The wiki follows the **[LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** described by **Andrej Karpathy**: you collect the raw sources, an AI assistant writes and maintains an interlinked Markdown wiki, and strict rules (citations, open questions, no guessing) keep it honest.

```mermaid
flowchart LR
    A[Official PDFs<br/>EUR-Lex] -->|convert| B[legal-texts/<br/>Markdown + page markers]
    B -->|ingest with AI| C[wiki/sources<br/>one summary per act]
    C --> D[wiki/legislation<br/>concepts · entities]
    D --> E[wiki/analyses<br/>core + 16 industries]
    E --> F[hubs: index · overview<br/>log · open questions]
    F -->|build_html.py| G[Offline HTML /<br/>website]
```

Everything you need is in [`workflows/`](workflows/):

| File | Use it to |
|---|---|
| [01 – Workflows and rules](workflows/01-workflows-and-rules.md) | The full operating guide: structure, page rules, ingest, query, lint, HTML build, versioning |
| [02 – Writer brief template](workflows/02-writer-brief-template.md) | Brief for one AI writer, or for several parallel AI agents on a large ingest |
| [03 – Prompt library](workflows/03-prompt-library.md) | Copy-paste prompts: ingest new acts, ask questions, lint, add an industry, adapt to your company |
| [AGENTS.md](AGENTS.md) | Short schema that AI coding assistants read automatically |
| [tools/](tools/) | `build_html.py` (offline HTML edition) and `check_wiki.py` (link and quality checks) |

**Typical uses:** add a new regulation as soon as it is published · add your own sector · rewrite the "Key takeaways" from your company's point of view · start a wiki for another jurisdiction with the same method – the [US](https://github.com/RegulatoryMind/us-chemical-legislation-wiki) and [UK](https://github.com/RegulatoryMind/uk-chemical-legislation-wiki) editions were built exactly this way.

---

## Repository layout

```
eu-chemical-legislation-wiki/
├── legal-texts/                 101 EU legal acts in Markdown (+ images/)
│   ├── core-horizontal/         41 texts
│   └── industries/              60 texts, incl. 20 EU Ecolabel criteria files
├── wiki/                        330 wiki pages (Obsidian-compatible)
│   ├── index.md · overview.md · log.md · open-questions.md
│   ├── sources/                 one summary per legal text
│   ├── legislation/             one page per act (core, EU Ecolabel, industries)
│   ├── concepts/  entities/     cross-cutting topics, authorities and bodies
│   └── analyses/                core analyses + 16 industry folders
├── workflows/                   how to build and maintain the wiki with AI
├── tools/                       build_html.py · check_wiki.py · template.html
├── AGENTS.md                    instructions for AI assistants
└── .obsidian/                   ready-made Obsidian settings
```

## Quality and limits – please read

- **Research aid, not legal advice.** Texts were converted automatically from PDF and the wiki was written with an AI assistant under strict citation rules. Always check the authentic text on [EUR-Lex](https://eur-lex.europa.eu/) before relying on an obligation, limit value or date.
- **Status date:** December 2026. Several acts are recent; some legal texts are original, non-consolidated versions.
- **Known gaps are documented, not hidden:** 447 numbered items in [`wiki/open-questions.md`](wiki/open-questions.md) list partial files, duplicates, garbled tables and points to verify.

## Acknowledgements

- **[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** by **Andrej Karpathy** – the idea this project is built on: immutable raw sources, an LLM-maintained Markdown wiki, a schema file (`AGENTS.md`), and the ingest / query / lint operations with `index.md` and `log.md`. This repository applies that pattern to EU chemical legislation and adds legal citations (article + PDF page), an open-questions register, the industry alignment structure and parallel AI writers.
- **[EUR-Lex](https://eur-lex.europa.eu/)** – the official source of every legal text.

## Contributing

Corrections and new acts are welcome. Open an issue or a pull request, and follow the page rules in [workflows/01-workflows-and-rules.md](workflows/01-workflows-and-rules.md). Before submitting, run `python tools/check_wiki.py`.

## License

- **Legal texts** (`legal-texts/`): EU legal acts are reusable under the EU's reuse policy (Commission Decision 2011/833/EU). © European Union, [https://eur-lex.europa.eu](https://eur-lex.europa.eu/). Only the authentic Official Journal versions are legally binding.
- **Wiki and workflows** (`wiki/`, `workflows/`, `AGENTS.md`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) – free to use and adapt with attribution.
- **Tools** (`tools/`): MIT.

See [LICENSE.md](LICENSE.md).

**How to cite:** *EU Chemical Legislation Wiki (2026). Legislation Wiki – [https://legislationwiki.com](https://legislationwiki.com/).*

<div align="center">

⭐ **If this saves you time, please star the repository and share it with your regulatory colleagues.** ⭐

[legislationwiki.com](https://legislationwiki.com/)

</div>
