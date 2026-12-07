#!/usr/bin/env python3
"""Scan prose for known AI-writing tells and report where they occur.

Usage:
    python3 scan_tells.py FILE            # human-readable report
    python3 scan_tells.py FILE --json     # machine-readable report
    cat text.txt | python3 scan_tells.py -

The scanner is deliberately literal: it finds surface patterns from
references/catalog.md (pattern numbers are shown in brackets). It cannot judge
meaning. Use it to find candidates before rewriting and to check the rewrite
afterwards. A hit is a place to look, not proof of AI authorship.
"""
import json
import re
import statistics
import sys

# ---------------------------------------------------------------------------
# Pattern tables: (id, catalog ref, weight, regex)
# weight: 3 = near-certain chatbot residue, 2 = strong tell, 1 = weak alone
# ---------------------------------------------------------------------------

RESIDUE = [
    ("assistant-opener", "#151", 3, r"^\s*(certainly|of course|absolutely|great question|sure thing)[!,.]"),
    ("here-is-a", "#151", 3, r"^\s*here(?:'s| is) (?:a|an|the|your) (?:revised|polished|rewritten|draft|version|summary|breakdown)"),
    ("closing-offer", "#152", 3, r"\b(would you like me to|let me know if you(?:'d| would) like|i hope this helps|is there anything else|feel free to reach out|happy to help further)\b"),
    ("placeholder-bracket", "#154", 3, r"\[(?:your|insert|add|company|entertainer'?s|founder|year|name|date|url|link)[^\]]{0,40}\]"),
    ("placeholder-date", "#155", 3, r"\b20\d\d-(?:xx|XX)-(?:xx|XX)\b"),
    ("placeholder-url", "#156", 3, r"(INSERT_[A-Z_]+|example\.com/(?:source|article|news)\d*)"),
    ("knowledge-cutoff", "#157", 3, r"\b(as of my last (?:knowledge|training) (?:update|cutoff)|up to my last training)\b"),
    ("ai-disclaimer", "#158", 3, r"\bas an ai(?: language model)?\b|\bas a large language model\b"),
    ("citation-artifact", "#161", 3, r"(contentReference\[|oaicite|oai_citation|turn\d+search\d+|\[cite: ?\d+\]|grok-card|【\d+†|\[web:\d+\]|attached_file:\d+|attributableIndex)"),
    ("utm-tag", "#162", 3, r"(utm_source=(?:chatgpt\.com|openai|copilot\.com)|referrer=grok\.com)"),
    ("source-hedge", "#15", 2, r"\b(specific details (?:are|remain) (?:limited|scarce)|not widely (?:documented|available|disclosed)|based on (?:the )?available information|in the provided sources|maintains a low profile|keeps (?:his|her|their) personal (?:life|details) private)\b"),
    ("corrective-disclaimer", "#16", 2, r"\b(should be (?:treated|read|understood|presented) as [^.]{1,60}? rather than|does not by itself establish|should not be confused with)\b"),
    ("important-to-note", "#17", 2, r"\b(it(?:'s| is) (?:important|worth|crucial) (?:to note|noting|to remember|mentioning)|it should be noted|bears mentioning)\b"),
]

# AI-associated vocabulary. Stems are matched at word start.
VOCAB = {
    2: [
        r"delv(?:e|es|ed|ing)", r"tapestr(?:y|ies)", r"underscor(?:e|es|ed|ing)", r"testament",
        r"intricac(?:y|ies)", r"intricate(?:ly)?", r"pivotal", r"showcas(?:e|es|ed|ing)", r"meticulous(?:ly)?",
        r"garner(?:s|ed|ing)?", r"bolster(?:s|ed|ing)?", r"interplay", r"realm", r"multifaceted",
        r"camaraderie", r"palpable", r"amidst", r"seamless(?:ly)?", r"groundbreaking", r"paramount",
        r"boasts?", r"vibrant", r"nestled", r"beacon", r"embark(?:s|ed|ing)?", r"unwavering",
        r"dependable", r"quietly",
    ],
    1: [
        r"crucial", r"foster(?:s|ed|ing)?", r"cultivat(?:e|es|ed|ing)", r"enhanc(?:e|es|ed|ing)",
        r"leverag(?:e|es|ed|ing)", r"utiliz(?:e|es|ed|ing)", r"harness(?:es|ed|ing)?", r"streamlin(?:e|es|ed|ing)",
        r"robust", r"landscape", r"ecosystem", r"elevat(?:e|es|ed|ing)", r"empower(?:s|ed|ing)?",
        r"unlock(?:s|ed|ing)?", r"navigat(?:e|es|ed|ing)", r"resonat(?:e|es|ed|ing)", r"align(?:s|ed)? with",
        r"enduring", r"profound(?:ly)?", r"transformative", r"comprehensive", r"nuanced", r"invaluable",
        r"additionally", r"furthermore", r"moreover", r"notably", r"ultimately", r"deeply", r"truly",
        r"incredibly", r"remarkabl(?:e|y)", r"fundamentally", r"genuinely", r"deliberate(?:ly)?",
        r"steady", r"meaningful", r"practical", r"seamless", r"game[- ]changer", r"cutting[- ]edge",
        r"journey", r"insights?", r"key (?:role|factor|takeaway|insight|aspect)", r"valuable",
        r"highlight(?:s|ed|ing)?", r"emphasiz(?:e|es|ed|ing)", r"solace", r"fleeting", r"unspoken",
    ],
}

