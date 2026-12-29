"""Every waiting script against the words YouTube's rules and advertisers care about, worst first.

  python3 pipeline/risk.py [how many]      a word is only a hint: read the script, then decide (YOUTUBE_RULES.md)
"""
import collections
import glob
import json
import os
import re
import sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORDS = {
    "swear": r"\b(fuck\w*|shit\w*|bitch\w*|ass|asshole|bastard|damn|crap|piss\w*|dick|cunt|slut|whore|wtf|hell)\b",
    "drugs": r"\b(cocaine|heroin|meth|weed|marijuana|cannabis|joint|drugs?|dop\w+|lsd|steroid\w*|pills?|opioid\w*|vape\w*|cigar\w*|smok\w+|amphetamine\w*|adderall)\b",
    "alcohol": r"\b(beer\w*|wine|vodka|whisk\w+|drunk\w*|alcohol\w*|booze|hangover|champagne)\b",
    "selfharm": r"\b(suicid\w*|kill(ed)? (himself|herself|themsel\w+|yourself)|self-harm|eating disorder|anorex\w*)\b",
    "gambl": r"\b(gambl\w*|casino\w*|bet|bets|betting|bookie\w*|wager\w*|jackpot|lottery|roulette|skins?|loot ?box\w*|odds)\b",
    "weapon": r"\b(gun|guns|rifle\w*|shot (him|her|dead)|shooting|shooter|bomb\w*|explo\w+|knife\w*|stab\w*|grenade\w*)\b",
    "death": r"\b(kill\w*|murder\w*|die[sd]?|dead|death|corpse\w*|blood\w*|execut\w+|massacre\w*)\b",
    "hate": r"\b(nazi\w*|racis\w*|slur\w*|gay|homophob\w*|antisemit\w*|terroris\w*|hitler)\b",
    "sex": r"\b(sex\w*|nude\w*|naked|porn\w*|rape\w*|breast\w*|strip\w*)\b",
    "crime": r"\b(rapist|pedo\w*|abus\w*|molest\w*|kidnap\w*|swat\w*|hack\w*)\b",
}
WEIGHT = {"selfharm": 5, "drugs": 3, "gambl": 3, "hate": 3, "sex": 3, "crime": 3, "alcohol": 2, "weapon": 2, "death": 2, "swear": 2}


def main(limit):
    out_already = {x["id"] for x in json.load(open("state/published.json"))} | set(json.load(open("state/shelf.json")))
    day = {x["script"]: x["date"] for q in glob.glob("content/*/queue.json") for x in json.load(open(q))}
    found = []
    for path in glob.glob("content/*/*/*.json"):
        s = json.load(open(path))
        if path.split("/")[1] in ("money", "history", "hidden") or not isinstance(s, dict) or "scenes" not in s or s["id"] in out_already:
            continue
        text = " ".join([s["title"], s.get("summary", "")] + [x.get("narration", "") for x in s["scenes"]] + re.findall(r'"text": "([^"]+)"', json.dumps(s["scenes"])))
        hits, score = collections.OrderedDict(), 0
        for kind, weight in WEIGHT.items():
            m = [x.group(0).lower() for x in re.finditer(WORDS[kind], text, re.I)]
            if m:
                hits[kind], score = sorted(set(m)), score + weight * min(3, len(m))
        if score:
            found.append((score, s["id"], day.get(path, "no date"), s["title"][:70], " ".join(f"{k}:{'/'.join(v[:4])}" for k, v in hits.items())))
    for row in sorted(found, reverse=True)[:limit]:
        print(*row[:3], row[3], "|", row[4])


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 30)
