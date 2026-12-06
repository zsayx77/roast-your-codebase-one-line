import os

# Roast of a real mess every dev recognises: a 900-line utils.py that
# imports itself and still carries a TODO from 2019. The punchline turns
# on the author of that TODO being the speaker, who has given up.
ROAST = "Our utils.py is 900 lines, imports itself, and still carries a TODO from 2019 promising someone will clean it up later \u2014 that someone was me, and I quit."

def main():
    if not (1 <= len(ROAST) <= 180) or "\n" in ROAST or not ROAST.strip():
        raise SystemExit("roast fails the gate: must be 1-180 chars, one line, non-blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)

if __name__ == "__main__":
    main()
