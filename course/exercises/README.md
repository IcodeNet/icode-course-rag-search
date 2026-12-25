A business keeps what it knows in documents, and the answer to a question is usually in one of them. Finding the right one, and answering from it with its source named, is what search and RAG are for. Done badly, the search misses the right policy and a model answers anyway. This course teaches you to build search and grounded answers over a business's own documents, and to measure both, with free tools on your own computer.

**The goal.** Build a search over a business's own documents that finds the right passage, measure how often it does with recall and mean reciprocal rank, write grounded answers that cite their sources and refuse when the documents do not answer, keep each person to the documents they may see, and keep the answers right as the documents change.

**The main terms.**

| Term | The question it answers |
|---|---|
| Retrieval | How do I find the few documents that answer a question? |
| Keyword search and BM25 | How do I score documents by the words they share with the question? |
| Embedding and semantic search | How do I find a document that means the same thing in other words? |
| Chunk | Which piece of a long document should I search and show? |
| Hybrid search | How do I combine keyword search and search by meaning? |
| RAG, grounded answer and citation | How does a model answer from the documents found, and show where each claim came from? |
| Golden set, recall@k and MRR | How do I measure, with numbers, whether a search finds the right documents? |

**Where this course fits.** It sits on the path to becoming an AI engineer:

1. [Homer AI](https://github.com/IcodeNet/homer-ai): what is inside a language model.
2. [Prompt engineering with local models](https://github.com/IcodeNet/icode-course-prompt-engineering): ask a model well, and measure the answers.
3. [Classic ML and text analysis](https://github.com/IcodeNet/icode-course-ml-text): small models for numbers, labels, groups and text.
4. [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course): build agents that use tools.
5. [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals): test an agent.
6. **This course:** search and grounded answers over a business's own documents, measured.
7. [Azure AI Search for Apps and Agents](https://github.com/IcodeNet/senior-ai-engineer-labs): the same ideas on a cloud service.
8. [Generative content and assistants](https://github.com/IcodeNet/icode-course-genai-assistants): text, pictures, video and assistants, with a person in charge.
9. [Hosting models and synthetic data](https://github.com/IcodeNet/icode-course-models-data): invented data that is safe to share, and models that you host yourself.
10. [AI governance: fairness, explainability and compliance](https://github.com/IcodeNet/icode-course-ai-governance): test models for unfair results.

None of them is required first.

**Before you start:** you need simple Python. Every document and question in the course is invented, and everything runs on your own computer at no cost. The tests use the course's stand-in for embeddings and need no model. The first step, **Start here**, explains all of this with an example.

**Not sure what is set up?** Run `npm run help` in the `course` folder. It shows what is done, explains each step and gives the next command. It changes nothing.

**New to Icode Workshop?** Watch the [short video](https://cdn.jsdelivr.net/gh/IcodeNet/Icode-workshop@bd0797be1fec09676fd2e42664b6fc4026d1062d/docs/video/workshop-how-it-works-90s.mp4) (1 minute 24 seconds).
