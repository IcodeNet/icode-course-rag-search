# Recap: what we learned

Module 1 started from a hotel whose answers are in its own documents, and asked three questions in turn: how to find a document by its words, how to find it by something closer to meaning, and how to cut long documents so that what is found is the answer and not a page around it. One idea sits under all three lessons. A search is worth only what its scores on a golden set show, and the settings around it (the stop words, BM25's `K1` and `B`, the three results that count, the size of a chunk, its overlap and the word budget) are decisions that a person makes and writes down. The stand-in embeddings made lesson 2 repeatable; they measured the measurement, on spelling, and only a live run measures a real embedding model.

## What each step solved

| Lesson | The problem | What you built | What changes in production |
|---|---|---|---|
| Start here | Not every need is for the same kind of answer | A check of which part of the course answers each need | Start every project by writing down whether it needs a search, a grounded answer, or proof that both stay right |
| 1. Keyword search and BM25, by hand | The front desk needs the right policy at the top, and "it seems to work" is not evidence | Words without stop words, BM25 with its three levers, and recall@3 and MRR on a golden set of 12 questions | A search engine's BM25 with stemming and a tuned stop list, and a golden set of hundreds of real questions, labelled by people and measured again after every change |
| 2. Free local embeddings and similarity | Guests do not use the documents' words | A stand-in embedding from hashed character trigrams, cosine similarity, and the same golden set measured for both searches | A real embedding model, chosen by measuring several on your own golden set, and a vector index that finds the nearest embeddings quickly among millions |
| 3. Chunking compared | A long document found whole buries the answer, and a careless cut splits it | Fixed-size chunks with and without overlap, section chunks, and a rule that keeps the best answer rate within a word budget | Chunks counted in the model's tokens, sections with a size limit and overlap inside long ones, and the comparison run again whenever the documents or the number of chunks passed on change |

## Check questions

```question
id: measured-or-stand-in
prompt: Which of these numbers is evidence about the embedding model all-minilm:22m?
options:
  - The recall@3 of 0.88 that the stand-in embeddings score in lesson 2
  - The recall@3 that python main.py --live prints for lesson 2 on your own computer
  - The 0.79 that BM25 scores in lesson 1
answer: The recall@3 that python main.py --live prints for lesson 2 on your own computer
explanation: >-
  The stand-in compares spelling, not meaning, so its scores show how embedding search and its measurement work.
  BM25's score is about keyword search. Only a live run puts the real model through the golden set.
```

```question
id: two-scores
prompt: Why does the course report both recall@3 and MRR, instead of one number?
options:
  - Because one of them is always wrong
  - Because recall@3 asks whether every right document is in the top three, and MRR asks how near the top the first right one is; a search can do well on one and badly on the other
  - Because MRR is only for embeddings
answer: Because recall@3 asks whether every right document is in the top three, and MRR asks how near the top the first right one is; a search can do well on one and badly on the other
explanation: >-
  In lesson 1, the dog-and-parking question counts 0.5 for recall@3 and 1 for reciprocal rank on the same results.
  Two numbers that ask different questions catch different faults.
```

```question
id: decisions-in-code
prompt: In your own words, which choices in Module 1 were made by people rather than worked out by a program, and why are they named constants in the code?
answer: The stop words, BM25's K1 of 1.2 and B of 0.75, the top three results that count, the trigram length and the 1,024 slots of the stand-in, the 30-word chunks, the 10-word overlap, the 80-word section limit and the 150-word budget. They change the results, so they are named and commented in one place where a reviewer can find, question and change them.
explanation: >-
  A program scores, ranks and counts; the settings around it are decisions. Lesson 3 shows that changing one, the
  number of chunks passed on, changes which strategy the rule keeps.
```

## Further reading

- [Relevance in keyword search (BM25 scoring)](https://learn.microsoft.com/en-us/azure/search/index-similarity-and-scoring): how Azure AI Search uses BM25, and its `k1` and `b` settings.
- [Ollama's API](https://github.com/ollama/ollama/blob/main/docs/api.md): the embed endpoint that lesson 2's `--live` run calls.
- [numpy's linear algebra](https://numpy.org/doc/stable/reference/routines.linalg.html): the lengths and dot products behind cosine similarity.
- [Azure AI Search for Apps and Agents](https://github.com/IcodeNet/senior-ai-engineer-labs): BM25, embeddings and chunking on a cloud service, the course that follows this one on the path.
