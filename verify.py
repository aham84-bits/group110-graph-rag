from rag import *
from collections import Counter

docs = json.load(open("output/documents.json"))
assert (
    len(docs) == 20 and list(Counter(d["category"] for d in docs).values()) == [5] * 4
)
pages = {(d["doc_id"], p["page"]): p["text"] for d in docs for p in d["pages"]}
assert all(len(d["pages"][0]["text"]) > 250 for d in docs if d["category"] == "images")
assert len(set(c["chunk_id"] for c in chunks)) == len(chunks)
assert set(d["doc_id"] for d in docs) == set(c["doc_id"] for c in chunks)
assert faiss.read_index("output/vector.faiss").ntotal == len(chunks)
for c in chunks:
    assert pages[c["doc_id"], c["page"]][c["start"] : c["end"]] == c["text"]
    assert len(tok.encode(c["text"]).ids) <= 256
for (d, p), s in pages.items():
    rows = [c for c in chunks if (c["doc_id"], c["page"]) == (d, p)]
    if rows:
        assert rows[0]["start"] == 0 and rows[-1]["end"] == len(s)
        assert all(a["end"] >= b["start"] for a, b in zip(rows, rows[1:]))
spans = json.loads((base / "sentences.json").read_text())
vectors = np.load(base / "sentences.npy", mmap_mode="r")
assert vectors.shape == (len(spans), 384)
assert all(0 <= i < len(chunks) and sentence in chunks[i]["text"] for sentence, i in spans)
print(f"{len(docs)} documents, {len(chunks)} passages, {len(spans)} sentence vectors")
cases = [
    (
        "When did India introduce an export prohibition on wheat and meslin?",
        "13 May 2022",
    ),
    ("When did India lift the export prohibition on broken rice?", "7 March 2025"),
    (
        "When did India lift the export prohibition on non-basmati white rice?",
        "27 September 2024",
    ),
    (
        "Which country sourced grain from Brazil after disruptions in the Black Sea?",
        "Egypt",
    ),
    (
        "What initiative enabled Ukrainian grain exports through the Black Sea?",
        "Black Sea Grain Initiative",
    ),
    ("Who won the Wimbledon tennis singles title?", None),
]
results = []
for q, target in cases:
    r = ask(q)
    rank = next(
        (
            i + 1
            for i, h in enumerate(r["evidence"])
            if target and target.lower() in h.get("passage", h["text"]).lower()
        ),
        None,
    )
    print(target, rank, r["answer"], r["evidence"][0]["score"], flush=True)
    results.append(dict(question=q, expected=target, rank=rank, **r))
(base / "checks.json").write_text(json.dumps(results, indent=2))
