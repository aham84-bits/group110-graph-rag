# Group 110 | Global food security and export restrictions

India lifted its ban on broken rice in March 2025. The same sentence in the OECD report gives the date the ban began in 2022. Can a search system tell which date answers the question?

This project uses rice and wheat trade reports from 2022 to 2025 to test where vector search works and where it loses context. Each answer links back to a passage so the reader can check the wording.


Open Group110.ipynb in Google Colab and run all cells on CPU. The standalone notebook embeds the Python source and downloads publisher PDFs and checksum-verified models. It requires no Drive mount or API keys.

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
