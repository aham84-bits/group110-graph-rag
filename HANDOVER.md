# Building the graph from Member 1’s files

Start with `output/chunks.json`. It contains the 373 passages used in the local vector search. Use this same set for the graph comparison. If you start from every page in `output/documents.json`, the graph will have access to material the vector search never saw.

## First example to check

Look up `oecd-p013-00000-4d8704fba4` in the supplied snapshot. The OECD report says India lifted its ban on broken rice on 7 March 2025. The sentence also mentions 9 September 2022, when the ban began. A draft answer picked the earlier date for a question about lifting the ban. This is a useful test for the graph.

Store the two dates separately. Keep broken rice distinct from non-basmati white rice, whose ban ended on 27 September 2024. For wheat, check OECD pages 15 and 16. The quotas for Bhutan and Nepal were exceptions to the prohibition, so keep the original policy and link each exception to it.

## How the files fit together

- Join chunks to documents on `doc_id`. Use `chunk_id` as the unique key when importing the same snapshot again.
- Group documents by `source_id`. The 20 files come from 10 publications. Two extracts from the same report count as one source.
- Use `page` to locate the page in the original PDF, counting from 1. The printed page number may differ. The manifest in `data/dataset_manifest.csv` lists each extract’s original page range.
- For each claim, save the supporting quote, URL, page and chunk ID. Check that `page_text[start:end] == text` in Python. These offsets refer to normalized text and exclude the end position.
- Merge duplicate claims from overlapping chunks. Check figures against the original PDF before importing them because OCR can mix up table columns.

## A question for the graph comparison

Which country sourced grain from Brazil after disruptions in the Black Sea? UNCTAD’s 2024 Review of Maritime Transport names Egypt on PDF page 35. The vector search gave more weight to a general statement about African countries and declined to answer. Check whether linking the disruption, supplier and importer helps retrieve the specific passage.

Return the supporting chunk IDs with each answer so the team can compare them with `rag.ask(question)`. Use the same model, questions and evidence budget for both systems. Keep the examples above for development and reserve new questions for the final evaluation.
