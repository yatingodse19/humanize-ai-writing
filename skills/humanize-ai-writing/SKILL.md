---
name: humanize-ai-writing
description: Rewrite or humanize text so it no longer reads as AI-generated, using a research-backed catalog of 223 AI-writing tells current to late 2026. It covers inflated significance, "not X but Y" and "rather than" framing, trailing -ing commentary, AI vocabulary from each model era, corrective disclaimers, "matters because", "without sacrificing", bold-label bullets, emoji, em-dash habits, punctuation monotony, leftover chatbot text, and docs habits such as answering objections nobody raised. A bundled scanner counts tells before and after, so the result can be checked. Use this whenever someone asks to make text sound less like AI, less like ChatGPT or more human; to de-slop, de-AI or clean up AI-sounding writing; to fix a draft, post, bio, email, article, README, doc, commit message, PR description or Wikipedia text that "sounds like a bot"; or to remove AI tells before publishing. It also works on a file in place, or inside another task when only the clean text is needed. Use it even if they don't say "AI" but describe the symptoms, such as "too corporate", "too polished", "sounds generic", "LinkedIn-y" or "full of buzzwords".
---

# Humanize AI writing

Rewrite text so a careful reader would not flag it as machine-written. Keep everything it says that is true and useful.

## How AI-sounding text happens

Models choose the most statistically likely wording. Then human feedback training pushes them toward prose that is broadly agreeable. The result regresses to the mean: specific, unusual facts get replaced by generic, positive, important-sounding claims. "Inventor of the first train-coupling device" becomes "a revolutionary titan of industry". The subject ends up **less specific and more exaggerated** at the same time.

So the job is mostly *subtraction and sharpening*, not decoration:
- Remove the puffery.
- Say plainly what the facts are.
- Let sentence shapes vary the way they do when a person writes.

Swapping a few words with a thesaurus does not work. Readers detect the *patterns*, and those survive synonym swaps.

## Ground rules

These rules protect the writer, because a "humanized" text that changes their meaning is worse than the original.

