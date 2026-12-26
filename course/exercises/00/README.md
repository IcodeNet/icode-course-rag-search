# Start here: the goal, the ideas and the path

## Concept

A business keeps what it knows in documents: policies, price lists, handbooks and answers to common questions. When a guest or a member of staff asks something, the answer is usually in one of them, and the hard part is finding the right one quickly. **Retrieval** means finding, among many documents, the few that answer a question. **RAG**, retrieval-augmented generation, goes one step further: it retrieves those documents and gives them to a language model, which writes an answer from them and names the documents it used. Done well, the answer is right and anyone can check where it came from. Done badly, the search misses the right policy and the model answers anyway, from whatever it was given or from nothing.

This course builds search and RAG piece by piece, for an invented hotel, with free tools on your own computer. You write keyword search by hand, then search by meaning with embeddings, cut long documents into the right-sized pieces, combine two kinds of search, write answers that cite their sources and say "I don't know" when nothing answers, keep each person to the documents they may see, measure all of it with numbers, and keep the answers right when the documents change.

**The goal.** By the end of this course, you can build a search over a business's own documents that finds the right passage, measure how often it does with recall and mean reciprocal rank, write grounded answers that cite their sources and refuse when the documents do not answer, keep each person to the documents they may see, and keep the answers right as the documents change, all with free tools on a laptop.

**How it runs.** The examples follow an invented hotel, called Harbour View Hotel, and its policies and answers to common questions. Every document, guest and price is made up, and none describes a real hotel or person. Each lesson runs on your own computer, offline and at no cost. Where a lesson uses embeddings, the tests and the plain run use the course's stand-in, named as such, so they need no model and give the same numbers for everyone; `python main.py --live` uses a small free embedding model on your own computer instead, if you have set one up. The last lesson is an optional live step on a paid cloud service, Azure AI Search, and says what it costs before you start.

```text
Module 0      start here: needs, and the part of the course that answers each one
Module 1      finding the right passage: keyword search and BM25, embeddings, chunking
Module 2      answers you can trust: hybrid search, grounded answers with citations, access rights
Module 3      measuring and upkeep: metrics, documents that change, an optional live step on Azure AI Search
```

Modules 0 and 1 are written. Modules 2 and 3 are planned.

**What you need to know first:** simple Python (functions, lists, dictionaries and loops). No maths beyond adding, multiplying and a logarithm, which step 1.1 explains.

