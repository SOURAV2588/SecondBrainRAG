Problems - 
1. Could not load the markdown files
Answer - Used absolute path instead of relative path to load the markdown files.
2. Answers are mostly correct but incomplete. Why is this happening? How to fix this?
Answer - The model is retrieving n number of answers, that is defaulted to method retrieve in n_results. Increasing it works.
3. Same documents are being ingested multiple times. 
Answer - This is because the code is ingesting the same documents every time it runs. To fix this, we can add a check to
see if the document has already been ingested.
4. Answers are quite slow. Why is this happening? How to fix this?
Answer - This is because the embedding model is being loaded every time a query is made. To fix this, we can move the 
embedding model to a singleton so that it is only loaded once and can be reused for subsequent queries. Same thing 
applies to the chroma_db, which is being loaded every time a query is made. Moving it to a singleton will also help 
with performance.


Predicted Problems - 
Retrieval returns irrelevant chunks → your chunk size may be too large or too small. Try 200 words vs 800 words and compare.
Model ignores the context and makes things up → your prompt structure needs to be more forceful. Experiment with the system prompt.


This works fine for now, but you'll soon hit a related problem — when you update your markdown docs, the index won't automatically reflect the changes since ingestion is being skipped.
When that happens, the quick fix is to just delete the chroma_db/ folder and re-run, which forces a fresh ingest. A more robust solution would be to track file modification timestamps and only re-ingest changed files — but that's a problem for later. Don't over-engineer it now.