#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup to /output/entry.txt (1-130 chars, ~20 words).
Judge brief: clear feline grievance, genuinely funny comic idea,
unmistakably feline voice (keyboards, laps, being ignored), concrete
home-office detail, sharp opening and a closing line that lands.

Candidates weighed (~20 words each):
  1. "One star. He moved my sunbeam, took my keyboard, and calls it
     'work'. I have filed a formal complaint. With my claws." — concrete,
     good closer, but the grievance is a list of two complaints.
  2. "One star. The human sits on MY chair all day, ignores me, and
     types loudly. The Wi-Fi is the only thing here that works." — the
     Wi-Fi punchline is about the setup, not the cat.
  3. "One star. He bought a standing desk. I used to sleep on his lap;
     now I sleep on his feet, like a peasant." — funny, but the joke is
     about the desk, not a grievance with a punchline.
  4. "One star. Meetings all day, not one addressed to me. I knocked his
     coffee over. It was the highlight of my week." — good voice, but the
     coffee knock is a side gag, not the review's point.
  5. "One star. He stares at a glowing rectangle for nine hours and calls
     it work. I stare at a wall and they call it 'being a cat'." — the
     parallel is clever, but it reads as a complaint about fairness, not
     a review of the setup.
  6. "One star. My human's 'office' has no sunny windowsill, no treats
     drawer, and a keyboard he won't share. Zero stars if I could." —
     a list of complaints; the closer is a shrug.
  7. "One star. I sat on his keyboard during a big call. He apologised
     to THEM. I am the victim here." — very funny, concrete, but the
     keyboard-during-a-call gag is the most common cat joke there is.
  8. "One star. He works from home now, so I never get a moment's peace
     — and still, somehow, he ignores me all day." — the contradiction
     is nice, but there is no concrete office detail.
  9. "One star. The chair is mine. The keyboard is mine. The human is
     merely staff — and the staff is underperforming." — every word is
     the cat's worldview: everything is mine, the human is staff, and
     staff get performance reviews. Concrete detail, sharp opening,
     closing punchline. Exactly 20 words.
 10. "One star. He mutes himself to yell at me, then unmutes to sound
     professional. I have seen the truth. It is bleak." — funny, but
     the mute/unmute detail needs the reader to know video calls.

Pick: candidate 9, with a star glyph opening the review. The review reads
as a performance review written by the boss — and the boss is the cat.
"""

import os

LINE = (
    "\u2605 One star. The chair is mine. The keyboard is mine. "
    "The human is merely staff \u2014 and the staff is underperforming."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # One short review, 1-130 chars, ~20 words, nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
