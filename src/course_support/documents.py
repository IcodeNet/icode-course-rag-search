"""Harbour View Hotel's policies and answers to common questions: the documents that the lessons search.

Every document, name, price and address is invented. Harbour View Hotel is not a real hotel, and the email address is
at example.com, a domain kept for examples that never reaches anyone.

`GOLDEN_SET` is the course's golden set for search: guests' questions, each with the ids of the documents that answer
it, chosen by a person who read every document. A search is measured by how often it finds those documents near the
top of its results. Some questions use the documents' own words, and some ask the same thing in other words (a
"dog" where the document says "dogs", "money back" where it says "refunded"), because real guests do both.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Document:
    """One document: a short id, a title and the text."""

    id: str
    title: str
    text: str

    @property
    def searchable(self) -> str:
        """The text that a search reads: the title and the body together."""
        return f"{self.title}. {self.text}"


DOCUMENTS = [
    Document(
        "D01",
        "Check-in and check-out times",
        "Check-in opens at 3 pm and check-out is at 11 am. Guests who arrive early can leave their luggage at "
        "reception and use the lounge until their room is ready.",
    ),
    Document(
        "D02",
        "Late check-out",
        "A late check-out until 1 pm costs £20 and depends on how busy the hotel is. Ask reception the evening "
        "before you leave.",
    ),
    Document(
        "D03",
        "Cancellations and refunds",
        "Bookings cancelled at least 48 hours before arrival are refunded in full. Cancellations made later are "
        "charged the first night.",
    ),
    Document(
        "D04",
        "Dogs and other pets",
        "Dogs are welcome in ground-floor rooms for £15 a night. Other pets are not allowed, except assistance "
        "animals, which are always welcome and free.",
    ),
    Document(
        "D05",
        "Breakfast",
        "Breakfast is served in the Quay Restaurant from 7 am to 10 am on weekdays and until 11 am at weekends. It is "
        "included in every room rate.",
    ),
    Document(
        "D06",
        "Car parking",
        "The car park has 30 spaces, at £12 a day. Spaces cannot be reserved. Charging an electric car is free for "
        "guests.",
    ),
    Document(
        "D07",
        "Wi-Fi",
        "Free Wi-Fi reaches every room. The network is called HarbourGuest, and the password is printed inside the "
        "wallet that holds your key card.",
    ),
    Document(
        "D08",
        "Swimming pool and gym",
        "The pool and the gym open from 6 am to 9 pm. Children under 16 must be with an adult in the pool.",
    ),
    Document(
        "D09",
        "Lost property",
        "Items left behind are kept for 90 days. Email lostproperty@example.com with your booking number and a "
        "description of the item.",
    ),
    Document(
        "D10",
        "Accessible rooms",
        "Rooms 101 and 102 have wheel-in showers and wide doors. A lift reaches every floor, and a hearing loop "
        "works at reception.",
    ),
    Document(
        "D11",
        "Airport transfers",
        "A taxi to the airport takes about 40 minutes and costs around £55. Reception can book one for you.",
    ),
    Document(
        "D12",
        "Payment and deposits",
        "We take cards and cash. A deposit of £50 is held on a card at check-in for extras, and released when you "
        "leave.",
    ),
    Document(
        "D13",
        "Quiet hours",
        "Quiet hours run from 11 pm to 7 am. Rooms on the harbour side can be noisy on Friday nights, so ask for a "
        "garden-side room if you sleep lightly.",
    ),
    Document(
        "D14",
        "Smoking",
        "Smoking and vaping are not allowed anywhere inside the hotel. A charge of £150 covers the deep cleaning of a "
        "room.",
    ),
]

# The golden set: (question, the ids of every document that answers it). A person chose the ids by reading every
# document; a search is right when it puts them at the top.
GOLDEN_SET = [
    ("What time is check-out?", frozenset({"D01"})),
    ("Can I bring my dog?", frozenset({"D04"})),
    ("How much does parking cost?", frozenset({"D06"})),
    ("Is breakfast included in the price?", frozenset({"D05"})),
    ("What is the Wi-Fi password?", frozenset({"D07"})),
    ("Will I get my money back if I cancel?", frozenset({"D03"})),
    ("I left my phone behind. Who do I contact?", frozenset({"D09"})),
    ("Do you have rooms for wheelchair users?", frozenset({"D10"})),
    ("How do I get to the airport?", frozenset({"D11"})),
    ("When does the swimming pool open?", frozenset({"D08"})),
    ("Can I keep my room until 1 pm?", frozenset({"D02"})),
    ("I am bringing my dog by car. What will the dog and the parking cost?", frozenset({"D04", "D06"})),
]
