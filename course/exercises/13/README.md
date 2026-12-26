# Chunking compared

## Concept

The hotel's policies in steps 1.1 and 1.2 were a few sentences each. Its other documents are longer: a guest handbook of 254 words, a spa guide and an events guide. Searching them whole finds the right document, and then hands over far more than the answer: a model given the whole handbook to answer "How much is the deposit?" has to find one sentence among about twenty, and reads all of them on every request. So long documents are cut into **chunks**, pieces small enough to point at one answer, and search runs over the chunks.

Where you cut matters. Cut in the middle of the answer, and no chunk holds it whole: the search can find the right place and still pass on half a sentence. This lesson cuts the same three documents in three ways, plus not at all, and compares them with numbers.

## Theory

**Three ways to cut, and one way not to.**

- **Whole documents:** no cutting. Every answer is in some chunk, and every chunk is long.
- **Fixed-size chunks:** every `CHUNK_WORDS` (30) words, wherever that falls. Simple and even, and blind to sentences: a cut can land in the middle of an answer.
- **Fixed-size chunks with overlap:** the same, but each chunk starts `OVERLAP_WORDS` (10) words before the last one ended, so the words around every cut are in two chunks. An answer of up to ten words that a cut would split is whole in one of them. The price is more chunks, and the same words stored and searched twice.
- **Sections:** cut at the document's own headings, so each chunk is a heading and its paragraphs, a piece that a person wrote to be about one thing. Chunks are uneven: here from 36 to 79 words. A section longer than `SECTION_MAX_WORDS` (80) is cut into fixed-size pieces, so that no chunk grows without limit; in these documents, none is.

Fixed sizes count **words**. Real systems often count **tokens**, the pieces of words that a model reads, which are a little more numerous than words; words are a close enough stand-in to compare chunking strategies on the same text.

**What is measured.** `course_support/handbook.py` holds 12 questions, each with the exact words of its answer as they stand in one document: for "How much does a late check-out cost?", the answer is "A late check-out until 1 pm costs £20". A chunk **contains** an answer when it holds those words whole and in order, ignoring capital letters and line breaks. For each strategy, the course's BM25 search (step 1.1's, in `course_support/retrieval.py`) ranks the chunks for each question, and `measure` reports three numbers:

- **In first:** the share of questions whose first chunk contains the answer.
- **In top 3:** the share whose top three chunks include one that contains it. Three, `TOP_K`, is how many chunks the planned lesson on grounded answers passes to a model.
- **Words sent:** the average number of words in those top three chunks, which is what a model would have to read.

**A rule for choosing, written down first.** `choose` keeps the strategy with the highest "in top 3" rate whose words sent are within `WORD_BUDGET`, 150 words, a choice: the planned lesson on grounded answers passes the chunks to a small local model, which answers faster, and loses its way less, with a short prompt. When two rates are equal, fewer words win. A strategy over the budget is out, however well it finds answers.

## Check questions

```question
id: why-overlap
prompt: Fixed chunks of 30 words with no overlap put the answer in the top three for 75% of the questions; with an overlap of 10 words, 100%. What does the overlap fix?
options:
  - It makes BM25 score better
  - Three answers sit across a cut, so no chunk without overlap holds them whole; with overlap, the words around every cut are in two chunks, and each of those answers is whole in one of them
  - It makes the chunks shorter
answer: Three answers sit across a cut, so no chunk without overlap holds them whole; with overlap, the words around every cut are in two chunks, and each of those answers is whole in one of them
explanation: >-
  The search did not get worse without overlap; the chunks did. When an answer is cut in two, no ranking can hand
  it over whole. Overlap costs more chunks: 27 instead of 19.
```

```question
id: whole-documents-out
prompt: Whole documents put the answer in the top three for every question. Why does the rule not keep them?
options:
  - Because they find the wrong document
  - Because their top three chunks are the three documents, 352 words on average, far over the 150-word budget; the answer is in there, buried among everything else
  - Because whole documents cannot be searched with BM25
answer: Because their top three chunks are the three documents, 352 words on average, far over the 150-word budget; the answer is in there, buried among everything else
explanation: >-
  "Found" is not the only measure. What is passed on has to be read, by a model on every request, and a long
  prompt costs time and invites the model to answer from the wrong sentence.
```