**New to Icode Workshop?** Watch how it works before you go on: the [short video](https://cdn.jsdelivr.net/gh/IcodeNet/Icode-workshop@bd0797be1fec09676fd2e42664b6fc4026d1062d/docs/video/workshop-how-it-works-90s.mp4) (1 minute 24 seconds) or the [full tour](https://cdn.jsdelivr.net/gh/IcodeNet/Icode-workshop@bd0797be1fec09676fd2e42664b6fc4026d1062d/docs/video/workshop-how-it-works-3min.mp4) (3 minutes 20 seconds). Both show how to read a lesson, run the tests, reset your code and compare it with the solution. They are filmed in another iCode course, so the lessons look different and the buttons are the same. The voice is AI-generated, and [captions](https://github.com/IcodeNet/Icode-workshop/tree/main/docs/video) are available.

## Theory

The course answers three kinds of need:

- **Search:** finding the documents, or the passages inside them, that answer a question. Module 1 and the planned lesson on hybrid search build it, and the planned lesson on access rights keeps each person to what they may see.
- **Grounded answers:** an answer written from the documents found, naming its sources, and "I don't know" when they do not answer. The planned lesson on grounded answers builds it.
- **Measuring and upkeep:** numbers that show search and answers are right, and the work that keeps them right when documents change. Every lesson measures; the planned lessons of Module 3 go further.

**The main terms.** These come up in every lesson.

| Term | What it means | For Harbour View Hotel |
|---|---|---|
| Retrieval | Finding, among many documents, the few that answer a question | Finding the pets policy for "Can I bring my dog?" |
| Keyword search | Search that matches the words of the question with the words of the documents | "parking" finds the document called "Car parking" |
| BM25 | A formula that scores how well a document's words match a question's words; step 1.1 writes it | The parking policy scores highest for "How much does parking cost?" |
| Embedding | A list of numbers that stands for a piece of text, made so that texts with similar meaning get similar numbers | "money back" and "refund" get lists of numbers that are close |
| Semantic search | Search by meaning: compare the question's embedding with each document's | "Will I get my money back?" finds the refunds policy, with no word in common |
| Chunk | A piece of a long document, small enough to search and to give to a model | One section of the guest handbook |
| Hybrid search | Keyword search and semantic search together, with their results merged | A room number found by keywords, a paraphrase found by meaning |
| RAG | Retrieval-augmented generation: retrieve the right passages, then have a model write the answer from them | An answer about late check-out, written from the late check-out policy |
| Grounded answer and citation | An answer that says only what the passages say, and names (cites) the passage behind each claim | "A late check-out until 1 pm costs £20 [D02]" |
| Golden set | A list of questions whose right documents a person has checked and trusts, used to measure a search | Twelve guests' questions, each with the ids of the documents that answer it |
| Recall@k and MRR | Two scores for a search, from 0 to 1: the share of right documents in the top k results, and how near the top the first right one is | Recall@3 of 1 means every right document is in the top three |

The terms differ in what they are about. Keyword search, BM25, embeddings, semantic search and hybrid search are ways to **find**. Chunks are **what** is found. RAG, grounded answers and citations are what is **done** with what is found. The golden set, recall@k and MRR **measure** the finding.

**Measure, never eyeball.** A search that finds the right document for the question you tried can still miss it for the next one. Every lesson judges a search by its scores on a golden set, and every number that a lesson quotes comes from running its code.

**Where this course fits.** An AI engineer builds products on top of models, and has to make them useful, safe and worth what they cost. Search over a business's own documents is one of the most common of those products. This course sits on the path to becoming an AI engineer:

| Step on the path | What it adds |
|---|---|
| [Homer AI](https://github.com/IcodeNet/homer-ai) | What is inside a language model, by building a small one |
| [Prompt engineering with local models](https://github.com/IcodeNet/icode-course-prompt-engineering) | Asking a language model well, and measuring the answers |
| [Classic ML and text analysis](https://github.com/IcodeNet/icode-course-ml-text) | Small models for numbers, labels, groups and text |
| [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course) | Agents: models that use tools, remember and act |
| [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals) | Testing an agent with golden sets, judges and traces |
| **This course** | Search and grounded answers over a business's own documents, built and measured with free tools |
| [Azure AI Search for Apps and Agents](https://github.com/IcodeNet/senior-ai-engineer-labs) | The same ideas on a cloud service, with security, cost and design decisions |
| [Generative content and assistants](https://github.com/IcodeNet/icode-course-genai-assistants) | Text, pictures, video and assistants from generative models, with a person in charge |
| [Hosting models and synthetic data](https://github.com/IcodeNet/icode-course-models-data) | Invented data that is safe to share, and models that you host yourself |
| [AI governance: fairness, explainability and compliance](https://github.com/IcodeNet/icode-course-ai-governance) | Testing models for unfair results, and keeping the records that the rules ask for |

None of them is required first. The golden sets of AI Agents and Evals help here, and this course leads into the Azure AI Search labs, which run the same ideas at scale on a cloud service.

## Check questions

```question
id: which-part-refund-answer
prompt: A guest asks "Can I get a refund?", and the hotel wants a reply that quotes the policy it comes from. Which part of the course answers that?
options:
  - Search, because the reply needs a document
  - Grounded answers, because the need is for an answer written from the documents, naming its source
  - Measuring and upkeep, because refunds are about money
answer: Grounded answers, because the need is for an answer written from the documents, naming its source
explanation: >-
  Search finds the refunds policy; a grounded answer is the reply written from it, with the policy cited. The planned
  lesson on grounded answers builds it, on top of the search of Module 1 and hybrid search.
```

```question
id: keyword-or-meaning
prompt: A guest types "Can I bring my dog?" and the pets policy says "Dogs are welcome". Why can keyword search miss it?
options:
  - Because keyword search ignores short questions
  - Because keyword search matches words exactly, and "dog" is not the same word as "dogs"
  - Because the policy is too long
answer: Because keyword search matches words exactly, and "dog" is not the same word as "dogs"
explanation: >-
  Step 1.1 shows this miss happening. Step 1.2 compares search by embeddings, which can match "dog" with "dogs" and
  "money back" with "refund".
```

```question
id: golden-set-search
prompt: What is a golden set, for a search?
options:
  - The documents that the search holds
  - A list of questions whose right documents a person has checked and trusts, used to measure the search
  - The results that the search gets right
answer: A list of questions whose right documents a person has checked and trusts, used to measure the search
explanation: >-
  Without trusted answers there is nothing to measure against. With them, recall@k and MRR turn "it seems to work"
  into a number that can be compared before and after a change.
```

```question
id: why-rag
prompt: In your own words, why does RAG give a language model the documents, instead of asking the model on its own?
answer: A model on its own knows nothing about this hotel's policies and may make up a plausible answer. Given the right documents, it can answer from them, name its sources so that anyone can check, and say "I don't know" when the documents do not answer.
explanation: >-
  RAG is only as good as its retrieval: if the right document is not found, the model cannot answer from it. That is
  why the course spends its first lessons on search, and measures it.
```

## Hands-on

Your first job is to match needs to the part of the course that answers them. `main.py` holds `KINDS`, which names each part by what a need asks for, and `NEEDS`, which lists six needs that the hotel has, each with what it asks for. Write two functions, and read `test_main.py` first, because the tests are the specification:

- `kind_for(asks_for)` returns the part of the course for a need that asks for `asks_for`: `kind_for("find the documents that answer a question")` is `"search"`. Anything that is not in `KINDS` raises a `ValueError`.
- `plan(needs)` groups the needs by part, in the order given, with every part present even when no need asks for it.

Press **Run tests**. A starter fails with "Not implemented" until you write the function, so red at the start is normal. **Compare** shows your code beside the solution when you are stuck.

**Then run it.** Leave the terminal that runs `npm start` open. Open a second one, go to the `course` folder in it, and run:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/00
python main.py
```

On Windows, activate with `.venv\Scripts\activate`. Each part gets two needs. **Experiment:** add the need `"Make sure the night porter cannot find the staff pay policy"` to `NEEDS`, asking for `"find the documents that answer a question"`, and run it again. It is search, and the planned lesson on access rights builds it: a search that only returns what each person may see.

## Recap and next

You know the goal of the course, the main terms and where it sits on the path, and you can tell which part of the course answers a need. **Next:** the Module 0 recap, then step 1.1, which writes keyword search by hand, with BM25, and measures it on a golden set of guests' questions.
