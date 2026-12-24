"""Empty Mug, 3 PM: The Refill Text
Writes the entry text to /output/entry.txt (gate: 1-159 chars; this entry: 144)."""
import os
ENTRY = "hey. it's me, your mug. 3pm, bone dry, watching you yawn at a meeting that could've been a nap. one refill and i'll pretend this never happened."

def main():
    out = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"; os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
