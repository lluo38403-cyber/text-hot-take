"""Entry writer for the Hot Take bounty.
One line, written exactly as given — no edits to the wording."""
import os

ENTRY = "AI coding agents did not make junior developers obsolete; they made senior developers admit their real job was always reading bad code, not writing it."

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()
