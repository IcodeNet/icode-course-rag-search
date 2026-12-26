# Recap: what we learned

Module 0 starts from the questions that Harbour View Hotel's staff and guests ask, and sorts each need by the part of the course that answers it: a search that finds the right document, a grounded answer written from what was found, or the measuring and upkeep that keep both right. Writing down which kind of answer a need has comes before choosing any tool.

There is no hands-on in this step. `notes.md` is yours to fill in.

## What each step solved

| Step | The problem | What you built | What changes in production |
|---|---|---|---|
| 0.1 Start here | Not every need is for the same kind of answer | A check of which part of the course answers each need | Start every project by writing down whether it needs a search, a grounded answer, or proof that both stay right |

## Check questions

```question
id: which-part-find-policy
prompt: The night porter needs the right policy at the top of a list, and no written reply. Which part of the course answers that?
options:
  - Search, because the need is to find the document
  - Grounded answers, because the need is for a written reply
  - Measuring and upkeep, because the documents change
answer: Search, because the need is to find the document
explanation: >-
  The need is for the document itself, at the top of the list. Step 0.1 sorts each need this way before any tool is
  chosen.
```

```question
id: grounded-or-not
prompt: What makes an answer grounded?
options:
  - It is written from the documents found, names its sources, and says "I don't know" when they do not answer
  - It is written by the largest model available
  - It is short
answer: It is written from the documents found, names its sources, and says "I don't know" when they do not answer
explanation: >-
  A grounded answer can be checked against its sources. An answer from a model on its own cannot, however fluent it
  sounds.
```

```question
id: measure-first
prompt: In your own words, why does the course measure search on a golden set instead of trying a few questions by hand?
answer: A golden set is a fixed list of questions with their right documents, so every change to the search is measured the same way, and a number shows whether it got better or worse. A few questions by hand only show that it seems to work.
explanation: >-
  Step 1.1 builds the first golden set and measures keyword search on it with recall@3 and MRR.
```

## Further reading

- [Retrieval-augmented generation in Azure AI Search](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview): what RAG is, and how search and a language model work together.
- [Relevance in keyword search (BM25 scoring)](https://learn.microsoft.com/en-us/azure/search/index-similarity-and-scoring): how a search engine scores a document's words against a question's.

**Next:** step 1.1 writes keyword search by hand, with BM25, and measures it on a golden set of guests' questions.
