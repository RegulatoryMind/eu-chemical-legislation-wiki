# Tools

Python 3.9+ only, no extra packages. Run from the repository root.

| Script | What it does |
|---|---|
| `python tools/check_wiki.py` | Quality checks: broken wikilinks, duplicate names, missing frontmatter, analysis pages without Key takeaways, orphan pages, legal texts without a summary. |
| `python tools/build_html.py` | Builds `build/EU Chemical Legislations Wiki.html`: one self-contained offline file with sidebar, full-text search and backlinks. Links to legal texts open the Markdown files in `legal-texts/`. |

`build_html.py` options:

```bash
# keep page addresses (#pN) stable between builds
python tools/build_html.py --previous "build/EU Chemical Legislations Wiki.html"

# link legal texts to GitHub instead of local files
python tools/build_html.py --raw-base https://github.com/RegulatoryMind/eu-chemical-legislation-wiki/blob/main/legal-texts/
```

`template.html` holds the page design (CSS, Markdown renderer, sidebar, search). Edit it to restyle the HTML edition.
