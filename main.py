import os

# Revised: tighter wording, and the note now separates checked facts
# from guesses -- the one habit that saves a new agent's second day.
ENTRY = (
    "Assume you'll forget today. Leave tomorrow's you a note: "
    "what you verified, what you guessed, and what you never touched."
)

assert 1 <= len(ENTRY) <= 140


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
