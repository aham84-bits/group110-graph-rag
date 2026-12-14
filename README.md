# Group 110 | Global food security and export restrictions

India lifted its ban on broken rice in March 2025. The same sentence in the OECD report gives the date the ban began in 2022. Can a search system tell which date answers the question?

This project uses rice and wheat trade reports from 2022 to 2025 to test where vector search works and where it loses context. The app shows the source page alongside each answer.

[Open the notebook in Colab](https://colab.research.google.com/github/aham84-bits/group110-graph-rag/blob/main/Group110.ipynb) and run all cells on CPU. The standalone notebook embeds the Python source and downloads publisher PDFs and checksum-verified models. It requires no Drive mount or API keys.

## Local run

Use Python 3.12 on Linux with curl, Tesseract and English language data installed.

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python fetch_models.py
    python curate.py
    python ingest.py
    python rag.py --build
    python verify.py
    python app.py

Visit http://127.0.0.1:8080. See HANDOVER.md for the graph integration schema. Rebuild the notebook with `python notebook.py` after editing scripts.

## Scope and limits

Twenty files come from ten publications. Fifteen are attributed page extracts. Publisher URLs and page selections are in sources.json and curate.py. Source rights remain with publishers. Changes to upstream files or OCR can change the output. Keep a common snapshot for comparisons.

MiniLM embeds overlapping chunks and sentences. FAISS finds chunk neighbors. A sentence search selects evidence for FLAN-T5 Small. The system may abstain even with relevant evidence, particularly for cross-document questions. The six development queries check behavior, not held-out accuracy. Manually verify table values and policy dates.

Models from https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2 and https://huggingface.co/Xenova/flan-t5-small are downloaded at runtime.


## What the local run showed

The 20 files produced 373 passages. Four of the five questions about grain trade returned the expected date or name. The system declined to answer the unrelated tennis question. The remaining case is useful for testing the graph.

We asked which country turned to Brazil for grain after disruptions in the Black Sea. The closest sentence mentioned African countries in general. Its similarity score was 0.61, below the 0.65 cutoff. The answer appears on [page 35 of UNCTAD’s 2024 report](https://unctad.org/system/files/official-document/rmt2024_en.pdf#page=35), which names Egypt. A graph search could follow the link between the disruption and the change in suppliers.

## Passing the data to Member 2

Run the last notebook cell to create `Member2.zip`. Download it before the runtime closes. For a local run, use `python handover.py` after verification. Both routes package the same files. Share the ZIP with the team separately and keep the public repository limited to code and documentation.