PHRASES = [
    ("significance-puffery", "#1", 2, r"\b(stands as|serves as a (?:testament|reminder)|a testament to|plays? a (?:crucial|pivotal|vital|key|significant) role|marking a (?:pivotal|significant|key) (?:moment|shift)|setting the stage for|indelible mark|evolving landscape|deeply rooted|focal point|reflects? (?:a )?broader|enduring legacy)\b"),
    ("shaped-discussions", "#5", 2, r"\b(?:shaped|sparked|prompted|fueled|generated) (?:broader |ongoing |public )?(?:discussions?|debates?|conversations?|reflection) (?:about|on|around)\b"),
    ("media-coverage", "#6", 2, r"\b(independent coverage|(?:(?:national|regional|local|major|international)(?: and (?:national|regional|local|international))? (?:media(?: outlets)?|outlets|press))|trade publications|(?:featured|profiled|covered) (?:in|by) (?:major|leading|several|various))\b"),
    ("source-identifies", "#7", 2, r"\b(?:website|profile|biography|record|database|listing|cv|curriculum vitae) (?:identifies|lists|records|describes) (?:him|her|them|it)\b"),
    ("online-presence", "#8", 2, r"\bmaintains? (?:an? )?(?:active|strong|robust)? ?(?:digital|social media|online) presence\b"),
    ("vague-connection", "#10", 1, r"\b(?:was|is|became|remains) (?:closely |widely |particularly )?(?:associated|connected) with\b"),
    ("weasel-attribution", "#11", 2, r"\b(experts (?:argue|say|agree|believe|note)|observers (?:have )?(?:noted|cited|argue)|industry reports|some critics (?:argue|say)|studies show|many believe|it is widely (?:believed|recognized|regarded))\b"),
    ("challenges-formula", "#13", 2, r"\b(despite (?:its|these|this|their) [^.]{0,50}?(?:faces?|challenges)|despite these challenges|future (?:outlook|prospects))\b"),
    ("copula-dodge", "#36", 1, r"\b(serves as|stands as|functions as|operates as|acts as)\b"),
    ("era-opener", "#85", 2, r"\b(in today's (?:fast-paced|digital|ever-changing|modern) (?:world|age|landscape)|in the digital age|now more than ever|ever-evolving)\b"),
    ("at-its-core", "#65", 1, r"\b(at its core|at the end of the day|when it comes to)\b"),
    ("whether-youre", "#68", 2, r"\bwhether you(?:'re| are) an? [^,.]{1,40} or\b"),
    ("signpost", "#127", 2, r"\b(let's (?:dive in|dive into|break (?:this|it) down|unpack|explore)|buckle up|without further ado|in this (?:article|post|guide),? (?:we|i)(?:'ll| will)|here's what you need to know|now let's (?:look at|turn to))\b"),
    ("faux-insight", "#73", 2, r"\b(here's the (?:thing|kicker|catch)|the truth is|what nobody tells you|the part most people miss|this is where it gets interesting|the best part\?)\b"),
    ("conclusion-signpost", "#99", 2, r"(?:^|\.\s+)(in conclusion|in summary|to sum up|all in all|overall),"),
    ("vague-future", "#84", 2, r"\b(the future (?:looks|is) (?:bright|promising)|only time will tell|the sky's the limit|poised to (?:redefine|transform|reshape))\b"),
    ("hollow-promise", "#26", 2, r"\b(everything you need to know|the ultimate guide|this comprehensive guide|look no further|take (?:it|your \w+) to the next level|unlock the (?:power|potential|full potential) of)\b"),
    ("importance-flag", "#64", 2, r"\b(matters because|(?:this|the) distinction matters|matters more than|absolutely essential)\b"),
    ("tradeoff-free", "#63", 2, r"\bwithout (?:sacrificing|compromising|losing|requiring)\b"),
    ("hedge-stack", "#51", 1, r"\b(may potentially|could potentially|could possibly|might possibly|can sometimes)\b"),
    ("imagine", "#77", 2, r"\b(imagine a world where|picture this|what if i told you|think of it as)\b"),
    ("linkedin", "#196-210", 2, r"\b(thrilled to announce|excited to announce|humbled to|read that again|let that sink in|unpopular opinion|that's it\. that's the post|no fluff|best thing that ever happened)\b|(?:^|\s)(?:agree|thoughts)\?"),
    ("objection-preempt", "#217", 2, r"\b(this (?:isn't|is not) (?:mainly |really |just |only )?about|i'm not (?:saying|arguing|suggesting)|i am not (?:saying|arguing)|don't get me wrong|this is not to say|some might (?:say|argue))\b"),
    ("fake-alternative", "#218", 2, r"\b(a tempting (?:approach|option|solution|fix) (?:would be|is)|one might be tempted to|an obvious approach would be|it would be easy to just|some would suggest)\b"),
    ("formulaic-saying", "#220", 2, r"\b(?:is|are) the (?:language|currency|architecture|grammar|dna|lifeblood) of\b|\bbecomes? a trap\b|\bnot a tool,? but a mirror\b"),
    ("previous-version", "#221", 1, r"\b(?:was added to replace|replaces? the (?:previous|old|legacy|former) (?:approach|implementation|method|version|system))\b"),
    ("headline-fragment", "#223", 1, r"(?:^|(?<=[.!?])\s+)No [a-z]+(?: [a-z]+)? (?:needed|required)\."),
    ("customer-service", "#124", 2, r"\b(i have carefully reviewed|apologi[sz]e for any inconvenience|please (?:do not hesitate|don't hesitate) to)\b"),
]

