#!/usr/bin/env python3
"""Flag common AI-writing tells in a text file (or stdin).

Usage:
    python3 check_ai_tells.py draft.txt          # human-readable report
    python3 check_ai_tells.py draft.txt --json   # machine-readable
    cat draft.txt | python3 check_ai_tells.py -

The categories follow references/ai-tells.md. A hit is a prompt to rewrite the
sentence around something concrete, not to swap in a synonym.
"""
import json
import re
import statistics
import sys

VOCAB = [
    r"delv(?:e|es|ed|ing)", r"tapestr(?:y|ies)", r"testament", r"underscor(?:e|es|ed|ing)",
    r"pivotal", r"intricate", r"intricacies", r"meticulous(?:ly)?", r"vibrant",
    r"bolster(?:s|ed|ing)?", r"garner(?:s|ed|ing)?", r"showcas(?:e|es|ed|ing)",
    r"boasts?", r"interplay", r"enduring", r"foster(?:s|ed|ing)?", r"robust",
    r"seamless(?:ly)?", r"realm", r"embark(?:s|ed|ing)?", r"leverag(?:e|es|ed|ing)",
    r"multifaceted", r"holistic", r"transformative", r"elevat(?:e|es|ed|ing)",
    r"empower(?:s|ed|ing|ment)?", r"unlock(?:s|ed|ing)?", r"harness(?:es|ed|ing)?",
    r"cutting-edge", r"game[- ]changer", r"invaluable", r"unwavering",
    r"resonat(?:e|es|ed|ing)", r"aligns? with", r"deep dive", r"ever-evolving",
    r"crucial", r"paramount", r"synerg(?:y|ies)", r"navigat(?:e|es|ing) the complexities",
    r"(?:evolving|digital|business|tech|media|competitive) landscape",
    r"landscape of", r"in today's (?:fast-paced|digital|modern|ever-changing)",
    r"nestled", r"in the heart of", r"rich (?:cultural )?heritage", r"commitment to excellence",
    r"thrilled to (?:announce|share)", r"humbled",
    r"utiliz(?:e|es|ed|ing)", r"facilitat(?:e|es|ed|ing)", r"commenc(?:e|es|ed|ing)", r"endeavou?r",
    r"ecosystem", r"foundational", r"nuanced",
]
CLAUDE_TICS = [
    r"load-bearing", r"honest take", r"belt and suspenders", r"(?:that'?s|the real) unlock",
    r"smoking gun", r"you'?re absolutely right", r"genuinely", r"(?:^|(?<=[.!?] ))honestly(?=,)", r"to be honest",
]
SENTENCE_START_VOCAB = [r"Additionally", r"Moreover", r"Furthermore", r"Notably", r"Ultimately"]

SIGNIFICANCE = [
    r"stands as", r"serves as", r"(?:is|was|stands as) a testament",
    r"plays? an? (?:crucial|pivotal|vital|key|significant|important|central) role",
    r"marks? an? (?:shift|turning point|milestone|new chapter)", r"indelible mark",
    r"deeply rooted", r"pav(?:e|es|ed|ing) the way", r"set(?:s|ting)? the stage",
    r"reflects? (?:a )?broader", r"highlight(?:s|ing)? the importance", r"a reminder that",
    r"the power of", r"more than just",
]
PARTICIPLE_TAIL = r",\s+(?:highlighting|underscoring|emphasizing|showcasing|reflecting|symbolizing|ensuring|fostering|cementing|solidifying|contributing to|demonstrating|illustrating|signaling)\b"
NEG_PARALLEL = [
    r"\bnot (?:just|only|merely|simply)\b[^.!?\n]{0,80}?(?:,|;|—|–|-|\.)\s*(?:but|it'?s|it is|they'?re|this is|we'?re)\b",
    r"\b(?:it|this|that)(?:'s| is)n'?t (?:just )?(?:about )?[^.!?\n]{1,60}?[.,;—–]\s*(?:it|this|that)(?:'s| is)\b",
    r"\b(?:it|this|that)(?: is|'s) not (?:just )?(?:about )?[^.!?\n]{1,60}?[.,;—–]\s*(?:it|this|that)(?:'s| is)\b",
    r"\bisn'?t just\b", r"\bno [^,.\n]{1,30}, no [^,.\n]{1,30}[,.] just\b",
]
TEASERS = [
    r"let'?s dive in", r"let'?s (?:break it down|unpack)", r"here'?s the thing",
    r"here'?s why", r"the (?:result|best part|kicker|catch|twist|secret)\?", r"buckle up",
    r"it'?s (?:important|worth) (?:to note|noting)", r"in summary", r"in conclusion",
    r"^overall,", r"at the end of the day", r"imagine a world", r"in a world where",
    r"have you ever wondered", r"despite these challenges", r"whether you'?re an? .{1,40}? or",
    r"from [a-z ]{3,25} to [a-z ]{3,25}, (?:this|it|we|the)",
    r"here'?s what (?:nobody|no one) tells you", r"here'?s what changed", r"the key is",
    r"stop [a-z]+ing[^.\n]{0,40}\. start", r"unpopular opinion", r"the real problem is",
    r"let'?s be honest", r"drop your thoughts", r"comment (?:yes|below)", r"^agree\?",
    r"without further ado", r"it goes without saying", r"the (?:core insight|key takeaway)",
    r"while [^.\n]{3,80}, it'?s (?:important|worth) (?:to note|noting|remembering)",
]
CHAT = [
    r"great question", r"^certainly!", r"^absolutely!", r"^of course!", r"i hope this helps",
    r"let me know if you'?d like", r"let me know if (?:you want|there'?s anything)",
    r"feel free to (?:reach out|tweak|adjust|ask)", r"don'?t hesitate to", r"happy to help", r"would you like me to",
    r"as an ai", r"you'?re absolutely right", r"here'?s a (?:polished|revised|refined) version",
    r"\[your name\]", r"\[insert", r"as of my (?:last )?knowledge",
]
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅]")


