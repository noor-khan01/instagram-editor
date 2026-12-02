"""Fix names and show words the transcriber gets wrong, so captions are spelled right.

Reads spellings.json from REELS_HOME (~/reels) if it exists, else brand/spellings.json in this skill.
Format: {"heard as (lower case, one or more words)": "Correct spelling", ...}
Works on the word list transcribe.py makes: [{"text", "start", "end"}, ...].
Usage on its own: python3 spellings.py transcript.json  (fixes the file in place)"""
import json, os, re, sys
from pathlib import Path

PUNCT = re.compile(r"^(\W*)(.*?)(\W*)$")

def load():
    home = Path(os.environ.get("REELS_HOME", "~/reels")).expanduser() / "spellings.json"
    here = Path(__file__).resolve().parent.parent / "brand" / "spellings.json"
    for p in (home, here):
        if p.exists():
            return {k.lower().split() and " ".join(k.lower().split()): v for k, v in json.load(open(p)).items() if not k.startswith("_")}
    return {}

def core(t):
    return PUNCT.match(t).group(2).lower()

def fix(words, table=None):
    table = load() if table is None else table
    if not table:
        return words, 0
    keys = sorted(((k.split(), v) for k, v in table.items()), key=lambda kv: -len(kv[0]))
    out, i, n = [], 0, 0
    while i < len(words):
        for ks, v in keys:
            span = words[i:i + len(ks)]
            if len(span) == len(ks) and [core(w["text"]) for w in span] == ks:
                lead = PUNCT.match(span[0]["text"]).group(1)
                trail = PUNCT.match(span[-1]["text"]).group(3)
                vs = v.split()
                if len(vs) == len(span):        # keep each word's own timing (word-by-word captions)
                    for w, t in zip(span, vs):
                        out.append({**w, "text": t})
                    out[-len(vs)]["text"] = lead + out[-len(vs)]["text"]
                    out[-1]["text"] += trail
                else:                            # different word count: one caption word for the whole span
                    out.append({**span[0], "text": lead + v + trail, "end": span[-1]["end"]})
                i += len(span); n += 1
                break
        else:
            out.append(words[i]); i += 1
    return out, n

if __name__ == "__main__":
    p = Path(sys.argv[1])
    words, n = fix(json.load(open(p)))
    json.dump(words, open(p, "w"))
    print(f"spellings: fixed {n}")
