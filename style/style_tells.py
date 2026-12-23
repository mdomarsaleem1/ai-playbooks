"""Count common machine-writing habits in a Markdown draft. Regex only, no models."""
import re, sys, json

FAMILIES = {
 "stock_frame": r"\b(?:the (?:question|constraint|challenge|point|key|real issue|deciding question|binding requirement|practical starting point|highest-return step|first review|headline number)(?: that matters)? is\b|a useful (?:test|financial review|way)\b|shows the arithmetic|which means\b|in other words|put simply|at its core|the reality is|the truth is|here(?:'s| is) (?:the|why|how))",
 "not_x_but_y": r"\brather than\b|\bis not the problem\b|\bis rarely\b[^.]*?;\s*it is\b|\bnot \w+(?: \w+)? but\b|, not (?:a |an |the )?\w+[^,.]*[.]|\binstead of\b",
 "intensifier": r"\b(?:genuine(?:ly)?|significant(?:ly)?|clearly|credible|honest(?:ly)?|sound|disciplined|practical|actually|truly|robust|meaningful|crucial|critical|essential|deserves?)\b",
 "summary_opener": r"(?:^|(?<=[.!?] ))(?:Together|In short|Ultimately|Overall|In sum|Taken together|In the end|This means|The result)\b",
 "while_contrast": r",\s(?:while|whereas)\b",
 "triad_list": r"\b[\w-]+(?: [\w-]+)?, [\w-]+(?: [\w-]+)?,? (?:and|or) [\w-]+",
}
CLOSER = re.compile(r"\b(?:will decide|compounds?|amplif\w+|worth (?:building|running)|is the capability|matters\b|the advantage|raises confidence|stays scarce|remains the scarce|actually (?:spends|decide))", re.I)

def paras(md):
    out = []
    for b in re.split(r"\n\s*\n", md):
        b = b.strip()
        if not b or b[0] in "#[|!-" or b.startswith("*Note") or re.fullmatch(r"\*\*Exhibit \d.*\*\*", b): continue
        out.append(re.sub(r"<[^>]+>|\*\*|\*", "", b))
    return out

def sents(p): return [s for s in re.split(r"(?<=[.!?])\s+", p) if s]

def tells(md):
    ps = paras(md); text = "\n\n".join(ps); W = len(re.findall(r"[A-Za-z']+", text))
    hits = {k: re.findall(r".{0,40}(?:" + v + r").{0,30}", text, flags=(re.I if k != "summary_opener" else 0) | re.M) for k, v in FAMILIES.items()}
    counts = {k: len(re.findall(v, text, flags=(re.I if k != "summary_opener" else 0) | re.M)) for k, v in FAMILIES.items()}
    closers = [sents(p)[-1] for p in ps if len(sents(p)) > 1 and CLOSER.search(sents(p)[-1])]
    counts["aphorism_close"] = len(closers)
    counts["bold_principle_lines"] = len(re.findall(r"^\*\*[^*\n]+:\*\*", md, flags=re.M))
    total = sum(v for k, v in counts.items() if k != "triad_list")
    return {"words": W, "counts": counts, "tells_per_1k_excl_triads": round(1000 * total / W, 1),
            "triads_per_1k": round(1000 * counts["triad_list"] / W, 1), "aphorism_closes": closers,
            "examples": {k: v[:6] for k, v in hits.items()}}

if __name__ == "__main__":
    full = "--examples" in sys.argv
    for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
        r = tells(open(p).read())
        if not full: r.pop("examples"); r.pop("aphorism_closes")
        print(p.split("/")[-1], json.dumps(r, indent=1))
