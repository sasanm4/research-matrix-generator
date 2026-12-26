# Research Matrix Generator

Turn a list of sources into a comparison/research matrix in Markdown and CSV, with a transparent credibility score so claims can be checked, not just collected.

## Input

CSV headers: `title,url,publisher,date,type,key_claim,notes`. `sample_sources.csv` is **synthetic sample data** for demonstration.

## Scoring (transparent, adjustable)

- Publisher type: official/academic > established media > blog/forum
- Has a publication date and a direct URL
- Key claim recorded in your own words

Scores are a triage aid, not a truth verdict — always open the source.

## Usage

```bash
python matrix.py sample_sources.csv --markdown matrix.md --csv matrix.csv
```

## Tests

```bash
python -m unittest discover -s tests
```

Part of the portfolio of [Sasan M](https://github.com/sasanm4) — Written Geek Help Delivered.
