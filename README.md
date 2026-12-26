# RAG and semantic search, on a laptop

A business keeps what it knows in documents: policies, price lists, handbooks and answers to common questions. Search over them, and RAG (retrieval-augmented generation: a language model that answers from the documents a search finds, and names them), are among the most common AI products, and among the easiest to get wrong without noticing: the search misses the right policy, and the answer sounds right anyway. This course teaches you to build both, measure both with numbers, and keep them right, with free tools on your own computer.

**The goal:** build a search over a business's own documents that finds the right passage, measure how often it does with recall and mean reciprocal rank, write grounded answers that cite their sources and refuse when the documents do not answer, keep each person to the documents they may see, and keep the answers right as the documents change.

**Who it is for:** developers who can read simple Python and want to build search and RAG that they can measure and explain. It builds on [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals) for golden sets, which helps and is not required, and leads into [Azure AI Search for Apps and Agents](https://github.com/IcodeNet/senior-ai-engineer-labs), which runs the same ideas on a cloud service.

**Free and offline.** There is no account, no API key and no charge. The written lessons use plain Python and [numpy](https://numpy.org/doc/stable/), a free Python library for arrays of numbers, on invented documents, and need no model download. Where a lesson uses embeddings, its tests and its plain run use the course's stand-in, a small vectoriser built in numpy and named as such. `python main.py --live` uses a small free embedding model, `all-minilm:22m` (46 MB), on your own computer through [Ollama](https://ollama.com/), if you have set it up; it is optional. Every document, guest and price is invented, so nothing describes a real hotel or person. The last lesson is an optional live step on Azure AI Search, a paid cloud service, and says what it costs before you start.

Every lesson connects a concept, the theory with links to official sources, check questions with explained answers, and a coding task with tests, in [Icode Workshop](https://github.com/IcodeNet/Icode-workshop), the course engine.

## The lessons

The examples follow an invented hotel, called Harbour View Hotel, and its policies and answers to guests' common questions.

| # | Lesson | The idea | You build | Status |
|---|---|---|---|---|
| 0.1 | Start here | The goal, the main terms and the path | A check of which part of the course answers each need | Written |
| 1.1 | Keyword search and BM25, by hand | Words, stop words and the three levers of BM25; recall@k and MRR on a golden set | BM25 in plain Python over the hotel's documents, measured on 12 guests' questions | Written |
| 1.2 | Free local embeddings and similarity | Text as lists of numbers, and cosine similarity | Search by similarity with a stand-in built in numpy, measured on the same golden set and compared with BM25 | Written |
| 1.3 | Chunking compared | Fixed-size pieces, overlap and sections | Three ways to cut long documents, compared on whether the answer lands whole in a chunk near the top, within a word budget | Written |
| – | Hybrid search and rank fusion | Keyword and meaning search together, merged by rank | Reciprocal rank fusion, measured against each search alone | Coming next |
| – | Grounded answers with citations and "I don't know" | An answer only from the passages found, with each claim cited | Answers that cite their passages, and refuse when nothing answers | Coming next |
| – | Access rights in retrieval | Filtering before ranking, so nothing leaks | A search that returns only what each person may see | Coming next |
| – | Retrieval and answer metrics | Measuring the search and the answer separately | A report with recall, MRR, citation checks and refusals | Coming next |
| – | Keeping answers right when documents change | Adding, replacing and removing documents | An index that stays in step with its documents, and tests that prove it | Coming next |
| – | Optional live step on Azure AI Search | The same search on a cloud service, with its cost shown first | The golden set measured on Azure AI Search | Coming next |

The # column is the step number that the workshop shows: the module, a dot, and the step's place in the module. Planned lessons get theirs when they are written. Each module ends with a recap step: [Module 0's](course/exercises/04/README.md) is step 0.2 and [Module 1's](course/exercises/14/README.md) is step 1.4. Each goes back over what each step solved and what changes in production, and has no hands-on.

## Where this course fits

It sits on the path to becoming an AI engineer:

1. [Homer AI](https://github.com/IcodeNet/homer-ai): what is inside a language model, by building a small one.
2. [Prompt engineering with local models](https://github.com/IcodeNet/icode-course-prompt-engineering): ask a model well, and measure the answers.
3. [Classic ML and text analysis](https://github.com/IcodeNet/icode-course-ml-text): small models for numbers, labels, groups and text.
4. [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course): build agents that use tools.
5. [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals): test an agent with golden sets (cases with trusted answers), judges and traces.
6. **This course:** search and grounded answers over a business's own documents, built and measured with free tools.
7. [Azure AI Search for Apps and Agents](https://github.com/IcodeNet/senior-ai-engineer-labs): the same ideas on a cloud service, with security, cost and design decisions.
8. [Generative content and assistants](https://github.com/IcodeNet/icode-course-genai-assistants): text, pictures, video and assistants from generative models, with a person in charge.
9. [Hosting models and synthetic data](https://github.com/IcodeNet/icode-course-models-data): invented data that is safe to share, and models that you host yourself.
10. [AI governance: fairness, explainability and compliance](https://github.com/IcodeNet/icode-course-ai-governance): test models for unfair results, and keep the records that the rules ask for.

None of them is required first.

## What you need

- **Python 3.12 or later**, from [python.org](https://www.python.org/downloads/).
- **Node.js 22.13 or later**, with npm. You write Python; Node.js runs Icode Workshop.
- **Git.**
- **Optional: [Ollama](https://ollama.com/download)**, to try step 1.2 with a real embedding model. `npm run local-model` checks it, starts it and downloads the course's model; it shows how to install Ollama if it is missing, and installs nothing itself. The tests never need it.

## Start

```sh
git clone https://github.com/IcodeNet/icode-course-rag-search.git
cd icode-course-rag-search/course
npm run help     # shows the set-up step by step; it only looks, so run it whenever you are unsure
npm run setup    # installs the course engine and a private Python environment in course/.venv
npm run doctor   # checks the engine, Node.js, Python and the pinned packages
npm start        # opens the workshop at http://127.0.0.1:5173
```

Run every `npm` command in the `course` folder. `npm run setup` installs the exact package versions from [`requirements.lock`](requirements.lock) into a virtual environment, a private folder of Python packages, so nothing is installed system-wide. If another program already uses one of the workshop's ports, `npm start` uses the next free port and prints the address to open.

Pick a lesson, edit **Your code**, then choose **Run tests**. Your work is saved in `course/.workshop/`, which git ignores. **Reset your code to the starter** brings the starter back and keeps a backup.

Each lesson ends with a program to run yourself:

```sh
cd course
source .venv/bin/activate                          # Windows: .venv\Scripts\activate
cd .workshop/tracks/python/playgrounds/11          # the step's folder: 11 for step 1.1
python main.py                                     # add --live in step 1.2 to use the real embedding model, if you have set it up
```

### Run it in the cloud (GitHub Codespaces)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/IcodeNet/icode-course-rag-search)

The dev container comes with Node.js 22, Python 3.12 and Git. When the codespace is created it runs `cd course && npm run setup`; each time a client attaches, the workshop starts and opens in a browser tab (port 5173). Keep the forwarded ports private, the default. Ollama is not in the container, so the `--live` runs are for your own computer; the tests and the plain runs work in the codespace. A codespace runs under your own GitHub account and uses its monthly allowance ([how Codespaces use is measured](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)). Stop it when you take a break. Your progress in `course/.workshop/` lives in the codespace, not in git, so pushing does not save it, and deleting the codespace deletes your progress. Before you delete it, download that folder or copy the files you want to keep.

## Course commands

From `course/`:

| Command | What it does |
|---|---|
| `npm run help` | A set-up tutorial in the terminal: shows what is done, explains each step and gives the next command. It changes nothing |
| `npm run setup` | Installs the engine and the Python environment |
| `npm run doctor` | Checks the engine, Node.js, Python and the packages, and whether Ollama has the course's model (a warning only) |
| `npm run local-model` | Optional: gets Ollama and the course's embedding model, `all-minilm:22m`, ready for step 1.2's `--live` run |
| `npm start` | Starts the workshop |
| `npm run validate` | Checks the course structure and the check questions |
| `npm test` | Checks that every starter fails and every solution passes |
| `npm run test:tools` | Unit tests for the course's runner scripts |
| `npm run certificate -- --name "Your name"` | Issues a certificate once every coding task passes |

From the repository root, with the course's environment active:

| Command | What it does |
|---|---|
| `python -m pytest` | Tests the shared invented documents, the golden sets, the reference search and the model pin in `src/course_support/` |
| `ruff check .` and `ruff format --check .` | Lint (finds likely mistakes) and checks the code layout |

## Continuous integration

[`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs on every push and pull request: the link checker's unit tests and a JSON check of the manifests (`verify`), then set-up, lint, the repository tests, the runner scripts' tests, `validate` and the engine acceptance (`course`). It downloads no model and needs no Ollama. [`.github/workflows/links.yml`](.github/workflows/links.yml) checks external links in changed Markdown files on pull requests, and every link once a week.

## Reporting a problem

In the workshop, the flag in each step header (**Report a problem with this step**) opens a new issue with the step and versions filled in. You can also open one from [Issues](https://github.com/IcodeNet/icode-course-rag-search/issues/new/choose). Never include keys, tokens or personal data.

## Licence

[MIT](LICENSE), copyright iCode.net Limited.
