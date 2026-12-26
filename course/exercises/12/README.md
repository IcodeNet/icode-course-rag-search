# Free local embeddings and similarity

## Concept

Step 1.1's keyword search missed two of the golden set's questions outright. "Can I bring my dog?" found nothing because the pets policy says "dogs", and "Will I get my money back if I cancel?" found nothing because the refunds policy says "refunded" and "cancelled". Guests do not use the documents' own words, and a search that needs them to fails exactly when it matters.

Search by **similarity** works differently. It turns every text into an **embedding**, a list of numbers, so that texts that are alike get lists that are close, and then ranks the documents by how close their list is to the question's. This lesson builds that, measures it on the same golden set as step 1.1 and compares the two searches, with numbers.

## Theory

**An embedding is a list of numbers.** Each number is one **dimension**, and the list can be read as an arrow, a **vector**, in a space with that many directions. An embedding model is made so that texts with similar content get vectors that point in similar directions. Real embedding models are neural networks trained on a great deal of text, so that "money back" and "refund" point the same way although they share no word. They give a few hundred numbers per text, and nobody can say what one number means on its own: only the comparison means something.

**Cosine similarity compares two vectors.** It is the dot product of the two vectors (multiply them number by number and add up) divided by the product of their lengths. It is 1 when they point the same way, 0 when they have nothing in common, and it ignores how long each vector is, so a long document and a short question can still be close. When every vector has length 1 (it is **normalised**), the cosine is just the dot product. `numpy` does both: [`np.dot`](https://numpy.org/doc/stable/reference/generated/numpy.dot.html) and [`np.linalg.norm`](https://numpy.org/doc/stable/reference/generated/numpy.linalg.norm.html) for the length.

**The course's stand-in for a model.** The tests, and `python main.py`, use no model, so that they run offline, on every computer, with the same numbers. They use a **stand-in** that you write in `embed`, and it is honest about what it is: it compares spelling, not meaning.

1. Each word of `tokenise(text)` (step 1.1's words, without the stop words) is marked as `<dog>` and cut into **character trigrams**, pieces of three letters: `<do`, `dog`, `og>`. `NGRAM` is 3, a choice.
2. Each piece is counted in one of `DIMENSIONS` (1,024) slots. Which slot is decided by a **hash**, a function that turns any text into a number, always the same number for the same text: here [`zlib.crc32`](https://docs.python.org/3/library/zlib.html#zlib.crc32), and the remainder after dividing by 1,024. Python's own `hash()` will not do, because it changes each time Python starts. Two different pieces can land in the same slot, a **collision**; with this few pieces and this many slots, collisions are rare and only blur the numbers a little. This trick is called **feature hashing**.
3. The counts are divided by the vector's length, so every embedding has length 1.

So "dog" and "dogs" share two pieces (`<do` and `dog`) of three and four, and their cosine is 2 / (√3 × √4) ≈ **0.577**. The tests check it. "Money back" and "refunded" share no piece, so for the stand-in they have nothing in common. A real model is needed for that.

**Search by similarity always answers.** Keyword search returns nothing when no word matches. Similarity search ranks every document, so the top one is merely the closest, however far that is. That matters for the planned lesson on grounded answers, where an answer must say "I don't know" when the closest document is not close enough.

**Two ways to run this lesson.** Read this before you run anything:

- **The tests, and `python main.py`, use the stand-in.** Its numbers show how embedding search and its measurement work, on spelling. They are not evidence about any real embedding model.
- **`python main.py --live` uses a real embedding model**, `all-minilm:22m` (46 MB), through [Ollama](https://ollama.com/), a free program that runs models on your own computer, if you have set it up. It sends the texts to Ollama's [embed API](https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings) and gets one embedding per text back. Its numbers can differ between computers and versions, so they are yours to read; this lesson quotes none of them.

## Check questions

```question
id: cosine-meaning
prompt: Two embeddings have a cosine similarity of 1. What does that tell you?
options:
  - That the two texts are the same length
  - That the two vectors point the same way, so the embedding model sees the two texts as alike, whatever their lengths
  - That the two texts share exactly one word
answer: That the two vectors point the same way, so the embedding model sees the two texts as alike, whatever their lengths
explanation: >-
  Cosine similarity divides by the lengths, so only the direction counts. That is why a short question can be
  close to a long document.
```

```question
id: why-crc32
prompt: The stand-in picks each piece's slot with zlib.crc32, not with Python's hash(). Why?
options:
  - Because crc32 is faster
  - Because hash() of a text changes each time Python starts, so the slots, the embeddings and the scores would change from run to run; crc32 always gives the same number for the same text
  - Because hash() cannot take text
answer: Because hash() of a text changes each time Python starts, so the slots, the embeddings and the scores would change from run to run; crc32 always gives the same number for the same text
explanation: >-
  Python mixes a random value into hash() for text on purpose, for security. A test that must give the same numbers
  on every computer needs a hash that never changes.
```

```question
id: stand-in-dog
prompt: With the stand-in, "Can I bring my dog?" puts the pets policy only fifth, behind the smoking and parking policies. Why?
options:
  - Because the stand-in understands that smoking is not allowed with dogs
  - Because the stand-in compares spelling, and "bring" ends in the pieces "ing" and "ng>", which "smoking", "vaping" and "parking" share, and those outweigh the two pieces that "dog" shares with "dogs"
  - Because the pets policy is too long
answer: Because the stand-in compares spelling, and "bring" ends in the pieces "ing" and "ng>", which "smoking", "vaping" and "parking" share, and those outweigh the two pieces that "dog" shares with "dogs"
explanation: >-
  The stand-in fixes some of keyword search's misses, such as "cancel" and "cancelled", and makes new ones of its
  own. A real model compares meaning; run --live to see whether it puts the pets policy first.
```

```question
id: stand-in-numbers
prompt: In your own words, what do the stand-in's recall@3 of 0.88 and MRR of 0.93 tell you about all-minilm:22m?
answer: Nothing. The stand-in is a hand-made vectoriser that compares spelling, not a model, so its numbers show how embedding search and its measurement work. Only a live run, with --live, puts the real model through the same golden set.
explanation: >-
  The stand-in makes the tests repeatable and needs no download. Any claim about a real model has to come from
  measuring that model, on your own computer.
```

## Hands-on

`main.py` gives you `ollama_embed`, which asks Ollama for embeddings, `semantic_search`, which embeds every document once and ranks them for each question, and the settings, each named and explained. It imports step 1.1's search and scores from `course_support`. Write four functions, and read `test_main.py` first, because the tests are the specification:

- `char_ngrams(word, n)`: the marked pieces of a word, in order. A slice `marked[i : i + n]` takes one piece.
- `embed(text, dimensions)`: the stand-in embedding. Start from `np.zeros(dimensions)`, add 1 at each piece's slot, then divide by `np.linalg.norm(vector)` unless it is 0.
- `cosine(a, b)`: the dot product over the product of the lengths, and 0.0 when either length is 0.
- `rank_by_similarity(query, vectors, ids)`: every `(id, similarity)`, most similar first, equal ones by the smaller id. `sorted(..., key=lambda pair: (-pair[1], pair[0]))` does both.

Press **Run tests**, and use **Compare** when you are stuck.

**Then run it with the stand-in.** In a second terminal, from the `course` folder:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/12
python main.py
```

The first line says the embeddings come from the stand-in. Then it lists the questions where one search finds a right document in its top three and the other does not: only "Will I get my money back if I cancel?", which BM25 misses and the stand-in finds, through "cancel" and "cancelled". Last, the two searches side by side: **BM25 recall@3 0.79 and MRR 0.83**, **stand-in embeddings recall@3 0.88 and MRR 0.93**. Both still miss the pets policy for the dog question: BM25 finds nothing, and the stand-in puts it fifth.

**Then try a real model (optional).** In the `course` folder, run `npm run local-model`. It checks that Ollama is installed and running, starts it if it is not running, and downloads `all-minilm:22m` (46 MB, once). If Ollama is not installed, it shows how to install it and changes nothing. Then, in the playground folder, run `python main.py --live`. If Ollama is not answering, it says so and names the command to run. Read your own numbers: does the real model find the pets policy for "dog", and the refunds policy for "money back"? Does it lose any question that BM25 gets right? **Experiment:** set `COURSE_EMBEDDING_MODEL=nomic-embed-text` before `--live`, after `ollama pull nomic-embed-text` (274 MB), and compare a larger model on the same golden set.

## Recap and next

You turned text into vectors, compared them with cosine similarity, and measured search by similarity on the same golden set as keyword search. The stand-in shows the mechanics and is honest that it compares spelling; a real embedding model compares meaning, and only measuring it tells you how well. **Next:** step 1.3 cuts long documents into chunks, and compares three ways of doing it.