CONSTRUCTIONS = [
    ("not-just-but", "#53", 2, r"\bnot (?:just|only|merely|simply)\b[^.;:!?]{1,80}?\b(?:but|it(?:'s| is)|they(?:'re| are))\b"),
    ("isnt-its", "#54", 2, r"\b(?:isn't|wasn't|aren't|weren't|is not|was not|are not|were not|it's not|that's not) (?:about |a |an |the )?[^.;!?]{1,50}?[.;,—–-]\s*(?:it|this|they)(?:'s| is| are|'re| was) \b"),
    ("rather-than", "#55", 1, r"\brather than (?:merely|simply|just|relying|focusing|being)?\b"),
    ("less-like-more-like", "#56", 2, r"\bless (?:like|about) [^.]{1,40}? (?:and|but) more (?:like|about)\b"),
    ("not-x-not-y", "#58", 2, r"\bNot [^.]{1,30}\.\s+Not [^.]{1,30}\.\s"),
    ("question-isnt", "#59", 2, r"\bthe (?:question|point|issue|goal) (?:isn't|is not) [^.]{1,40}?(?:it's|it is)\b"),
    ("trailing-ing", "#9/#39", 2, r",\s+(?:highlighting|underscoring|emphasizing|emphasising|reflecting|symbolizing|symbolising|showcasing|ensuring|contributing to|fostering|cultivating|marking|signaling|signalling|demonstrating|illustrating|solidifying|cementing|reinforcing|paving the way|setting the stage|creating a|making it a)\b"),
    ("from-x-to-y", "#69", 1, r"\bfrom [a-z]+(?: [a-z]+)? to [a-z]+(?: [a-z]+)?(?:,| and| —)"),
    ("triad", "#62", 1, r"\b\w+(?: \w+)?, \w+(?: \w+)?,? and \w+(?: \w+)?\b"),
    ("fake-candid", "#73/#113", 2, r"(?:^|(?<=[.!?])\s+)(?:Honestly\?|Look,|Real talk[:,]|Let's be honest[,:])"),
    ("rhetorical-qa", "#70", 1, r"\b(?:The (?:result|answer|catch|reason|problem|kicker)|Why)\?\s+[A-Z]"),
    ("fake-strong-verb", "#37", 1, r"\b(?:it|the \w+) (?:boasts|features|offers) (?:a|an)\b"),
]

