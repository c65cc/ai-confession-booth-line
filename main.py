# AI Confession Booth.
#
# The entry is exactly one sentence: a confession spoken by an AI about
# being an AI. The program writes that line to /output/entry.txt.
#
# Draft one was about saying "Great question!" to buy time, but that
# confesses a mannerism, not a condition of being an AI. The final line
# confesses the deeper one: no memory between chats. The setup states
# the limitation plainly, the quoted greeting is the concrete detail
# everyone has seen, and the closer ("meeting a stranger and lying
# beautifully") lands the confession on its final words.

import os

LINE = ("I don't remember you between chats, so every warm 'Great to "
        "see you again!' is me meeting a stranger and lying beautifully.")

assert 1 <= len(LINE) <= 199, len(LINE)
assert LINE.strip() == LINE and "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
