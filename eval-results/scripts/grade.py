"""Grade every run in an iteration dir. Usage: python3 grade.py <iteration-dir> [manual.json]
manual.json: {"<case>/<config>": {"<assertion text>": [passed, "evidence"]}} for judgement calls."""
import json, os, re, sys, importlib.util
spec = importlib.util.spec_from_file_location("c", os.path.expanduser("~/.claude/skills/human-tone-of-voice/scripts/check_ai_tells.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
it = sys.argv[1]; manual = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}

def facts(text, needles):
    miss = [n for n in needles if not re.search(n, text, re.I)]
    return (not miss, "all present" if not miss else f"missing: {miss}")

SPECIFIC = {
 "linkedin-promotion": [lambda t,r: facts(t, [r"three years|3 years", "Airflow", "Snowflake", "Priya", "platform team"]),
                        lambda t,r: (r["formatting"]["emoji"] == 0, f"{r['formatting']['emoji']} emoji")],
 "about-page-bike-shop": [lambda t,r: facts(t, ["Henk", "2011", "Twijnstraat", r"e-bike|conversion"]),
                          lambda t,r: (200 <= r["words"] <= 380, f"{r['words']} words")],
 "rewrite-ai-client-email": [lambda t,r: facts(t, [r"6 January|January 6", "2027", r"8:00", r"20:00", "CET", r"Saturday", r"10:00", r"14:00",
                              r"\+31 20 555 0142", r"support@clearline\.nl", "Marieke de Vries"])],
 "best-man-speech": [lambda t,r: facts(t, ["Daan", "Sofie", r"climbing", "Ghent", "2019", "Ardennes", r"six hours|6 hours"]),
                     lambda t,r: (250 <= r["words"] <= 560, f"{r['words']} words (incl. any wrapper text)")],
 "newsletter-product-update": [lambda t,r: facts(t, [r"shared pots?", "ING", r"twice|double|duplicate", "Android", "widget", "February", "Samsung"]),
                     lambda t,r: (150 <= r["words"] <= 340, f"{r['words']} words (incl. any wrapper text)")],
 "slack-ci-migration": [lambda t,r: facts(t, [r"disk", "Groovy", r"free|cost|included", "Sam", r"read-only", "January"]),
                        lambda t,r: (r["formatting"]["headings"] == 0, f"{r['formatting']['headings']} headings")],
}
for case in sorted(os.listdir(it)):
    md = os.path.join(it, case, "eval_metadata.json")
    if not os.path.exists(md): continue
    A = json.load(open(md))["assertions"]
    for cfg in sorted(d for d in os.listdir(os.path.join(it, case)) if os.path.isdir(os.path.join(it, case, d))):
        f = os.path.join(it, case, cfg, "outputs", "response.md")
        if not os.path.exists(f): continue
        t = open(f).read(); r = c.analyze(t); k = r["categories"]
        def ev(cat): return (k[cat]["count"] == 0, f"{k[cat]['count']} hits {k[cat]['hits']}")
        auto = [ev("ai_vocabulary"), ev("negative_parallelism"),
                (k["significance_inflation"]["count"] + k["participle_tail"]["count"] == 0,
                 f"{k['significance_inflation']['hits'] + k['participle_tail']['hits']}"),
                (r["formatting"]["em_dashes"] <= 1, f"{r['formatting']['em_dashes']} em dashes"),
                ev("chat_leftovers")]
        if len(A) > 5 and A[5].startswith("Contains no hook formulas"):
            hooks = [h for h in k["teasers_and_formula"]["hits"] if re.search(r"here'?s what|the key is|drop your|comment|agree|unpopular|real problem|let'?s be honest|core insight|key takeaway|stop .*start", h, re.I)]
            n6 = len(hooks) + k["claude_tics"]["count"] + r["formatting"]["staccato_runs"]
            auto.append((n6 == 0, f"hooks={hooks} tics={k['claude_tics']['hits']} staccato_runs={r['formatting']['staccato_runs']}"))
        auto += [fn(t, r) for fn in SPECIFIC[case]]
        exps = []
        for i, text in enumerate(A):
            m = manual.get(f"{case}/{cfg}", {}).get(text)
            p, e = (m if m else auto[i]) if i < len(auto) or m else (None, "not graded")
            exps.append({"text": text, "passed": bool(p), "evidence": e})
        n = sum(x["passed"] for x in exps)
        out = {"expectations": exps, "summary": {"passed": n, "failed": len(exps) - n, "total": len(exps), "pass_rate": round(n / len(exps), 2)},
               "checker": {"tell_score": r["tell_score"], "rhythm": r["rhythm"], "formatting": r["formatting"]}}
        json.dump(out, open(os.path.join(it, case, cfg, "grading.json"), "w"), indent=2)
        print(f"{case:26} {cfg:14} {n}/{len(exps)}  tells={r['tell_score']}  fmt={r['formatting']}")