```question
id: sections-first
prompt: Sections put the answer in the first chunk for every question, and fixed chunks with overlap for 67%. Yet the rule keeps fixed chunks with overlap. Why, and when would that change?
options:
  - Because the rule looks at the top three, where both find every answer, and then prefers fewer words (84 against 135); if only the first chunk were passed on, sections would win
  - Because sections are always worse
  - Because fixed chunks are newer
answer: Because the rule looks at the top three, where both find every answer, and then prefers fewer words (84 against 135); if only the first chunk were passed on, sections would win
explanation: >-
  The best strategy depends on how its chunks are used. Run the experiment below with k=1 and the rule keeps
  sections. That is why the rule, and the number of chunks it assumes, is written down before the numbers come in.
```

```question
id: real-chunking
prompt: In your own words, why do real systems often cut by sections or paragraphs and also limit the size of each chunk?
answer: Sections follow the way a person organised the text, so a chunk tends to be about one thing and to keep an answer whole. But real sections can be very long, and a chunk that is too long buries the answer and costs a model more to read, so a size limit cuts the longest sections into pieces, often with overlap.
explanation: >-
  Here every section fits within 80 words, so the limit never cuts. In a real handbook, one section of 2,000 words
  would be cut into pieces, and the overlap question would come back inside it.
```

## Hands-on

`main.py` gives you the settings, each named and explained, `words_of`, which splits a text into words without the "##" marks of its headings, the four `STRATEGIES`, and `chunk_all`, which cuts every document and gives each chunk an id such as `spa-2`. It imports the documents, the questions and the BM25 search from `course_support`. Write five functions, and read `test_main.py` first, because the tests are the specification:

- `fixed_size_chunks(text, size, overlap)`: start each chunk `size - overlap` words after the last, with `range(0, len(words), size - overlap)`, and stop once a chunk reaches the end.
- `section_chunks(text, max_words)`: start a new section at each line that begins with `"## "`, and cut any section longer than `max_words` with `fixed_size_chunks`.
- `contains_answer(chunk, answer)`: `" ".join(text.lower().split())` sets aside capitals and extra spaces; then test with `in`.
- `measure(chunks, questions, k)`: the three numbers above. `bm25_search(question, chunks)[:k]` gives the top ids.
- `choose(results, budget)`: the rule above, or `None` when no strategy fits the budget.

Press **Run tests**, and use **Compare** when you are stuck.

**Then run it.** In a second terminal, from the `course` folder:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/13
python main.py
```

It prints one line per strategy:

| Strategy | Chunks | In first | In top 3 | Words sent |
|---|---|---|---|---|
| Whole documents | 3 | 92% | 100% | 352 |
| Fixed 30 words | 19 | 58% | 75% | 72 |
| Fixed 30 words, overlap 10 | 27 | 67% | 100% | 84 |
| Sections | 10 | 100% | 100% | 135 |

and keeps **fixed 30 words, overlap 10**: every answer in the top three, in 84 words. Without overlap, three answers are cut in two ("donate the saving to the harbour lifeboat crew", "we charge half its price" and "holds a date for 14 days"), so no chunk holds them whole.

**Experiment:** in `main`, change `measure(chunks, CHUNK_QUESTIONS)` to `measure(chunks, CHUNK_QUESTIONS, k=1)`, so that only the first chunk is passed on, and run it again. Sections now win: the answer is in their first chunk every time, in 57 words on average. Then set `OVERLAP_WORDS = 5`, with `k` back at 3: is five words of overlap still enough for these answers?

## Recap and next

You cut long documents into chunks in three ways, measured whether each question's answer lands whole in a chunk near the top, and counted what each strategy passes on. The best strategy depends on how many chunks are used, so the rule and its budget come first. **Next:** the Module 1 recap brings steps 1.1 to 1.3 together.