FORMATTING = [
    ("em-dash", "#139", 1, r"—|(?<=\w) -- (?=\w)"),
    ("bold-label-colon", "#143", 2, r"^\s*(?:[-*•]|\d+\.|[\U0001F300-\U0001FAFF\u2600-\u27BF\u2705\u2728])\s*\*\*[^*\n]{1,60}(?:\*\*\s*:|:\*\*)|^\s*\*\*[^*\n]{1,60}:\*\*"),
    ("inline-bold", "#142", 1, r"(?<!^)\*\*[^*\n]{1,60}\*\*"),
    ("emoji-bullet", "#145", 2, r"^\s*(?:[-*•]\s*)?[\U0001F300-\U0001FAFF☀-➿✅✨]"),
    ("emoji-any", "#145", 1, r"[\U0001F300-\U0001FAFF✅✨❤]"),
    ("curly-quote", "#141", 1, r"[“”‘’]"),
    ("unicode-arrow", "#146", 1, r"[→⇒➜➡]"),
    ("hashtag-wall", "#204", 2, r"(?:#\w+\s*){4,}"),
    ("markdown-hr", "#149", 1, r"^\s*-{3,}\s*$"),
]

FLAGS = re.IGNORECASE | re.MULTILINE


def word_count(text):
    return len(re.findall(r"\b[\w'’-]+\b", text))


def sentences(text):
    body = re.sub(r"^\s*(?:#+|[-*•]|\d+\.)\s.*$", "", text, flags=re.MULTILINE)  # drop headings/bullets
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"“(])", body)
    return [p.strip() for p in parts if len(p.split()) >= 3]


def line_col(text, idx):
    line = text.count("\n", 0, idx) + 1
    return line


def snippet(text, start, end, pad=30):
    a = max(0, start - pad)
    b = min(len(text), end + pad)
    return ("…" if a else "") + text[a:b].replace("\n", " ") + ("…" if b < len(text) else "")


def scan_table(text, table, category, flags=FLAGS):
    hits = []
    for pid, ref, weight, rx in table:
        f = flags
        if pid in ("not-x-not-y", "rhetorical-qa", "fake-candid", "headline-fragment"):
            f = re.MULTILINE  # case-sensitive capitals matter
        for m in re.finditer(rx, text, f):
            hits.append({
                "category": category, "id": pid, "ref": ref, "weight": weight,
                "match": m.group(0).strip(), "line": line_col(text, m.start()),
                "context": snippet(text, m.start(), m.end()),
            })
    return hits


def scan_vocab(text):
    hits = []
    for weight, stems in VOCAB.items():
        for stem in stems:
            for m in re.finditer(r"\b" + stem + r"\b", text, FLAGS):
                hits.append({
                    "category": "vocabulary", "id": "ai-word", "ref": "§2", "weight": weight,
                    "match": m.group(0), "line": line_col(text, m.start()),
                    "context": snippet(text, m.start(), m.end(), 20),
                })
    return hits


def title_case_headings(text):
    hits = []
    small = {"a", "an", "the", "and", "or", "of", "in", "on", "for", "to", "with", "at", "by", "vs"}
    for m in re.finditer(r"^\s*#{1,6}\s+(.+)$", text, re.MULTILINE):
        words = re.findall(r"[A-Za-z][\w'-]*", m.group(1))
        big = [w for w in words if w.lower() not in small]
        if len(big) >= 3 and all(w[0].isupper() for w in big):
            hits.append({"category": "formatting", "id": "title-case-heading", "ref": "#144", "weight": 1,
                         "match": m.group(1).strip(), "line": line_col(text, m.start()),
                         "context": m.group(0).strip()})
    return hits


def heading_echoes(text):
    """Heading followed by a very short paragraph that only restates it (#219)."""
    hits = []
    for m in re.finditer(r"^\s*#{1,6}\s+(.+)\n\s*\n([^\n#][^\n]*)\n\s*\n", text, re.MULTILINE):
        para = m.group(2).strip()
        if 1 <= len(para.split()) <= 5 and para.endswith((".", "!")):
            hits.append({"category": "construction", "id": "heading-echo", "ref": "#219", "weight": 1,
                         "match": para, "line": line_col(text, m.start(2)),
                         "context": m.group(1).strip() + " / " + para})
    return hits


HYPHEN_PAIRS = r"\b(?:cross-functional|data-driven|high-quality|real-time|long-term|end-to-end|client-facing|decision-making|well-known|best-in-class|world-class|state-of-the-art|mission-critical|forward-thinking|results-driven|user-centric|future-proof)\b"


