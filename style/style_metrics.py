"""Deterministic style metrics for a prose text file (markdown tolerated)."""
import re, sys, json, statistics as st
import spacy
nlp = spacy.load("en_core_web_sm")

def syl(w: str) -> int:
    """Heuristic syllable count: vowel groups, minus silent trailing e, minimum 1."""
    w = w.lower()
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1: n -= 1
    return max(1, n)
HEDGES = {"can","could","may","might","likely","perhaps","possibly","suggest","suggests","appear","appears","seem","seems","generally","usually","often","typically","somewhat","relatively"}
NOMS = re.compile(r"(tion|sion|ment|ness|ity|ance|ence|ization|isation)s?$")

def clean(md: str) -> list[str]:
    paras = []
    for block in re.split(r"\n\s*\n", md):
        b = block.strip()
        if not b or b.startswith("#") or b.startswith("[[") or b.startswith("!["): continue
        if re.fullmatch(r"\*\*Exhibit \d.*\*\*", b) or b.startswith("*Note:") or b.startswith("*This post"): continue
        if b.startswith("- ") or b.startswith("|"): continue
        b = re.sub(r"\*\*|\*|\[|\]\([^)]*\)", "", b)
        b = re.sub(r"<[^>]+>", "", b)
        paras.append(b)
    return paras

def metrics(path: str) -> dict:
    paras = clean(open(path).read())
    text = "\n\n".join(paras)
    doc = nlp(text)
    sents = [s for s in doc.sents if len([t for t in s if t.is_alpha]) > 2]
    lens = [len([t for t in s if not t.is_punct and not t.is_space]) for s in sents]
    words = [t for t in doc if t.is_alpha]
    W = len(words)
    verbs = sum(t.pos_ in ("VERB", "AUX") for t in doc)
    nouns = sum(t.pos_ in ("NOUN", "PROPN") for t in doc)
    noms = sum(t.pos_ == "NOUN" and len(t.text) > 6 and bool(NOMS.search(t.text.lower())) for t in doc)
    passive = sum(any(t.dep_ in ("nsubjpass", "auxpass") for t in s) for s in sents)
    subord = sum(sum(t.dep_ in ("mark", "advcl", "relcl", "acl") for t in s) for s in sents)
    compound = sum(any(t.dep_ == "conj" and t.pos_ in ("VERB", "AUX") and t.head.dep_ == "ROOT" and any(c.dep_ in ("nsubj", "nsubjpass") for c in t.children) for t in s) for s in sents)
    low = [t.lower_ for t in words]
    per_k = lambda n: round(1000 * n / W, 1)
    para_sents = []
    for p in paras:
        d = nlp(p); para_sents.append(len([s for s in d.sents if len([t for t in s if t.is_alpha]) > 2]))
    lens_sorted = sorted(lens)
    return {
        "words": W, "sentences": len(sents), "paragraphs": len(paras),
        "sent_median": st.median(lens), "sent_mean": round(st.mean(lens), 1),
        "sent_p90": lens_sorted[int(0.9 * (len(lens) - 1))],
        "share_over_30": round(100 * sum(l > 30 for l in lens) / len(lens)),
        "share_under_12": round(100 * sum(l < 12 for l in lens) / len(lens)),
        "para_sents_median": st.median(para_sents), "para_words_mean": round(W / len(paras)),
        "verb_noun_ratio": round(verbs / nouns, 2),
        "nominalizations_per_100w": round(100 * noms / W, 1),
        "passive_share": round(100 * passive / len(sents)),
        "subordinate_per_sent": round(subord / len(sents), 2),
        "compound_share": round(100 * compound / len(sents)),
        "hedges_per_1k": per_k(sum(w in HEDGES for w in low)),
        "first_person_per_1k": per_k(sum(w in ("we", "our", "us", "ours") for w in low)),
        "second_person_per_1k": per_k(sum(w in ("you", "your", "yours") for w in low)),
        "colons_semicolons_per_1k": per_k(text.count(":") + text.count(";")),
        "fk_grade": round(0.39 * W / len(sents) + 11.8 * sum(syl(w.text) for w in words) / W - 15.59, 1),
        "long_words_share": round(100 * sum(syl(w.text) >= 3 for w in words) / W),
    }

def with_tells(path: str) -> dict:
    m = metrics(path)
    try:
        sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
        from style_tells import tells
        m["machine_habits_per_1k"] = tells(open(path).read())["tells_per_1k_excl_triads"]
    except ImportError:
        pass
    return m

if __name__ == "__main__":
    out = {p.split("/")[-1]: with_tells(p) for p in sys.argv[1:]}
    print(json.dumps(out, indent=1))
