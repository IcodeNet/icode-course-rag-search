# Keyword search and BM25, by hand

## Concept

Harbour View Hotel keeps 14 short documents: its policies and the answers to the questions guests ask most, from check-out times to the Wi-Fi password. The front desk wants to type a guest's question and see the right document at the top. The oldest way to do that, and still one of the best, is **keyword search**: score each document by how well its words match the question's words, and list the documents from the highest score down.

This lesson writes keyword search by hand, with **BM25**, the scoring formula that most search engines use by default, and then measures it on a **golden set** of guests' questions with two numbers, recall@3 and MRR. It also shows where keyword search fails, which is where the next lessons start.

## Theory

**From text to words.** A search does not read sentences; it compares words. `tokenise` turns a text into **tokens**, here lower-case words made of letters and digits, so that "Check-in" gives `check` and `in`. It then drops **stop words**: words such as "the", "is" and "what", which appear everywhere and say nothing about what a question is about. The list is in `STOP_WORDS`, chosen by hand for this course. Nothing else is done to the words: "dog" and "dogs" stay different words, and that has a cost, which you will see.

**What BM25 rewards.** BM25 ("best matching", version 25 of a family of formulas) gives each document a score for a question by adding up a weight for each distinct question word that the document contains. The weight has three levers:

- **Rare words count for more.** A word in few documents tells you more than a word in many. This is the **inverse document frequency**, idf: with N documents, of which n contain the word, `idf = ln(1 + (N - n + 0.5) / (n + 0.5))`. `ln` is the natural logarithm, `math.log` in Python: it grows slowly, so a word in 1 document of 14 is worth more than one in 7 of 14, and not 7 times more.
- **Repeats count, less and less.** The second mention of a word adds less than the first, and the tenth almost nothing. The setting `K1` (1.2) controls how fast the extra worth runs out. With `K1 = 0`, repeats count for nothing.
- **Long documents are held back.** A word in a short document is a stronger sign than the same word in a long one, which mentions many things. The setting `B` (0.75) controls how much: 0 ignores length, 1 corrects for it in full.

Together, for a document d with |d| words, where a question word appears tf times (its term frequency) and avgdl is the average document length:

```text
weight = idf * tf * (K1 + 1) / (tf + K1 * (1 - B + B * |d| / avgdl))
score  = the sum of the weights of the question's distinct words that d contains
```

