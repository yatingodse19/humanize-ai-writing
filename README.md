# humanize-ai-writing

A Claude skill that rewrites AI-sounding text so it reads like a person wrote it, without changing the facts.

It works from a catalog of 223 AI-writing patterns current to late 2026. The catalog draws on Wikipedia's *Signs of AI writing* guide, corpus studies in *PNAS*, *Science Advances* and ACL, Graphite's 2026 study of 100,000 articles from nine models, and reporting from the Reuters Institute, the Washington Post and the NYT Magazine. A bundled scanner counts the patterns before and after each rewrite, so you can check the result instead of taking it on trust.

## What it fixes

- Inflated significance ("stands as a testament to", "marking a pivotal moment", "shaped broader discussions about…")
- Contrast templates ("not just X, but Y", "it's not X, it's Y") and the form most common in 2026 output, "Y rather than X"
- Commentary tacked onto the end of a sentence (", highlighting the importance of…", ", ensuring that…")
- AI vocabulary, which shifts with each model generation: "delve", "tapestry" and "underscore" in 2023; "dependable", "steady" and "quietly" in 2026
- Newer habits such as "this distinction matters because", "without sacrificing", "The result? …" and corrective disclaimers
- Formatting: bold-label bullets, emoji bullets, Title Case Headings, hashtag walls and heavy em dashes, plus the opposite problem of text with no dashes, semicolons or parentheses at all
- Leftover chatbot text ("Certainly!", "I hope this helps", `[Your Name]`, `oaicite`, `utm_source=chatgpt.com`)
- Docs habits: answering objections nobody raised, rejecting options nobody would consider, and repeating a heading as the first sentence under it

## What it will not do

It will not invent details to make text sound human. If a draft says "experts argue" and names no one, the skill cuts the claim or flags it; it does not make up an expert. It does not add typos, slang or fake anecdotes, and it leaves quotations, code, data and link targets untouched. Every claim it removes is listed so you can put back anything you meant.

## Example

Before:

> Dr. Anika Rao is a Canadian marine biologist renowned for her pioneering research on kelp forest restoration. Her work stands as a testament to the enduring importance of coastal ecosystems, highlighting the intricate interplay between ocean temperature and biodiversity. [...] Her research has garnered independent coverage across national and regional media outlets, including the CBC and The Globe and Mail.

After:

> Dr. Anika Rao is a Canadian marine biologist who studies kelp forest restoration along the Pacific coast. Her research looks at how ocean temperature affects biodiversity in coastal ecosystems. [...] The CBC and The Globe and Mail have both reported on her work.

The scanner score dropped from 17.8 to 0 tells per 100 words, and every name, date and figure was kept.

## Install

### Claude Code (plugin)

```
/plugin marketplace add yatingodse19/humanize-ai-writing
/plugin install humanize-ai-writing@humanize-ai-writing
```

### Claude Code (manual)

```bash
git clone https://github.com/yatingodse19/humanize-ai-writing.git
cp -r humanize-ai-writing/skills/humanize-ai-writing ~/.claude/skills/
```

To keep it updated with `git pull`, symlink the folder instead of copying it:

```bash
ln -s "$(pwd)/humanize-ai-writing/skills/humanize-ai-writing" ~/.claude/skills/humanize-ai-writing
```

### Claude.ai or the Claude desktop app

Zip the `skills/humanize-ai-writing` folder and upload it in the app's Skills settings.

## Use

Ask in plain words. The skill triggers on requests such as:

- "This bio sounds like ChatGPT wrote it. Can you fix it?"
- "Make this LinkedIn post sound less cringe, same story."
- "Clean up README.md in place, it reads like AI."
- "Remove the AI tells from this blog draft before we publish."

You get the rewritten text, a short list of what changed with the before and after scores, and a "check these" list of removed claims and placeholders to fill in. Ask for "just the text" to skip the notes.

### The scanner on its own

The scanner needs only Python 3, with no extra packages:

```bash
python3 skills/humanize-ai-writing/scripts/scan_tells.py draft.md
python3 skills/humanize-ai-writing/scripts/scan_tells.py draft.md --json
cat draft.txt | python3 skills/humanize-ai-writing/scripts/scan_tells.py -
```

It reports each pattern by line with its catalog number, a weighted score per 100 words (under 1 is light, 1 to 3 noticeable, over 3 heavy), and whole-text flags such as uniform sentence length. A hit is a place to look, not proof that a machine wrote the text. People produce every one of these patterns too.

## What's inside

```
skills/humanize-ai-writing/
├── SKILL.md              workflow, ground rules, genre notes, output modes
├── references/
│   ├── catalog.md        all 223 patterns, vocabulary by era, research data, sources
│   └── fixes.md          before/after rewrites for each pattern family
└── scripts/
    └── scan_tells.py     the scanner
tests/
├── samples/              AI-style test texts (bio, LinkedIn post, blog, README)
└── test_scanner.py       checks the scanner still catches the core patterns
```

## How well it works

On three sample texts (a bio, a LinkedIn post and a product blog), rewrites made with the skill passed 28 of 28 checks, against 24 of 28 for the same model without it. Both versions brought the tell score close to zero, so the scores alone did not separate them. Without the skill, the model invented details ("I just kept applying", claims about hotel Wi-Fi) and kept some puffery; with it, every fact stayed and nothing was added. A fourth test rewrote a README in place and left its code block and numbers unchanged. These were single runs on a small set, so treat the numbers as a rough guide.

## Contributing

AI writing habits shift quickly (Graphite found that 55 to 72 percent of a model's tells are not shared with the previous version of the same model), so the catalog needs regular updates. Issues and pull requests are welcome, especially:

- new patterns, with a real example and a source
- false positives the scanner flags in human writing
- before/after examples for `fixes.md`

Run `python3 tests/test_scanner.py` before opening a pull request.

## Sources and credits

- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), by WikiProject AI Cleanup
- Reinhart et al., "Do LLMs write like humans?", *PNAS* 2025
- Kobak et al., "Delving into LLM-assisted writing in biomedical publications", *Science Advances* 2025
- Juzek and Ward, "Why Does ChatGPT 'Delve' So Much?", ACL Findings 2025
- [Graphite, "AI Tells"](https://graphite.io/research/ai-tells), 2026
- [Tropes: AI Writing Pattern Directory](https://tropes.fyi/directory) and [User:Guy Macon/AI Slop Detection](https://en.wikipedia.org/wiki/User:Guy_Macon/AI_Slop_Detection)
- [humanizer](https://github.com/blader/humanizer) by Siqi Chen (MIT), whose guardrails, output modes and docs patterns were adapted here

The full source list is at the end of `references/catalog.md`.

## License

MIT. See [LICENSE](LICENSE). Adapted material from other projects is listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The catalog summarizes and cites the sources above; quoted examples remain under their original licenses.
