"""Start here: the needs an invented hotel has, and the part of this course that answers each one.

Run it with `python main.py`. Everything in it is invented.
"""

# The three parts of this course. Each one is named by what the need asks for.
KINDS = {
    "find the documents that answer a question": "search",
    "an answer written from the documents, with its sources": "grounded answers",
    "proof that search and answers are right, and stay right": "measuring and upkeep",
}

# Needs that the invented Harbour View Hotel has, each with what it asks for.
NEEDS = {
    "Staff type 'dog' and find the pets policy, even though it says 'dogs'": (
        "find the documents that answer a question"
    ),
    "Find the right paragraph of a long guest handbook, not the whole handbook": (
        "find the documents that answer a question"
    ),
    "Reply to a guest's question about refunds, quoting the policy it comes from": (
        "an answer written from the documents, with its sources"
    ),
    "Say 'I don't know' when no document answers the question": (
        "an answer written from the documents, with its sources"
    ),
    "Show, with numbers, that search finds the right policy for most questions": (
        "proof that search and answers are right, and stay right"
    ),
    "Stop answering from last year's prices once the price list changes": (
        "proof that search and answers are right, and stay right"
    ),
}


def kind_for(asks_for: str) -> str:
    """Return the part of the course, from KINDS, for a need that asks for `asks_for`.

    Raise `ValueError("Unknown need: <asks_for>")` when `asks_for` is not one of the keys of KINDS.
    """
    if asks_for not in KINDS:
        raise ValueError(f"Unknown need: {asks_for}")
    return KINDS[asks_for]


def plan(needs: dict[str, str]) -> dict[str, list[str]]:
    """Group the needs by part of the course: {part: [needs, in the order given]}.

    Every part in KINDS is a key, in the order of KINDS, even when no need asks for it.
    """
    grouped: dict[str, list[str]] = {kind: [] for kind in KINDS.values()}
    for need, asks_for in needs.items():
        grouped[kind_for(asks_for)].append(need)
    return grouped


def main() -> None:
    for kind, needs in plan(NEEDS).items():
        print(f"{kind}:")
        for need in needs:
            print(f"  {need}")


if __name__ == "__main__":
    main()
