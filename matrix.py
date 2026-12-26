"""Build a research/comparison matrix from a source list."""
import argparse
import csv

TYPE_SCORE = {"official": 40, "academic": 40, "government": 40,
              "media": 25, "news": 25, "company": 20, "blog": 10, "forum": 5}
FIELDS = ["title", "publisher", "date", "type", "score", "key_claim", "url", "notes"]

def score_source(row):
    score = TYPE_SCORE.get((row.get("type") or "").strip().lower(), 10)
    if (row.get("date") or "").strip():
        score += 20
    if (row.get("url") or "").strip().startswith(("http://", "https://")):
        score += 20
    if (row.get("key_claim") or "").strip():
        score += 20
    return min(score, 100)

def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()}
                for r in csv.DictReader(f)]
    for r in rows:
        r["score"] = score_source(r)
    return sorted(rows, key=lambda r: -r["score"])

def esc(text):
    return str(text or "").replace("|", "\\|").replace("\n", " ")

def to_markdown(rows):
    lines = ["# Research matrix", "", "| " + " | ".join(FIELDS) + " |",
             "|" + "---|" * len(FIELDS)]
    for r in rows:
        lines.append("| " + " | ".join(esc(r.get(f, "")) for f in FIELDS) + " |")
    lines += ["", "Score is a triage aid, not a truth verdict. Open each source."]
    return "\n".join(lines) + "\n"

def write_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file")
    p.add_argument("--markdown")
    p.add_argument("--csv")
    args = p.parse_args()
    rows = load(args.csv_file)
    md = to_markdown(rows)
    print(md)
    if args.markdown:
        open(args.markdown, "w", encoding="utf-8").write(md)
    if args.csv:
        write_csv(rows, args.csv)
