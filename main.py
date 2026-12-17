"""Cold email formula: one trigger, one leak, one reply.

Writes the entry text to /output/entry.txt when that directory exists,
otherwise prints it, so local checks mirror the grader exactly.
"""

import os

ENTRY = """ONE TRIGGER, ONE LEAK, ONE REPLY
Set once: [product], [how], [peer], [result]. Per prospect fill only 4: [name], [trigger], [pain], [company]. Rule: one trigger, one pain, one ask — cut any line that needs a second ask.

SUBJECTS (pick one)
1. [Name], saw [trigger]
2. [Company]'s [pain] leak
3. How [peer] fixed [pain]
4. Worth a look, [Name]?

EMAIL
Hi [Name] — saw [trigger: launch / hire / new site / post]. Teams at that stage usually lose [pain: hours / leads / margin] to one step nobody owns. True at [Company]?
[Product] fixes that step: [how, in 5 words]. [Peer] used it to [result, e.g. cut reporting 6 hrs to 40 mins in 3 weeks].
Reply "map" and I will send a 3-step plan built for [Company] — no call, no deck. If it misses, delete it.
— [Your name]

FOLLOW-UP (day 3, same thread, same brackets)
[Name], quick add: I mapped where [Company] most likely loses [pain] first. Want that one page? Reply "send" — or "close" and I will stop here.
"""


def main() -> None:
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    else:
        print(ENTRY, end="")


if __name__ == "__main__":
    main()
