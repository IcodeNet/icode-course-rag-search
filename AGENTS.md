# AGENTS.md: repository rules for AI coding agents

## Mission
Build **RAG and semantic search, on a laptop** as an Icode Workshop course in `course/`, for people who can read simple Python and want to build search and grounded answers over a business's own documents that they can measure and explain. A learner writes keyword search with BM25 by hand; searches by meaning with embeddings; compares ways of cutting long documents into chunks; merges keyword and meaning search with rank fusion; writes answers that cite their passages and say "I don't know" when nothing answers; keeps each person to the documents they may see; measures the search and the answer separately; and keeps the answers right when documents are added, replaced or removed. An optional last step runs the same golden set on Azure AI Search. Every step connects a concept, check questions, working code and automated tests, and every claim in a lesson is backed by a source or a test.

## The course plan
- **Problem:** a business's answers are in its own documents, and a search that misses the right one, or a model that answers without it, gives a confident wrong answer that nobody can trace back to a source.
- **Goal:** build a search that finds the right passage, measured with recall@k and MRR on a golden set; write grounded answers that cite their sources and refuse when the documents do not answer; keep each person to what they may see; and keep the answers right as documents change.
- **Domains:** retrieval-augmented generation (RAG) and semantic search and question answering.
- **Main terms:** retrieval, keyword search, BM25, embedding, semantic search, chunk, hybrid search, rank fusion, RAG, grounded answer, citation, golden set, recall@k, MRR.
- **Before:** simple Python. [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals) (golden sets) and [Prompt engineering with local models](https://github.com/IcodeNet/icode-course-prompt-engineering) help and are not required.
- **Lessons:** Start here (needs, and the part of the course that answers each) → 1 keyword search and BM25 by hand → 2 free local embeddings and similarity → 3 chunking compared → 4 hybrid search and rank fusion → 5 grounded answers with citations and "I don't know" → 6 access rights in retrieval → 7 retrieval and answer metrics → 8 keeping answers right when documents change → 9 optional live step on Azure AI Search.
- **Modules:** Module 1 · Finding the right passage (steps 1.1–1.3, recap step 1.4, folders `11`–`14`); Module 2 · Answers you can trust (hybrid search, grounded answers, access rights, then a recap; folders from `20`); Module 3 · Measuring and keeping it right (metrics, documents that change, the optional cloud step, then a recap; folders from `30`). This split is a plan, to confirm when the lesson on hybrid search is written.
- **Ends with:** a measured search and grounded-answer service over the hotel's documents, with access rights and updates, and the same golden set run on a cloud search service.
- **Reuses, as ideas and links, never as copied text:** the [Azure AI Search labs](https://github.com/IcodeNet/senior-ai-engineer-labs) modules 1–8 (made local), [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course) lesson 07 (retrieval and RAG) and [Homer AI](https://github.com/IcodeNet/homer-ai) chapter 09 (grounded answers with BM25).
- **Next:** [Azure AI Search for Apps and Agents](https://github.com/IcodeNet/senior-ai-engineer-labs), which runs the same ideas on a cloud service, with security, cost and design decisions.

## Source of truth
- This file holds durable repository rules, not chat history.
- `README.md` states what the course is and how to run it; `course/course.json` defines its modules and step order; each lesson (`course/exercises/<NN>/README.md`) defines a step's scope.
- `docs/learner-review-rubric.md` is the review the course passes before it is listed. [`docs/authoring.md`](docs/authoring.md) holds the step-numbering rule; the full authoring guide is in [icode-course-template](https://github.com/IcodeNet/icode-course-template).
- Do not invent decisions. When instructions conflict, ask rather than silently changing scope.

## Rules that never change
1. **Python first.** The one track is `python`. Lessons, starters, tests and solutions are Python. Other languages are a later, separate decision.
2. **Invented data only.** Every document, question, guest and price is invented, written by hand in `course_support` and the lessons, or generated in code with a fixed seed. No real hotel, person, customer, employer or organisation appears in any document, email, question, example or name. Harbour View Hotel is invented. Contact details are the never-real kind, such as addresses at example.com.
3. **Offline and free.** No lesson needs a network, an API key or a paid service, except the planned optional cloud lesson, which is optional, prints its cost before it starts, and whose tests need no cloud account. A lesson that uses a model uses a small, free one through Ollama on the learner's own computer, pinned in `course/package.json` (`config.embeddingModel`, `all-minilm:22m`; the planned lesson on grounded answers adds `config.localModel`, `qwen2.5:0.5b`, for answers), in `course/icode/python-env.mjs` and in `src/course_support/live.py`, with tests that the pins agree, and its tests and plain run (`python main.py`) pass without it, on a stand-in that the lesson names as one: hand-written replies for a language model, labelled hand-written, and a documented deterministic vectoriser for embeddings. `python main.py --live` asks the real model. No lesson quotes a number from a live model: its numbers are the learner's to read. CI has no network beyond setup and downloads no model. Keep CI small: it runs on every pull request.
4. **British English** in every learner-facing word: colour, behaviour, organisation, catalogue, licence (noun), artefact, tokenise. Code identifiers keep the libraries' own spelling.
5. **Present tense only.** Lessons, READMEs, docs, code comments, test names and UI text describe what exists now and why, as if written fresh today. Never mention history: no "was step NN", "formerly", "renamed", "replaces", "moved from", "previously", "now does X instead of Y", and no references to old commits. Name planned work only as a plan ("A later module covers documents that change"). History belongs in commit messages and PR descriptions.
6. **Explain every term** the first time a lesson uses it, in plain English: token, stop word, inverse document frequency, embedding, cosine similarity, chunk, overlap and the rest. Keep the technical term; add the explanation beside it.
7. **Public repository, learner-facing content.** Course files carry no internal project names, ticket numbers, tooling names or planning references. A learner can read every word.
8. **Measure, never eyeball.** A search is judged by its scores on a golden set (recall@k, MRR, answers found inside a chunk), and an answer by checks with numbers or a yes and no (citations that exist, refusals when nothing answers), never by how it looks. A number measured on a stand-in shows how a measurement works, and is never presented as evidence about a real model.
9. **No unexplained numbers.** Every threshold, seed, setting, share or tolerance is a named constant with a comment saying what it means and whether it is a choice. Every number quoted in a lesson comes from running its `main.py`, and a test checks it.

## Course structure
- `course/` is a standalone npm project that runs the Python course. The engine is pinned by commit in `course/icode/engine.json`; change the pin only in its own reviewed PR, after `npm test` passes on the new commit.
- The Python code of the course lives at the repository root: `pyproject.toml` pins the direct dependencies exactly, `requirements.lock` pins everything (regenerate it with `uv pip compile pyproject.toml --universal --python-version 3.12 -o requirements.lock`), and `src/course_support/` is the package the lessons import (the shared invented documents and golden sets, the reference search in `retrieval.py` that later lessons build on, and the `--live` settings in `live.py`). `tests/` holds the repository's own tests.
- Modules are listed in `course/course.json`. Module 0 is the introduction (step 0.1, folder `00`): it states the goal, defines the main terms and places the course on the learning path. Folder IDs: a block per module, ascending, recap last; never reuse an ID a published course has used, so gaps are fine. Each module owns the block `M0`–`M9`, where M is its number (Module 1 owns `10`–`19`, Module 2 owns `20`–`29`), and every module ends with exactly one recap step. Learners see module and step numbers (`0.1`, `1.2`), never folder IDs, so lessons and docs write a step as step 1.2. Once a course is published, keep its step IDs. Step IDs rise in order within a module; only the recap may sit out of order. Never reuse an ID a published course has used. To add a step later, pick an unused ID that keeps the order. Numbering steps with spare IDs between them (for example `10`, `12`, `14`) leaves room. See [`docs/authoring.md`](docs/authoring.md).
- Each step folder holds `lab.json` (`"runtime": "python"`, `"entry": "main.py"`), `README.md`, `problem/` (failing starter and tests) and `solution/` (passing). The test files are identical in both. Step logic stays inside its step; once a lesson is written, its search may also live in `course_support` as a reference, so that later lessons build on a search known to be right, with a repository test that it gives the numbers the lesson quotes. A step's tests are named `test_*.py`.
- Dependencies are exact versions in `pyproject.toml`. Check the versions on PyPI before each lesson that needs a new package, and update `requirements.lock` in the same PR.

## Lab lifecycle
Every hands-on step is written in this order:
1. **Lesson:** Concept, then Theory, written for someone meeting the idea for the first time.
2. **Check questions:** 3–5 questions in the format of the engine's `docs/check-questions.md`, each with an explanation of why the answer is right.
3. **Failing starter:** `problem/` with each function raising `NotImplementedError("Not implemented: <name>")`.
4. **Tests:** the specification, identical in `problem/` and `solution/`, on invented data.
5. **Solution:** `solution/` passes every test.
6. **Recap:** the module's recap step (`"isRecap": true`): what each step solved, what changes in production, check questions and Further reading.

## Data, cost and secrets
- Lessons use the Python standard library, and numpy where they need arrays, on the CPU, with small invented document sets so that a test runs in seconds on a laptop.
- Heavy libraries (such as PyTorch, sentence-transformers and vector databases) are not used: embeddings come from the course's own stand-in in tests and from Ollama with `--live`. A lesson never claims a result of an optional path that the course has not run.
- No lesson's tests use a paid provider, a cloud account, the network or a model download. A local model is optional for the learner and never needed by CI.
- Never commit credentials, API keys, tokens, connection strings or private data. Commit `.env.example` placeholders only.
- Use synthetic data only in examples, fixtures and tests. No real hotels, people, customers, employers, email addresses or phone numbers.
- All lesson text, examples and code are original. Never copy another course.

## Evidence-first delivery
- No statement without evidence. Never claim something is implemented, tested, reviewed, merged or complete without a verifiable artefact: a commit SHA, a CI run, test output or a PR.
- Distinguish planned, implemented, committed locally, pushed, CI verified and complete. A local commit is not a push; a green check proves only what it ran.
- Report the commands you ran and their results, what is untested, and any limitations.
- Check every API name against the installed version before it goes into a lesson (`python -c "import numpy; ..."`, or the package source), and link the official documentation for it.

## Pull requests and review
- Small PRs: one lesson, one fix or one tooling change each, with CI green (`verify`, `course`, link health).
- **Independent review:** the author never reviews their own PR. An agent cannot self-certify its work; a review names who or what ran it and records its output.
- Every review includes a human-reader check of learner-facing text: no unexplained ids, numbers or codes; technical terms kept and explained in simple English.
- Every change updates the documentation it affects (README lesson table, `docs/`).
- Before a course is listed, it passes the learner review in `docs/learner-review-rubric.md`, with every finding fixed or recorded as a decision.

## Definition of done
A step is done when its lesson, check questions, starter, tests, solution and recap entry exist; `npm run validate` and `npm test` pass in `course/`; `python -m pytest`, `ruff check .` and `ruff format --check .` pass at the root; its links pass the link check; and any cost is documented.
