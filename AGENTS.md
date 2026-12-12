# AGENTS.md – schema of the EU Chemical Legislation Wiki

Instructions for AI assistants working in this repository. The repository follows Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern: immutable raw sources, an LLM-maintained wiki and this schema file. The full operating guide is [`workflows/01-workflows-and-rules.md`](workflows/01-workflows-and-rules.md); keep this file consistent with it.

## Layers
1. `legal-texts/` – **immutable** Markdown transcriptions of EU legal texts, in `core-horizontal/` and `industries/` (EU Ecolabel criteria files are in `industries/`), each with `images/<slug>/`. Files carry `<!-- page N -->` markers (N = PDF page). Never edit, rename, move or delete.
2. `wiki/` – assistant-written pages: `index.md`, `overview.md`, `log.md`, `open-questions.md`, `sources/<folder>/`, `legislation/{Core horizontal (with sub-folder EU Ecolabel (voluntary)), Industries}/`, `concepts/`, `entities/`, `analyses/{Core horizontal legislation (flat, incl. the EU Ecolabel analyses), Industries/<Industry>}/`.
3. `tools/` – `build_html.py` + `template.html` (offline HTML edition), `check_wiki.py` (quality checks).

## Answering questions
- Read `wiki/index.md` first, then the relevant pages; open the legal text for detail.
- **Never answer from memory.** Cite wiki pages and article / PDF page. Say clearly when the wiki does not cover something.
- The wiki is a research aid, not legal advice; point to EUR-Lex for the authentic text.

## Conventions when writing
- Plain page titles; source summaries are `<legal text file name> - summary`; "/" in legal numbers becomes "-".
- Obsidian wikilinks `[[Page Name]]` only; no folder prefixes; legal texts are linked by file name.
- Frontmatter on every page: type, title, status, jurisdiction, reference, effective_date, last_verified, sources, tags (`core-horizontal` / `industry` / `ecolabel` + industry and topic tags).
- Every factual claim cites a page: `(Source: [[... - summary]], Art. N, PDF p. N)`.
- Analysis pages open with a **Key takeaways** box. Each industry has three pages: start here (major requirements at a glance), alignment with core horizontal legislation (alignment map with codes Builds on / Lex specialis / Excluded / Stricter / Parallel / Trigger, plus an EU Ecolabel relationship section), deadlines and action checklist.
- The EU Ecolabel is the voluntary part of Core horizontal legislation; the core deadlines checklist stays mandatory law only.
- Uncertain, inferred or calculated points go to `open-questions.md`. Contradictions are flagged, never silently overwritten.
- No personal or confidential data. No feedback or contact boxes.
- After any change: append to `wiki/log.md`, update `wiki/index.md`, run `python tools/check_wiki.py`.

## Workflows
Ingest, query, lint, parallel agents, HTML build and versioning: [`workflows/01-workflows-and-rules.md`](workflows/01-workflows-and-rules.md) sections 6–12. Ready-made prompts: [`workflows/03-prompt-library.md`](workflows/03-prompt-library.md).
