"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Draft v2 (revised after review of v1).
Review notes: v1's "teach her patience" moral was generic and the
closing phrase did not land as a punchline. V2 gives the elevator a
concrete grudge (a sofa crammed in yesterday), makes the stop openly
deliberate, and saves the joke for the final phrase.
"""

ENTRY = (
    "I stopped between 7 and 8 on purpose: the man from 6 crammed a sofa "
    "in me yesterday, so today he can enjoy the scenic route to nowhere."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
