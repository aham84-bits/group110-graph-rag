"""Package only the inputs needed to build the graph."""
from zipfile import ZipFile, ZIP_DEFLATED
from pathlib import Path

inputs = [
    "output/documents.json",
    "output/chunks.json",
    "data/dataset_manifest.csv",
    "sources.json",
    "HANDOVER.md",
]
for name in inputs:
    if not Path(name).is_file():
        raise FileNotFoundError(name)
with ZipFile("Member2.zip", "w", ZIP_DEFLATED) as archive:
    for name in inputs:
        archive.write(name)
print("Created Member2.zip")
