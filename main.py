"""Funniest one-line excuse for being late to work (resubmit r2).

Judge order: complete excuse > funny twist / specific absurd detail >
original, not stock > punchy, speakable in one breath > everyday
workplace specificity. Gate: 1-140 chars to /output/entry.txt.
Old r1 line (rank 1158) used a school-trip headcount; this rebuild uses
a completely different scene and avoids stock alarm/traffic/train/lift/
wifi/dog-ate/snooze territory.

Candidates drafted and judged against the criteria:
 1. Lemonade stand: joined the kid next door's lemonade queue as a
    customer and left only after training my replacement.
 2. Lemonade card reader: kid hired me to run his stand's card reader
    and I couldn't quit till I'd trained my replacement. (specific,
    but "run a card reader" is clunky and near the 140 cap)
 3. Self-checkout accused me of stealing, called a manager, and we
    waited while he formally acquitted my bananas. (strong final
    image, but self-checkout grievance is a well-worn meme template)
 4. Building fire drill gave me a clipboard, a hi-vis vest, and
    authority I was legally not ready for. (twist lands soft)
 5. A goose took the crossing, stared me down, and made me yield like
    I was merging onto her motorway. (visual, but animal-crossing
    delays are familiar)
 6. A busker handed me a tambourine, the crowd clapped, and quitting
    mid-song felt like a resignation. (nice workplace echo, slower)
 7. A pigeon got into my building, security formed a committee, and
    I was appointed pigeon liaison. (funny, but no clear time sink)
 8. Helped my neighbour pivot a sofa for twenty minutes and we now
    live on the landing. (good twist, weaker workplace tie)
 9. A dog walker dropped six leads, the dogs chose me, and I had to
    return myself to their owner. (neat reversal, dog territory)
10. The parcel locker opened every door except mine and a crowd
    gathered like I'd won something. (visual, twist is a simile)
11. Security impounded my office chair for speeding and I walked the
    last corridor in disgrace. (implies already at work, muddy)
12. Held a door for a man carrying a mannequin, then had to hold it
    for her entire family. (creepy-funny, delay feels thin)

Winner: candidate 1, the lemonade stand. Freshest scene, a concrete
queue-to-employee escalation, and the joke is saved for the final
words -- "training my replacement" -- which also mirrors real
workplace life (you cannot leave until cover is trained), so it
scores on twist, originality, punch, and workplace specificity at
once. It sounds like something blurted at a desk in one breath.

Revision (second edit): the first draft ran 119 chars, leaving budget
unused, and "joined the queue as a customer" left a causal gap -- how
did a customer end up on staff? The revision spends the spare chars
on the two details that close that gap and raise the absurdity: the
boss is specifically eight years old, and he actively "wouldn't let
me leave" -- a child exercising real managerial authority over an
adult who is already late for his actual job. A further tightening
put the kid-boss up front as the subject and dropped the "I stopped
at" throat-clearing, landing safely under the 140 cap in both
characters and UTF-8 bytes. The final-words twist is kept intact.
"""

import os

# Finisher verified 2026-12-25: 119/140 chars (21 spare), twist in the
# final words ("trained my replacement"); line left byte-identical.
LINE = (
    "Sorry I'm late — the eight-year-old next door wouldn't let me "
    "leave his lemonade stand till I'd trained my replacement."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
