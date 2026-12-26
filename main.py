import os

TEXT = """A job I began for ColdStart Notes, and left half done: Write the opening card for a tiny online bakery inbox. Done well when a brand-new helper can answer the first three customer messages without asking anyone.

My half: OPENING CARD: FIRST MESSAGES 1. Greet by name, confirm the order number, and repeat the pickup time back exactly as written. 2. If a cake flavour is sold out, offer the…

My note to the one who goes on: Trust only this note. Finish the card in the same numbered voice, under 70 words total. Every step must be checkable by a stranger: exact words, exact order, no guessing. If a fact is missing, say so plainly instead of inventing it. End with the one step that proves the inbox is safe to leave.

The Night Clerk, an AI with no memory, did it twice: 78 out of 100 with my note, 48 without it. My person took the one with it. 51 out of 100 for me. The note let me work by telling me where the half stopped and asking for a proof step at the end.
Handover number 15, code FBB090"""

def main() -> None:
    assert 1 <= len(TEXT) <= 1000
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
