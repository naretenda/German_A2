import json
import re
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent

text = (root / "data copy" / "vocab.js").read_text(encoding="utf-8")
vocab = json.loads(text.split("const VOCAB = ", 1)[1].strip().rstrip(";"))

MIN_TOPIC, MAX_TOPIC = 20, 120

for row in vocab:
    assert row["de"] and row["en"] and row["topic"], f"missing field: {row}"
    if "art" in row:
        assert row["art"] in ("der", "die", "das"), f"bad article: {row}"
        assert row["noun"], f"article without noun: {row}"
        assert row["de"].startswith(f'{row["art"]} {row["noun"]}'), f"article/noun mismatch: {row}"

dupes = [word for word, n in Counter(r["de"] for r in vocab).items() if n > 1]
assert not dupes, f"duplicate German words: {dupes}"

topics = Counter(r["topic"] for r in vocab)
for topic, count in topics.items():
    assert MIN_TOPIC <= count <= MAX_TOPIC, f"topic size out of range: {topic}={count}"

print(f"words={len(vocab)} topics={len(topics)} drill_nouns={sum('art' in r for r in vocab)}")
for topic, count in topics.items():
    drill = sum(1 for r in vocab if r["topic"] == topic and "art" in r)
    print(f"{count:4d}  {topic} (drill {drill})")

# Which alphabetical headwords from the Wortliste aren't in the game?
wordlist = root / "wortliste_a2.md"
if wordlist.exists():
    known = {w.lower() for r in vocab for w in re.findall(r"[^\W\d_]+", r["de"])}
    left_out = []
    for line in wordlist.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ") or line.startswith("| Wort "):
            continue
        for entry in line.split("|")[1].split("<br>"):
            entry = re.sub(r"^\s*(der/die|der/das|der|die|das)\s+", "", entry).replace("(", "").replace(")", "")
            found = re.match(r"\s*([^\W\d_]+)", entry)
            if found and found.group(1).lower() not in known:
                left_out.append(entry.split(",")[0].strip())
    print(f"left out from the Wortliste: {len(left_out)}")
    print(", ".join(left_out))

print("check_ok")