`K1 = 1.2` and `B = 0.75` are the defaults of Lucene, the library behind many search engines, and of [Azure AI Search, which documents BM25 and its two settings](https://learn.microsoft.com/en-us/azure/search/index-similarity-and-scoring). They are a starting point, not a law.

**A worked example.** Four tiny documents, already tokenised: `pool towels reception`, `pool pool open early`, `gym open late` and `breakfast served daily early`. So N = 4 and avgdl = 14 / 4 = 3.5. For the question `pool towels`, "pool" is in two documents and "towels" in one, so idf(pool) = ln(1 + 2.5 / 2.5) = ln 2 ≈ 0.693 and idf(towels) = ln(1 + 3.5 / 1.5) ≈ 1.204. The first document has each word once and three words in all, so each weight is divided by 1 + 1.2 × (0.25 + 0.75 × 3 / 3.5) ≈ 2.071: pool adds 0.736 and towels 1.279, a score of **2.015**. The second has "pool" twice and four words: 0.693 × 2 × 2.2 / (2 + 1.2 × 1.107) ≈ **0.916**. Two mentions of a common word score less than one mention each of a common word and a rare one. The other two documents contain neither word and score 0. The tests check these numbers.

**How a search is measured.** A golden set, `course_support/documents.py`, holds 12 guests' questions, each with the ids of the documents that answer it, chosen by a person who read every document. Eleven questions have one right document and one has two. Two scores, each from 0 to 1, say how well a search does on them:

- **Recall@k** ("recall at k"): the share of a question's right documents that are in the first k results. `TOP_K` is 3, a choice: the planned lesson on grounded answers gives a model the top three passages, so a right document in fourth place is as good as not found. For the question with two right documents, finding one of them in the top three gives 0.5.
- **Reciprocal rank**: 1 divided by the place of the first right document. First place gives 1, second 0.5, third 0.33, and none found gives 0. Its average over the questions is the **mean reciprocal rank**, **MRR**. It rewards putting a right document at the very top, which is where a busy person looks.

Each is averaged over the golden set. A search that scores well on one question you happened to try can still score badly on the set.

**Ties and order.** When two documents score the same, `search` puts the smaller id first. Without a rule like this, the order of equal scores can change from run to run, and so can recall@3.

## Check questions

```question
id: rare-words
prompt: In the worked example, "towels" adds 1.279 to the first document's score and "pool" adds 0.736, though each appears once. Why?
options:
  - Because "towels" is a longer word
  - Because "towels" is in one document of four and "pool" in two, so "towels" has the higher inverse document frequency
  - Because the first document is short
answer: Because "towels" is in one document of four and "pool" in two, so "towels" has the higher inverse document frequency
explanation: >-
  Both words share the same length correction, because they are in the same document. Only the idf differs: a word
  that few documents contain separates them better, so it weighs more.
```

```question
id: dog-not-found
prompt: For "Can I bring my dog?", BM25 finds no document at all, though the pets policy says "Dogs are welcome". Why?
options:
  - Because BM25 cannot handle short questions
  - Because after the stop words go, the question's words are "bring" and "dog", and no document contains either; "dogs" is a different word
  - Because the pets policy scores below 0
answer: Because after the stop words go, the question's words are "bring" and "dog", and no document contains either; "dogs" is a different word
explanation: >-
  Keyword search matches words exactly. Real search engines soften this with stemming, which cuts words to a common
  root, and step 1.2 tries search by meaning, which needs no shared word at all.
```

```question
id: recall-or-mrr
prompt: The run prints recall@3 0.79 and MRR 0.83. The dog-and-parking question finds the parking policy first and misses the pets policy. How does it count in each?
options:
  - 0.5 for recall@3, because one of its two right documents is in the top three, and 1 for reciprocal rank, because the first result is right
  - 1 for both, because a right document is first
  - 0 for both, because one right document is missing
answer: 0.5 for recall@3, because one of its two right documents is in the top three, and 1 for reciprocal rank, because the first result is right
explanation: >-
  Recall asks whether every right document was found; reciprocal rank asks only how high the first one is. That is
  why the two scores differ on the same results, and why a search is measured with both.
```

```question
id: why-golden-set
prompt: In your own words, why measure a search on a golden set instead of trying a few questions and reading the results?
answer: A few questions that you chose show only that the search works for those questions, usually the ones you expected to work. A golden set holds many questions with right answers that a person checked beforehand, including the hard ones, so the scores show how the search does in general and can be compared before and after a change.
explanation: >-
  Here, the obvious questions all work. The golden set also holds "dog" for "dogs" and "money back" for "refunded",
  and those are the ones that show what keyword search cannot do.
```

## Hands-on

`main.py` gives you the settings, each named and explained, and `evaluate`, which runs a search over the golden set and averages the scores. It imports the documents and the golden set from `course_support`. Write five functions, and read `test_main.py` first, because the tests are the specification:

- `tokenise(text)`: the lower-case words, without the stop words. `re.findall(r"[a-z0-9]+", text.lower())` finds the words.
- `bm25_scores(query, documents)`: one score per document, by the formula above. `collections.Counter` counts how often each word appears; count each distinct question word once, with `set(query)`.
- `search(question)`: the ids of the documents with a score above 0, best first, ties broken by the smaller id. Each document's `searchable` text is its title and body together.
- `recall_at_k(ranked, relevant, k)` and `reciprocal_rank(ranked, relevant)`: the two scores, for one question.

Press **Run tests**, and use **Compare** when you are stuck.

**Then run it.** In a second terminal, from the `course` folder:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/11
python main.py
```

It prints each question with its top three documents and the place of the first right one, then the averages: **recall@3 0.79** and **MRR 0.83**. Ten questions find a right document in first place. Two find nothing: "Can I bring my dog?" (the policy says "dogs") and "Will I get my money back if I cancel?" (the policy says "refunded" and "cancelled"). The dog-and-parking question finds the parking policy first, then the breakfast and pool times: its "I am" matches the "am" of "7 am" and "6 am".

**Experiment:** add `"am"` to `STOP_WORDS` and run it again. The breakfast and pool documents drop out of that question's results, and a question such as "Is breakfast before 8 am?" would lose its "am" too. Stop words cut both ways. Then put `"am"` back, set `B = 0` and run it again. Recall@3 and MRR stay the same, and one place changes: for the dog-and-parking question, third place goes from the short pool document to the longer check-in document, because length no longer holds the longer one back. Documents of such similar length give the length correction little to do.

## Recap and next

You turned text into words, wrote BM25 with its three levers, and measured a search on a golden set with recall@3 and MRR. Keyword search is exact, fast and easy to explain, and it misses any question that uses other words than the documents. **Next:** step 1.2 searches by meaning, with embeddings, and measures it on the same golden set.
