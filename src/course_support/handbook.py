"""Harbour View Hotel's long documents: the guest handbook, the spa guide and the events guide, for lesson 3.

Each document is plain text in sections. A section starts with a heading line that begins with "## ", and its
paragraphs follow, with a blank line between paragraphs. Everything in them is invented: Harbour View Hotel is not a
real hotel, and the email address is at example.com, a domain kept for examples.

`CHUNK_QUESTIONS` is a golden set for chunking: guests' questions, each with the exact words of the answer as they
stand in one document. A chunk answers a question when it holds those words whole. Some answers sit in the middle of
a section, some at its end, and some run across two sentences, so a cut in the wrong place splits them.
"""

GUEST_HANDBOOK = """## Arriving

Welcome to Harbour View Hotel. Reception is open day and night, and the duty manager can be reached from any room \
phone by dialling 9. Check-in opens at 3 pm. If you arrive earlier, leave your luggage with the porter and use the \
lounge until your room is ready.

Please show a card in your own name at check-in. We hold a deposit of £50 on it for extras, and release it when you \
leave.

## Your room

Every room has a kettle, a hairdryer and a safe. The safe opens with a four-digit code that you choose yourself; if \
you forget it, reception can open it after checking your identity. Extra pillows and blankets are in the wardrobe.

Rooms are cleaned between 10 am and 2 pm. Hang the green card on your door if you would like us to skip a day, and \
we will donate the saving to the harbour lifeboat crew.

## Eating and drinking

Breakfast is served in the Quay Restaurant from 7 am to 10 am on weekdays and until 11 am at weekends. Dinner is \
served from 6 pm to 9.30 pm, and a table for more than six guests needs booking a day ahead. The bar closes at \
midnight, and room service runs until 10 pm.

## Leaving

Check-out is at 11 am. A late check-out until 1 pm costs £20, if the hotel is not full. Leave your key card in the \
box at reception, and we will email your receipt to the address on your booking.
"""

SPA_GUIDE = """## Opening times

The spa opens from 8 am to 8 pm every day except Christmas Day. The swimming pool and the gym open earlier, at 6 am, \
and close at 9 pm. The sauna and the steam room are for guests aged 16 and over.

## Treatments

Book treatments at the spa desk or by emailing spa@example.com. A full-body massage lasts 60 minutes and costs £75. \
Please arrive 15 minutes early to fill in a short health form.

If you cancel a treatment less than 24 hours before it starts, we charge half its price, because the therapist's \
time cannot be offered to another guest at such short notice.

## What to bring

Robes, towels and slippers are waiting in your room, so bring only a swimming costume. Lockers in the changing \
rooms take a one-pound coin, which you get back when you open them again.
"""

EVENTS_GUIDE = """## Weddings

The Harbour Room seats up to 120 guests for a meal, or 180 standing for a reception. Our events team visits the \
room with you, and holds a date for 14 days while you decide. A deposit of a quarter of the price confirms the \
booking.

## Meetings

Meeting rooms for 4 to 20 people can be booked by the hour, from 8 am to 6 pm. Each has a screen, a whiteboard and \
fast Wi-Fi. Coffee, tea and water are included; lunch can be added for £18 a person.

## Music and noise

Live music in the Harbour Room must stop at 11.30 pm, by agreement with our neighbours on the quay. A disco may run \
until midnight with the doors to the terrace closed. Fireworks are not allowed anywhere on the hotel's grounds.
"""

# (id, title, text) of every long document.
LONG_DOCUMENTS = [
    ("handbook", "Guest handbook", GUEST_HANDBOOK),
    ("spa", "Spa and pool guide", SPA_GUIDE),
    ("events", "Weddings, meetings and events", EVENTS_GUIDE),
]

# (question, the exact words of the answer). A person checked that each answer stands, word for word, in one document.
CHUNK_QUESTIONS = [
    ("How do I reach the duty manager from my room?", "dialling 9"),
    ("How much is the deposit at check-in?", "We hold a deposit of £50"),
    ("What happens if I forget my safe code?", "reception can open it after checking your identity"),
    ("What do you do with the saving if I skip a day of cleaning?", "donate the saving to the harbour lifeboat crew"),
    ("Do I need to book a table for a big group?", "a table for more than six guests needs booking a day ahead"),
    ("How much does a late check-out cost?", "A late check-out until 1 pm costs £20"),
    ("Can a 15-year-old use the sauna?", "The sauna and the steam room are for guests aged 16 and over"),
    ("What if I cancel a massage the day before?", "we charge half its price"),
    ("Do I need a coin for the lockers?", "Lockers in the changing rooms take a one-pound coin"),
    ("How long will you hold a wedding date?", "holds a date for 14 days"),
    ("Can we add lunch to a meeting room?", "lunch can be added for £18 a person"),
    ("When must live music stop?", "Live music in the Harbour Room must stop at 11.30 pm"),
]