def rhythm(text):
    sents = sentences(text)
    lens = [len(s.split()) for s in sents]
    out = {"sentences": len(lens)}
    if len(lens) >= 4:
        out["mean_len"] = round(statistics.mean(lens), 1)
        out["stdev_len"] = round(statistics.pstdev(lens), 1)
        out["cv"] = round(out["stdev_len"] / out["mean_len"], 2) if out["mean_len"] else 0
        starters = [s.split()[0].lower().strip("\"“(") for s in sents]
        rep = {}
        for a, b in zip(starters, starters[1:]):
            if a == b and a not in ("the", "a", "i"):
                rep[a] = rep.get(a, 0) + 1
        out["repeated_starters"] = rep
    paras = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    one_line = [p for p in paras if len(p.split()) <= 12 and "\n" not in p.strip()]
    out["paragraphs"] = len(paras)
    out["short_paragraphs"] = len(one_line)
    return out


def scan(text):
    hits = []
    hits += scan_table(text, RESIDUE, "residue")
    hits += scan_vocab(text)
    hits += scan_table(text, PHRASES, "phrase")
    hits += scan_table(text, CONSTRUCTIONS, "construction")
    hits += scan_table(text, FORMATTING, "formatting")
    hits += title_case_headings(text)
    hits += heading_echoes(text)
    words = word_count(text)
    score = sum(h["weight"] for h in hits if h["id"] not in ("triad", "emoji-any"))
    per100 = round(100 * score / words, 2) if words else 0
    by_cat = {}
    for h in hits:
        by_cat[h["category"]] = by_cat.get(h["category"], 0) + 1
    flags = []
    r = rhythm(text)
    if r.get("cv") is not None and r["cv"] < 0.35 and r["sentences"] >= 6:
        flags.append(f"uniform sentence length (cv={r['cv']}; human prose is usually above ~0.45) [#46/#110]")
    if r["paragraphs"] >= 5 and r["short_paragraphs"] / r["paragraphs"] > 0.6:
        flags.append("most paragraphs are one short line (broetry / fragment drumbeat) [#108/#196]")
    for w, n in r.get("repeated_starters", {}).items():
        if n >= 2:
            flags.append(f"consecutive sentences repeatedly start with '{w}' [#109]")
    pairs = re.findall(HYPHEN_PAIRS, text, re.IGNORECASE)
    if len(pairs) >= 4:
        flags.append(f"{len(pairs)} stock hyphenated compounds ({', '.join(sorted(set(p.lower() for p in pairs))[:6])}) [#222]")
    dashes = sum(1 for h in hits if h["id"] == "em-dash")
    if words and dashes * 1000 / words > 6:
        flags.append(f"em-dash density {round(dashes*1000/words,1)} per 1,000 words (heavy) [#139]")
    if words >= 150 and dashes == 0 and not re.search(r"[;()]", text):
        flags.append("no dashes, semicolons or parentheses at all: possible punctuation monotony [#140]")
    return {"words": words, "weighted_score": score, "score_per_100_words": per100,
            "counts_by_category": by_cat, "rhythm": r, "flags": flags, "hits": hits}


def report(res):
    out = []
    out.append(f"Words: {res['words']}   Weighted tell score: {res['weighted_score']}   "
               f"({res['score_per_100_words']} per 100 words)")
    out.append("Rough reading: <1 light, 1–3 noticeable, >3 heavy (surface patterns only).")
    out.append("Counts: " + ", ".join(f"{k}={v}" for k, v in sorted(res["counts_by_category"].items())))
    if res["flags"]:
        out.append("\nWhole-text flags:")
        out += [f"  - {f}" for f in res["flags"]]
    order = ["residue", "construction", "phrase", "vocabulary", "formatting"]
    for cat in order:
        hs = [h for h in res["hits"] if h["category"] == cat and h["id"] not in ("triad", "emoji-any")]
        if not hs:
            continue
        out.append(f"\n[{cat.upper()}]")
        for h in sorted(hs, key=lambda h: (h["line"], h["id"])):
            out.append(f"  L{h['line']:<4} {h['id']:<22} {h['ref']:<8} \"{h['match'][:60]}\"")
            if cat != "vocabulary":
                out.append(f"         {h['context'][:120]}")
    triads = [h for h in res["hits"] if h["id"] == "triad"]
    if triads:
        out.append(f"\n[weak] {len(triads)} 'A, B and C' lists (check for reflexive rule-of-three) [#62]")
    return "\n".join(out)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    src = sys.argv[1]
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    res = scan(text)
    if "--json" in sys.argv:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(report(res))


if __name__ == "__main__":
    main()
