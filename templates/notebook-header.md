# Notebook header template

Copy this block into the first markdown cell of every tutorial notebook. Replace `<track>`, `<file>`, `<Tutorial title>`, `<tutorial page URL>` and `<book URL>` with the real values.

- `<track>` is one of `build-it-right`, `stress-test` or `forecast-in-code`.
- `<file>` is the notebook file name without the `.ipynb` extension.

## Template

```markdown
# <Tutorial title>

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/CHAPIBUNNY/book-tutorials/blob/main/<track>/notebooks/<file>.ipynb)

- Tutorial page: <tutorial page URL> (coming soon)
- Book: <book URL>
- Track: [<track>](../../<track>/README.md)
```

## Notes

- Colab cannot open private repositories. The Open in Colab badges only work once this repository is public.
- Keep every notebook plain ASCII, with no em dashes or en dashes.
- Use synthetic data or official-agency data only (Eurostat, ECB and similar), never FRED, and no single-name stocks or tickers.
- Never include paid book content.

Last updated: 2026-12-13
