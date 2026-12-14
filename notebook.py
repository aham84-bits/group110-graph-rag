"""Build a self-contained notebook from the public scripts."""

from pathlib import Path
import json

cells = []


def cell(s, md=False):
    d = dict(
        cell_type="markdown" if md else "code", metadata={}, source=s.splitlines(True)
    )
    if not md:
        d.update(outputs=[], execution_count=None)
    cells.append(d)


cell(
    "# Group 110 | Global food security and export restrictions\nWhen did India lift its ban on broken rice? Look for both dates in the evidence at the end of the notebook. One marks the start of the ban and the other marks its removal.\n\nChoose **Runtime → Run all** on a CPU runtime. The notebook uses a temporary directory, downloads 10 reports and two models, then rebuilds the vector baseline. No API keys or Drive access needed.",
    True,
)
cell("""import tempfile, subprocess, sys, pathlib, json, shutil
root = pathlib.Path(tempfile.mkdtemp(prefix='grain-'))
def run(*args):
    subprocess.run(args, cwd=root, check=True)
if not shutil.which('tesseract'):
    run('apt-get','update','-qq')
    run('apt-get','install','-y','tesseract-ocr','tesseract-ocr-eng')
run(sys.executable,'-m','venv','--without-pip','.venv')
py = str(root/'.venv/bin/python')""")
for name in [
    "requirements.txt",
    "models.sha256",
    "sources.json",
    "fetch_models.py",
    "curate.py",
    "ingest.py",
    "rag.py",
    "verify.py",
    "HANDOVER.md",
    "handover.py",
    "app.py",
]:
    notes = {
        "requirements.txt": "Python packages for the isolated environment",
        "models.sha256": "Checksums for the model files",
        "sources.json": "The ten publications used in the study",
        "fetch_models.py": "Download MiniLM and FLAN-T5 and check each file",
        "curate.py": "Select pages for the short PDFs, text files and images",
        "ingest.py": "Read the pages and keep the source of each passage",
        "rag.py": "Find evidence and decide when to quote it directly",
        "verify.py": "Check the passages and try six questions",
        "HANDOVER.md": "How to match each passage to its original page",
        "handover.py": "Package the graph inputs",
        "app.py": "Save the web interface for local use",
    }
    cell("### " + notes[name] + "\n`" + name + "`", True)
    content = Path(name).read_text()
    assert "'''" not in content
    cell("(root / %r).write_text(r'''%s''', encoding='utf8');" % (name, content))
cell("## Install isolated dependencies and verify model hashes", True)
cell(
    "run(sys.executable,'-m','pip','--python',py,'install','-q','-r','requirements.txt')\nrun(py,'fetch_models.py')"
)
cell("## Curate, extract, OCR and index", True)
cell("run(py,'curate.py')\nrun(py,'ingest.py')\nrun(py,'rag.py','--build')")
cell("## Validate and inspect answers", True)
cell("""run(py,'verify.py')
checks=json.loads((root/'output/checks.json').read_text())
for item in checks:
    print(item['question'])
    print(item['answer'])
    print('Source', ', '.join(item['context_ids']) or 'No passage selected', end=chr(10)*2)
assert len(checks)==6 and '13 May 2022' in checks[0]['answer']
print('Graph input folder',root/'output')""")
cell("## What did the search miss?\nCompare the answer about Brazil with page 35 of UNCTAD’s 2024 maritime review. The report names Egypt. A general statement about African countries can score highly without identifying the importer. This is a useful case for testing the graph.\n\nThe next cell packages the exact passages used here. Save the ZIP before closing Colab so both systems use the same evidence.",True)
cell("""run(py,'handover.py')
archive = root / 'Member2.zip'
try:
    from google.colab import files
except ImportError:
    print(archive)
else:
    files.download(str(archive))""")
Path("Group110.ipynb").write_text(
    json.dumps(
        dict(
            nbformat=4,
            nbformat_minor=4,
            metadata=dict(kernelspec=dict(name="python3", display_name="Python 3")),
            cells=cells,
        ),
        indent=1,
    )
)
