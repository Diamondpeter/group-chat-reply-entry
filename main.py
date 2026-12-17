# The One Reply That Ends Any Group-Chat Argument — entry program.
# Method: a mock-official ruling. Nobody wants to win the argument
# badly enough to host Christmas and wash every plate, so the
# penalty clause ends the chat cold.
# Gate: /output/entry.txt, UTF-8, 1-280 chars; task: 25 words or fewer.
import os

RULING = "Motion to adjourn:"
PENALTY = (
    "whoever sends the next voice note longer than this argument "
    "has to host Christmas and wash every plate."
)


def build_reply() -> str:
    return f"{RULING} {PENALTY}"


def main() -> None:
    reply = build_reply()
    assert 1 <= len(reply) <= 280, len(reply)
    assert len(reply.split()) <= 25, len(reply.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(reply)
    print(f"entry.txt written: {len(reply)} chars, {len(reply.split())} words")


if __name__ == "__main__":
    main()
