"""Build index.html (the interactive network) from the CSV files in ../data.

Reads data/network_nodes.csv, data/network_edges.csv, and data/corpus.csv,
injects them into interface/template.html, and writes index.html at the
repository root, ready for GitHub Pages. Standard library only.
Run from the repository root:  python scripts/build_interface.py
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def read(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    corpus = {r["id"]: r for r in read("corpus.csv")}
    nodes = {}
    for r in read("network_nodes.csv"):
        col = float(r["col"])
        nodes[r["id"]] = [int(float(r["row"])), int(col) if col.is_integer() else col,
                          r["actor"], r["detail"], r["kind"]]
    edges = []
    for r in read("network_edges.csv"):
        docs = []
        for cid in r["evidence_corpus_ids"].split(";"):
            doc = corpus[cid.strip()]
            label = f"{doc['id']}: {doc['document']}" + (f" ({doc['year']})" if doc["year"] else "")
            docs.append({"t": label, "u": doc["source_url"] or None})
        edges.append([r["source"], r["target"], r["tie_type"], r["description"], docs])
    html = (ROOT / "interface" / "template.html").read_text(encoding="utf-8")
    html = (html.replace("__NODES__", json.dumps(nodes, ensure_ascii=False))
                .replace("__EDGES__", json.dumps(edges, ensure_ascii=False))
                .replace("__NACT__", str(len(nodes)))
                .replace("__NTIES__", str(len(edges))))
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print(f"index.html written: {len(nodes)} actors, {len(edges)} ties.")


if __name__ == "__main__":
    main()
