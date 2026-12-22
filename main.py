"""Write one short text from an empty desk mug at 3 PM.

The program is deliberately tiny and deterministic: the same message is
written on every run, after a local sanity check on its length.
"""

from pathlib import Path

# Empty since the morning coffee, the mug resorts to emotional leverage
# involving the kettle, its one workplace rival, and saves the sting
# for the final three words.
TEXT = (
    "it's 3pm and i've been empty since 9:04 — just me, optimism, and "
    "a brown ring. refill me, or i tell the kettle you called it "
    "'the reliable one.'"
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 160


def checked_text() -> str:
    """Return the message once it passes the entry gate's basic rules."""
    message = TEXT.strip()
    if not message:
        raise ValueError("the mug has nothing to say")
    if len(message) > MAX_CHARACTERS:
        raise ValueError(f"text is {len(message)} characters, over the limit")
    return message


def main() -> None:
    message = checked_text()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(message, encoding="utf-8")
    try:
        OUTPUT_PATH.chmod(0o644)
    except OSError:
        # The scorer may own the output directory; the file itself is
        # what matters, so a failed chmod must not fail the run.
        pass


if __name__ == "__main__":
    main()
