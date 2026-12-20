"""Mom-text one-liner entry.

Chosen line (112 characters, one line, all caps in classic mom-text voice):
    MOM HERE HONEY. I SENT "LOVE YOU" TO THE PLUMBER BY MISTAKE. HE SAID
    "LOVE YOU TOO" AND FIXED THE SINK FOR FREE.

Why this line works
-------------------
It is a complete three-beat story inside a single text message. Beat one
establishes the sender and the relationship ("MOM HERE HONEY.") in the
redundant, all-caps way real parents text, so the voice lands before the
joke does. Beat two is the accident: an affectionate sign-off meant for
family went to a tradesman, which is both plausible (recents list, similar
names, fat thumbs) and instantly embarrassing. Beat three is the payoff,
and it pays off twice: the plumber returns the affection instead of
correcting her, and the mistake converts into a free repair. The final
word, "FREE.", is the punchline landing on the most mom-like possible
concern -- she is not mortified, she is delighted, and she is reporting a
bargain. Nothing needs explaining, there is no setup tax, and every clause
either builds character or advances the story.

Other candidates considered
---------------------------
A. MOM HERE HONEY. I SENT "LOVE YOU" TO THE DENTIST BY MISTAKE. HE SAID
   "LOVE YOU TOO" AND MY CLEANING WAS FREE.
B. MOM HERE. I TEXTED YOUR FATHER "MISS YOU" BUT IT WENT TO THE PRIEST.
   HE SAID "I MISS YOU TOO, MY CHILD" AND PRAYED FOR US.
C. HONEY IT'S MOM. I SENT A HEART TO THE LANDLORD BY MISTAKE. HE TOOK
   $50 OFF THE RENT AND CALLS ME DEAR NOW.
D. MOM HERE HONEY. I SENT "LOVE YOU" TO THE PLUMBER BY MISTAKE. HE SAID
   "LOVE YOU TOO" AND NOW HE TEXTS ME EVERY MORNING.
E. MOM HERE. I TOLD THE ELECTRICIAN I LOVED HIM BY MISTAKE. HE FIXED
   THE LIGHTS AND BROUGHT FLOWERS.

Pairwise comparisons
--------------------
Chosen vs A (dentist): A keeps the same skeleton, but a free cleaning is a
smaller, more clinical win than a free sink repair, and "MY CLEANING WAS
FREE" is a flatter final beat than "FIXED THE SINK FOR FREE", which names
a concrete household problem the reader can picture. A plumber in the
contacts is also more textable than a dentist, who is usually reached
through an office number, so the accident reads truer in the chosen line.

Chosen vs B (priest): B has warmth, but the payoff is sentimental rather
than comic, and "PRAYED FOR US" ends soft where the chosen line ends on a
laugh. B also spends characters on "YOUR FATHER" and "MY CHILD" that the
chosen line spends on plot. The plumber's reply is funnier because it is
romantically wrong; the priest's reply is merely kind.

Chosen vs C (landlord): C has a real twist, but "CALLS ME DEAR NOW" adds a
second, slightly uneasy implication that dilutes the single clean joke,
and the "$50" figure invites arithmetic instead of laughter. The chosen
line's benefit is total (the whole job, free) and needs no number to
register, and it closes the story instead of opening a new one.

Chosen vs D (plumber, morning texts): D shares the winning setup but ends
on an ongoing flirtation, which is creepier and less mom-like; the mother
in D is reporting a situation, while the mother in the chosen line is
reporting a victory. "FOR FREE" also gives the reader a final, satisfying
reason the whole accident was worth it, which D never supplies.

Chosen vs E (electrician): E drops the quoted exchange, and the quotes are
the heart of the piece: hearing both messages verbatim is what makes it
feel like a real screenshot. E's flowers are a generic romantic gesture,
whereas the chosen line's free repair is specific, domestic, and exactly
the detail a mom would lead with. E also loses "HONEY", weakening the
voice in the opening beat.

Net: the chosen line is the only candidate where voice, accident, quoted
reply, and a concrete free benefit all fit inside the limit with the
punchline on the final word and no clause wasted.
"""

from pathlib import Path

LINE = (
    'MOM HERE HONEY. I SENT "LOVE YOU" TO THE PLUMBER BY MISTAKE. '
    'HE SAID "LOVE YOU TOO" AND FIXED THE SINK FOR FREE.'
)


def validate(line: str) -> None:
    """Enforce the one-liner rules before anything is written.

    The entry must be a single line (no embedded newline or carriage
    return, so the file holds exactly one line plus its terminator) and
    must fit the 120-character cap. Failing loudly here is better than
    silently submitting an over-length or multi-line entry.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > 120:
        raise ValueError(f"entry is {len(line)} characters; limit is 120")


def main() -> None:
    validate(LINE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
