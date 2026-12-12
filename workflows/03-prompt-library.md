# Prompt library

Copy-paste prompts for an AI assistant opened in this repository folder (Claude Code, GitHub Copilot agent mode, Cursor, Codex …). The assistant reads [`AGENTS.md`](../AGENTS.md) automatically in most tools; if not, start with prompt 0.

---

### 0. Load the rules
```
Read AGENTS.md and workflows/01-workflows-and-rules.md. Confirm in 5 bullets how the wiki is organised and which rules you must follow before changing any page.
```

### 1. Ask a question (with citations)
```
Using the wiki (start from wiki/index.md), answer: <your question>.
Cite wiki pages and the article / PDF page for every fact. If the wiki does not cover it, say so and tell me which legal text to check. Do not answer from memory.
```
Examples:
- *Which REACH Annex XVII restrictions affect cosmetics, and from when?*
- *How does the new Detergents Regulation use CLP, and what changes on the label?*
- *Which industries are affected by the BPR, and how does each sector law relate to it?*
- *List every deadline in 2027 for food contact materials.*

### 2. Save an answer as an analysis
```
Save your last answer as a new analysis page in wiki/analyses/<folder>/ following the page rules (frontmatter, Key takeaways box, citations). Add it to wiki/index.md and append a log entry.
```

### 3. Ingest new legal texts
```
I added new legal texts to legal-texts/<core-horizontal|industries>/. Run the ingest workflow (workflows/01-workflows-and-rules.md, section 7):
find the new texts, check what each really contains, write the source summaries, create or update the legislation, concept and analysis pages, update the navigation pages and hubs, append to the log, then run python tools/check_wiki.py and report.
```

### 4. Large ingest with parallel agents
```
I added <N> new legal texts. Follow section 8 of workflows/01-workflows-and-rules.md: write a page registry, split the texts across <k> writers using workflows/02-writer-brief-template.md, run the writers in parallel, then a cross-link pass and an integration pass. Finish with python tools/check_wiki.py.
```

### 5. Lint the wiki
```
Run the lint workflow (section 10): contradictions, superseded claims, deadlines that have now passed, orphan pages, missing concept pages and cross-references. Fix what you can, add the rest to wiki/open-questions.md, log it and run python tools/check_wiki.py.
```

### 6. Add a new industry
```
Add the industry "<name>". Its sector laws are <files in legal-texts/industries/>. Create the three industry pages (start here, alignment with core horizontal legislation, deadlines and action checklist), add a row to "Industries - start here" and to the alignment matrix, and update the hubs.
```

### 7. Make the analyses yours
```
Rewrite the Key takeaways box of every page in wiki/analyses/Industries/<Industry>/ for <your role, e.g. "a supplier of preservatives to cosmetics brands">. Keep every bullet grounded in the page, keep the box format, change nothing else.
```

### 8. Check a product against the wiki
```
My product: <type, intended use, key ingredients with CAS numbers, markets>. Using the wiki, list which core horizontal and sector laws apply, the main obligations with article and deadline, and the open risks. Mark every point you could not confirm from the wiki.
```

### 9. Build the offline HTML edition
```
Run python tools/build_html.py and report the page count and unresolved links.
```

### 10. Start a wiki for another jurisdiction
```
Using the same structure and rules, plan a wiki for <UK / US / ...> chemical legislation: list the core horizontal and sector acts I should collect, the folders to create and the changes needed in AGENTS.md. Do not write pages yet.
```