def find(patterns, text, flags=re.IGNORECASE | re.MULTILINE, wrap=True):
    spans = []
    for p in patterns:
        rx = re.compile(rf"\b{p}\b" if wrap else p, flags)
        for m in rx.finditer(text):
            # skip matches overlapping one already counted (e.g. "stands as" inside "stands as a testament")
            if not any(m.start() < e and s < m.end() for s, e, _ in spans):
                spans.append((m.start(), m.end(), m.group(0)))
    return [h for _, _, h in sorted(spans)]


def analyze(text):
    words = re.findall(r"[A-Za-z']+", text)
    n_words = max(len(words), 1)
    prose = re.sub(r"^\s*(?:[-*#>]|\d+\.).*$", "", text, flags=re.MULTILINE)
    sentences = [s for s in re.split(r"(?<=[.!?])\s+|\n+", prose) if s.strip()]
    lengths = [len(s.split()) for s in sentences]
    mean = statistics.mean(lengths) if lengths else 0
    stdev = statistics.pstdev(lengths) if len(lengths) > 1 else 0

    cats = {
        "ai_vocabulary": find(VOCAB, text)
        + find([rf"(?:^|(?<=[.!?]\s)){w}\b" for w in SENTENCE_START_VOCAB], text, re.MULTILINE, wrap=False),
        "significance_inflation": find(SIGNIFICANCE, text),
        "participle_tail": find([PARTICIPLE_TAIL], text, wrap=False),
        "negative_parallelism": find(NEG_PARALLEL, text, wrap=False),
        "teasers_and_formula": find(TEASERS, text),
        "chat_leftovers": find(CHAT, text),
        "claude_tics": find(CLAUDE_TICS, text),
    }
    formatting = {
        "em_dashes": text.count("—") + len(re.findall(r"\s--\s", text)),
        "emoji": len(EMOJI.findall(text)),
        "bold_spans": len(re.findall(r"\*\*[^*]+\*\*", text)),
        "headings": len(re.findall(r"^#{1,6}\s", text, re.MULTILINE)),
    }
    # staccato: runs of 3+ consecutive sentences of <= 5 words
    run = staccato = 0
    full = [len(x.split()) for x in sentences if re.search(r"[.!?]['\")]?\s*$", x)]
    for L in full:
        run = run + 1 if L <= 5 else 0
        if run == 3:
            staccato += 1
    formatting["staccato_runs"] = staccato
    tell_hits = sum(len(v) for v in cats.values())
    # em dashes beyond one per 250 words count as tells
    excess_dashes = max(0, formatting["em_dashes"] - max(1, n_words // 250))
    score = tell_hits + excess_dashes + formatting["emoji"] + staccato
    return {
        "words": len(words),
        "categories": {k: {"count": len(v), "hits": v} for k, v in cats.items()},
        "formatting": formatting,
        "rhythm": {
            "sentences": len(lengths),
            "mean_len": round(mean, 1),
            "stdev_len": round(stdev, 1),
            "burstiness_cv": round(stdev / mean, 2) if mean else 0,
        },
        "tell_score": score,
        "tells_per_100_words": round(100 * score / n_words, 2),
    }


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    src = args[0] if args else "-"
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    r = analyze(text)
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return
    print(f"Words: {r['words']}   Tell score: {r['tell_score']}  ({r['tells_per_100_words']} per 100 words)")
    for k, v in r["categories"].items():
        if v["count"]:
            print(f"  {k}: {v['count']}  -> {', '.join(sorted(set(v['hits'])))}")
    f = r["formatting"]
    print(f"  staccato runs: {f['staccato_runs']}  em dashes: {f['em_dashes']}  emoji: {f['emoji']}  bold: {f['bold_spans']}  headings: {f['headings']}")
    rh = r["rhythm"]
    note = "  (low: sentences too uniform)" if rh["sentences"] >= 5 and rh["burstiness_cv"] < 0.35 else ""
    print(f"  rhythm: {rh['sentences']} sentences, mean {rh['mean_len']} words, variation {rh['burstiness_cv']}{note}")


if __name__ == "__main__":
    main()
