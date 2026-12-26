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


## Portfolio Sample: Competitor Research Kit

> **Synthetic portfolio sample:** This description and any example competitors, products, prices, features, or findings used with it are fictional and created only to demonstrate the research format. They are not research about real companies and should not be cited as market evidence.

The Competitor Research Kit turns a list of public sources into a structured, source-backed comparison that a product, marketing, or strategy team can review quickly. It is designed to show the research process clearly: what was compared, where each claim came from, how credible the source appears to be, and what still needs verification.

### What the kit includes

- **Competitor profiles:** positioning, target audience, core offer, and notable strengths and weaknesses.
- **Feature and pricing matrix:** side-by-side comparison in Markdown and CSV, with gaps marked instead of guessed.
- **Source register:** title, URL, publisher, publication date, source type, key claim, and research notes for every source.
- **Credibility scoring:** a transparent triage score based on publisher type, date, and direct URL, as described above.
- **Gap and opportunity summary:** recurring customer needs, underserved segments, and differentiation opportunities supported by the matrix.
- **Executive summary:** the main findings, risks, and recommended next checks in a short decision-ready brief.

### Workflow

1. Define the market, audience, and comparison criteria.
2. Collect public sources into the CSV format used by this project.
3. Record each key claim in your own words and link it to its source.
4. Generate the Markdown and CSV matrices and review low-scoring or undated sources.
5. Summarize only claims that can be traced back to the source register.

### Example use

A synthetic sample might compare three fictional project-management tools on onboarding, integrations, pricing tiers, support, and reporting. The resulting matrix would make differences visible while clearly labeling every company and data point as invented for demonstration.

### Limitations

Competitor information changes quickly. Prices, features, and positioning must be rechecked against current primary sources before any business decision. Credibility scores help prioritize review; they do not prove that a claim is true.