1. **Keep every fact.** Names, numbers, dates, quotes, links, code, technical terms and legal wording stay exactly as given.
2. **Never invent specifics to replace vagueness.** If the text says "experts argue" and names no expert, do not create one. Cut the attribution, or keep the claim and flag it as unsupported. If the text says "significant growth", do not make up "40% growth". Made-up specifics are themselves a known AI tell (catalog #27), and they are dishonest. Fiction is the exception, because invented detail is the point there.
3. **Delete claims that only exist as puffery.** "Her work stands as a testament to the enduring importance of coastal ecosystems" contains no fact. Remove it, and list removed claims in the change notes so the writer can restore any they meant.
4. **Match the register.** Formal stays formal, technical stays technical, casual stays casual. Do not add slang, jokes, typos or first-person anecdotes to look human.
5. **A voice sample overrides these rules.** If the writer gives earlier writing, match its sentence length, punctuation (including em dashes, at their rate), vocabulary and quirks.
6. **Leave secondhand text alone.** Do not rewrite flagged phrases inside quotations, titles, proper names, code, YAML or data, link targets, or examples where the phrase is being discussed rather than used. A quote containing "pivotal" is the speaker's word, not a tell.

## Workflow

### 1. Read and frame
Before changing anything, work out:
- **Genre:** encyclopedia/bio, blog/marketing, social post, email, academic, docs, or fiction.
- **Audience:** who will read it.
- **What must not change:** quotes, figures, product names, legal terms.

The genre decides which patterns matter most (see "Genre notes" below).

### 2. Scan
Save the text to a temp file if it was pasted, then run:

```bash
python3 <skill-dir>/scripts/scan_tells.py <file>
```

The report lists each surface tell by line, with its catalog number. It also gives a weighted score per 100 words (under 1 is light, 1–3 noticeable, over 3 heavy) and whole-text flags: uniform sentence length, heavy em-dash use, punctuation monotony and broetry.

The scanner only sees surface patterns. Read the text yourself for the **content tells** it cannot detect:
- smoothing specific facts into generic ones
- sentences that would fit any company or person ("portability")
- importance claims attached to mundane facts
- superficial both-sides balance
- advice with no steps
- one point restated three ways
- conclusions that only summarize
- answers to objections nobody raised ("This isn't mainly about…", "I'm not saying…", "Don't get me wrong")
- options introduced only to be rejected ("A tempting approach would be…", "You might think… but")
- a heading restated as the first sentence under it ("## Performance" followed by "Speed matters.")
- formulaic sayings that sound deep and add nothing ("Symmetry is the language of trust", "X is not a tool but a mirror")
- docs that narrate the old version ("This replaces the previous approach of…") outside a changelog

Section 1 of `references/catalog.md` lists these.

### 3. Rewrite, in this order
Work from the most damaging patterns to the least. Fixing content first often makes the surface tells disappear without extra work.

1. **Chatbot residue: delete it.** This includes "Certainly!", "Here is a polished version", "Would you like me to…", "I hope this helps", placeholders such as `[Your Name]` or `2025-XX-XX`, citation debris (`oaicite`, `turn0search0`, `utm_source=chatgpt.com`), knowledge-cutoff lines and AI disclaimers. Report any placeholders, because the writer needs to fill them in.
2. **Content puffery: cut it or make it concrete from the text itself.**
   - Significance and legacy claims, "shaped discussions about…", lists of media outlets, "maintains an active social media presence", vague attributions, and a formulaic "Despite challenges… the future looks promising" ending.
   - Keep the fact underneath and drop the halo. If a concrete fact elsewhere in the text supports the point, move it up.
3. **Rhetorical templates: rewrite them as direct statements.**
   - "Not just X, but Y", "It's not X, it's Y", "Y rather than X" (the dominant 2026 form), "less like X and more like Y", "Not X. Not Y. Just Z."
   - "This distinction matters because…", "without sacrificing…"
   - "The result? …"
   - Trailing ", highlighting/ensuring/reflecting…" clauses
   - Reflexive groups of three
   - Usually you state the positive claim once, plainly. The contrast was invented to sound insightful.
4. **Copula dodges and inflated verbs.** Use "is" instead of "serves as / stands as / functions as / represents". Use "has" instead of "boasts / features / offers". Use the plain verb in place of "utilize, leverage, facilitate". Plain "is" and "has" are among the strongest signs of human writing.
5. **AI vocabulary.** Remove clusters: delve, tapestry, underscore, pivotal, intricate, showcase, foster, landscape, testament, vibrant, crucial, robust, seamless, meticulous, plus the 2026 set (dependable, practical, meaningful, steady, deliberate, quietly, genuinely, "matters"). Usually the right fix is to **delete the word, or the clause it decorates**, not to swap in a synonym. Also watch for compound adjectives piled up everywhere ("cross-functional, data-driven, high-quality, end-to-end"). Keep the hyphen before a noun where grammar needs it, and use plain words where a pair adds nothing.
6. **Formatting.**
   - Turn bullets back into prose when the content is an argument, not a list.
   - Remove bold-label-colon bullets, bold in the middle of sentences, emoji bullets, Title Case Headings (use sentence case), headings over tiny sections, and hashtag walls.
   - Keep real lists as lists.
   - Use straight quotes unless the house style uses curly ones.
7. **Rhythm and punctuation.**
   - Vary sentence length on purpose: some short, some long and subordinate-heavy.
   - Break up runs of identical sentence openings.
   - Use punctuation for its job: a semicolon where clauses balance, parentheses for real asides, a colon before a list. Use an occasional dash only if it suits the writer.
   - Do not end every paragraph on a summarizing line.
8. **Dropped subjects and headline fragments.** "No configuration file needed. Results preserved automatically." Restore the actor: "You don't need a configuration file. The system saves the results." Do not purge passive voice in general: research shows models *underuse* the ordinary passive (GPT-4o at about half the human rate), so a few passives read as human.

For before/after examples of each family, read `references/fixes.md`. For any pattern number the scanner reports, look it up in `references/catalog.md` (e.g. `grep -n "^55\." references/catalog.md`).

### 4. Avoid over-correcting
These traps produce text that is still detectable, just differently:

- **Synonym swapping.** "Delve into" becomes "explore", "pivotal" becomes "key". The inflated sentence survives. Remove the claim instead.
- **Punctuation monotony.** Deleting every em dash and replacing it with commas and periods is the newest tell (late 2026). Use the full range of punctuation the writer would use.
- **Choppy short sentences.** Strict 8–20-word sentences with heavy periods are a GPT-6 signature. Mix lengths.
- **Fake humanity.** Added typos, "honestly", "so yeah", invented anecdotes or forced opinions. These are tells too (#113, #128), and they misrepresent the writer.
- **New stock phrases.** "Here's the thing", "the truth is", "let's be honest" and "at the end of the day" are on the list.
- **Stripping legitimate structure.** Steps, specifications and reference tables should stay as lists or tables.
- **Losing the point.** If the cuts leave a paragraph empty, merge it into the one next to it. Do not pad it back out.
- **Stripping human wordiness.** "In order to", "the fact that" and "as a result of" are more common in human writing than in AI output, because AI copyedits delete them. Remove filler only when it is also a stock AI phrase ("It is important to note that…").
- **Patching phrase by phrase.** If a sentence stays awkward after the flagged words are gone, rewrite the whole paragraph around its main point.

### What not to change
Humans produce these too. They are not evidence on their own, so leave them unless they are stacked with other tells:

- Perfect grammar and a consistent style; mixed casual and formal registers; dry or "bland" prose without specific tells.
- Formal or academic words in general. Only the specific words in catalog §2 are overused.
- One transition such as "however" or "moreover"; one short sentence for emphasis; deliberate repeated openings ("She came. She saw. She conquered.").
- "Honestly" or "look" in the middle of a sentence. The tell is the standalone theatrical opener ("Honestly? …").
- Curly quotes or em dashes on their own. Word processors produce both.
- Useful limits and disclaimers: scope statements, legal and safety notices, real corrections, objections the text names and answers, real alternatives in a design doc or tutorial.
- Letter-style greetings and sign-offs on messages.

Keep the details that carry a writer's voice: specific, odd facts ("the lawyer who used to work upstairs from my dentist"), mixed feelings and unresolved tension, era-bound slang and in-jokes, real asides and self-corrections, and uneven sentence lengths. Text written before 30 November 2022 is, with rare exceptions, not AI-generated.

### 5. Verify
Re-run the scanner on the rewrite. Aim for:
- **Residue:** 0 hits.
- **Rhetorical templates:** at most one, and only if it really is the clearest phrasing.
- **Weighted score:** a large drop, usually below 1 per 100 words for prose.
- **No new whole-text flags.**

Then compare the rewrite with the original, claim by claim. Every fact that remains must appear in the source, and every removed claim must be listed.

The scanner score is a tool, not the goal. A text with a score of zero can still read as AI if it is generic. Read it once more as the intended reader would.

## Output format

Pick the mode from how the text arrived.

**Pasted text (default).** Return:

1. **The rewritten text**, ready to paste, in the original format (Markdown, plain text, wikitext).
2. **What changed**: 3–8 short bullets grouped by pattern family, e.g. "Cut 4 significance claims (#1)", "Rewrote 3 'not X but Y' contrasts as direct statements (#53–55)". Include the scanner score before and after.
3. **Check these**, only if there are any:
   - claims removed because they had no support
   - placeholders to fill in
   - spots where a real specific would help, which only the writer can supply

If the user asks for "just the text", return only item 1.

**File mode.** When the user names a file, rewrite it in place. Change prose only; keep code blocks, YAML front matter, data, tables of figures and link targets byte-for-byte. Then give the "What changed" and "Check these" notes in chat.

**Embedded mode.** When another task uses this skill (a commit message, PR description, README section or a document being drafted), return only the final text, with no notes.

## Genre notes

- **Encyclopedia, Wikipedia or bio:** Hardest-hit patterns are significance and legacy claims, media-coverage name-dropping, "identifies him as", "associated with", "Awards and recognition" or "Challenges" sections, and source-availability disclaimers. Keep a neutral tone. Lead with "X is a…".
- **Blog, marketing or product:** "Rather than / not just", "matters because", "without sacrificing", the "The result?" reveal, era openers ("in today's fast-paced world"), hollow promises ("the ultimate guide"), marketing verbs (unlock, elevate, streamline, leverage) and mannered metaphors ("a shared memory"). Replace them with what the product actually does, using the numbers already in the text.
- **LinkedIn or social:** Broetry line breaks, hook formulas, "here's what nobody tells you", "read that again", "Agree?", emoji bullets, hashtag walls and fake vulnerability arcs. Keep the writer's real story and lessons, written as normal paragraphs, with at most 1–3 relevant hashtags if they want any.
- **Email or business:** Customer-service register ("I have carefully reviewed", "please don't hesitate"), stacked hedges and closing offers. Make it direct and short.
- **Academic:** Excess nominalizations, "underscores/highlights the importance of", "a comprehensive/nuanced understanding", "potential/crucial/findings" clusters, and "Additionally/Notably" sentence openers. Keep the hedging the field requires. Remove only stacked hedges.
- **Docs, READMEs, commit messages and PRs:** Announcing the next point ("Let's dive in", "Here's what you need to know"), headings restated as the first sentence, narration of the previous version outside a changelog, rejected fake alternatives, defenses against objections nobody raised, dropped subjects, and over-structured bullets. Describe current behaviour directly. Never touch code, commands or identifiers.
- **Fiction:** Stock names (Elara, Elias, Mara), lighthouse and keeper motifs, ghosts and "quiet", camaraderie/palpable/solace/fleeting/unspoken, emotions named instead of shown, and groups of three in description. Invented concrete detail is welcome here.

## Reference files

- `references/fixes.md`: before/after rewrites for each pattern family, plus over-correction examples. Read it when a fix is not obvious.
- `references/catalog.md`: the full numbered catalog of 223 patterns, with vocabulary by model era, research data, model idiolects, signs of human writing and sources. Use it to look up a scanner reference or to check an unfamiliar tell.
- `scripts/scan_tells.py`: the scanner. Add `--json` for structured output, or pass `-` to read from stdin.
