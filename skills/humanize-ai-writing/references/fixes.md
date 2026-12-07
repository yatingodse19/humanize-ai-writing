# Fix recipes: before/after by pattern family

Each example shows the tell, a rewrite, and why the rewrite works. The rewrites never add facts that are not in the original. Pattern numbers refer to `catalog.md`.

## Contents
1. Chatbot residue
2. Significance and legacy puffery
3. Notability, media coverage and sources
4. Vague attribution and connection
5. Trailing -ing commentary
6. Negative parallelism and corrective framing
7. Importance flags and trade-off-free promises
8. Copula dodges and inflated verbs
9. Vocabulary clusters
10. Challenges / future-outlook endings and summaries
11. Formatting: bullets, bold, emoji, headings
12. Social-post structure
13. Rhythm and punctuation
14. Mannered metaphor
15. Docs habits: objections, fake alternatives, heading echoes, old versions
16. Sayings, fake-candid openers, hyphen pile-ups, dropped subjects
17. Over-correction: what not to do

---

## 1. Chatbot residue (#151–162)

**Before:** "Certainly! Here's a polished version of your bio: … Let me know if you'd like a shorter version!"
**After:** *(only the bio itself)*
**Why:** Text addressed to the chat user should never appear in the final piece. Delete it entirely. If there are placeholders (`[Company Name]`, `2025-XX-XX`), keep them visible and list them under "Check these". Never guess a value for them.

## 2. Significance and legacy puffery (#1–5, #19, #28)

**Before:** "The library was founded in 1902, marking a pivotal moment in the town's cultural evolution and setting the stage for decades of civic engagement."
**After:** "The library was founded in 1902."
**Why:** The added clause states no fact. If the source has a real consequence (for example, "it was the county's first free library"), state that consequence instead.

**Before:** "Her work has shaped broader discussions about climate adaptation, community stewardship, and the future of marine conservation."
**After:** *(delete, unless the text names a specific discussion. Then:)* "Her 2019 paper is cited in British Columbia's coastal adaptation plan."
**Why:** "Shaped discussions about X, Y and Z" pairs a group of three with a vague impact claim. Only a named, checkable effect is worth keeping.

## 3. Notability, media coverage and sources (#6–8)

**Before:** "Her research has garnered independent coverage across national and regional media outlets, including the CBC and The Globe and Mail."
**After:** "The CBC and The Globe and Mail have reported on her research."
**Why:** Labelling outlets by type ("independent", "regional", "trade") echoes notability guidelines, not how people write. Name the outlets. If the text says what they reported, say that.

**Before:** "His official website identifies him as a retired civil servant."
**After:** "He is a retired civil servant." *(The citation stays in the reference, not in the prose.)*

**Before:** "The café maintains an active social media presence."
**After:** *(delete)*

## 4. Vague attribution and connection (#10–12)

**Before:** "Experts argue that her approach represents a significant shift in how restoration is conducted."
**After, if no expert is named:** delete it, or flag it: "[unsupported: who says this?]"
**After, if the text names a source elsewhere:** "Marine ecologist J. Park called the approach 'a model for community-led work' (2021)."
**Why:** Never create the expert yourself.

**Before:** "In 2017 he became associated with the leadership of ExampleCorp."
**After:** "In 2017 he became CEO of ExampleCorp." *(Use this only if the text says CEO. Otherwise keep the vagueness, or ask.)*

## 5. Trailing -ing commentary (#9, #39)

**Before:** "The project replanted 40 hectares of kelp, fostering renewed habitat for rockfish, sea urchins, and otters."
**After:** "The project has replanted 40 hectares of bull kelp, which rockfish, sea urchins and otters use as habitat."
**Why:** The ", fostering…" tail grafts significance onto a fact. Either turn it into a real clause carrying a fact, as here, or cut it. GPT-4o uses this construction at 5× the human rate.

**Before:** "Conflicts are resolved automatically, ensuring that no edit is ever lost."
**After:** "Conflicts are resolved automatically, and no edit is lost."

## 6. Negative parallelism and corrective framing (#53–61)

**Before:** "Offline mode is not simply a feature, but a philosophy."
**After:** *(delete; it carries no information)*, or, if the following sentences explain it: "Ledger is built offline-first."

**Before:** "Rather than relying on a constant connection, Ledger stores every note locally first."
**After:** "Ledger stores every note on your device first and syncs in the background."
**Why:** "Rather than X" sets up a contrast nobody claimed. In 2026 this is the most common form of the tell (Opus 5 uses "rather than merely" at 160× the human rate). State the positive claim.

**Before:** "It's not a verdict. It's data."
**After:** "Each rejection told me something about how I came across."
**Why:** Turn the slogan into the concrete point it stood for. Use only content the writer gave.

**Before:** "The figure should be treated as symbolic rather than as an exact census."
**After:** "The chronicle gives 100,000 troops; historians consider the number exaggerated." *(Only if the text supports this. Otherwise keep a short, plain caveat: "The figure is probably exaggerated.")*

## 7. Importance flags and trade-off-free promises (#63–64)

**Before:** "This distinction matters because the moments you most need your notes are exactly the moments your connection fails."
**After:** "You usually need your notes most when the connection is worst: on a plane, in a basement meeting room, on a train."
**Why:** "X matters because" announces importance instead of showing it. Make the reason the sentence.

**Before:** "Notes open instantly, without sacrificing the convenience of cloud backup."
**After:** "Notes open instantly and are still backed up to the cloud."

## 8. Copula dodges and inflated verbs (#36–38)

| Before | After |
|---|---|
| serves as a hub for | is a hub for |
| stands as the oldest | is the oldest |
| boasts three pools | has three pools |
| features four galleries | has four galleries |
| ventured into politics as a candidate | ran for office |
| utilizes / leverages | uses |
| facilitates | helps / lets |

## 9. Vocabulary clusters (§2)

**Before:** "Somali cuisine is an intricate tapestry of vibrant flavors, showcasing the enduring interplay of Arab, Indian and Italian influences."
**After:** "Somali cuisine combines Arab, Indian and Italian influences."
**Why:** Five AI words decorated one fact. Removing them reveals a short sentence, and the next sentence can add a real detail from the source, such as pasta in the south or camel milk.

Rule of thumb: when an AI word appears, first try deleting the clause it belongs to. If the clause carries a fact, replace the word with the plainest word that keeps the fact.

## 10. Challenges / future-outlook endings and summaries (#13, #84, #99–104)

**Before:** "Despite her many achievements, Rao faces several challenges, including limited funding and rising ocean temperatures. Nevertheless, the future of her work looks promising as new initiatives continue to emerge."
**After:** "Funding remains limited, and warming water continues to kill kelp beds faster than they can be replanted." *(Keep only the concrete challenges the text named, and drop the optimistic close. Write "faster than they can be replanted" only if the source supports it. Otherwise write: "Funding is limited, and rising ocean temperatures threaten the beds.")*

**Before:** "In conclusion, offline-first design is not just a technical choice; it is a commitment to the people who use the product."
**After:** End on the last concrete point, or one sentence of real implication from the text.

## 11. Formatting: bullets, bold, emoji, headings (#94–97, #142–150)

**Before:**
```
🚀 **Lesson 1:** Every "no" sharpens your story.
💡 **Lesson 2:** Your network matters more than your resume.
```
**After:** "Every rejection made my pitch a little tighter, and I learned that the people I knew counted for more than my CV."
**Why:** Emoji and bold-label bullets present an argument as a slide. Prose keeps the reasoning connected. Keep lists for content that really is a list: steps, specifications, items to compare.

**Headings:** "## Why Offline Sync Matters More Than Ever" becomes "## Why offline sync". Use sentence case, and drop the era cliché. Remove headings over sections of one or two sentences.

## 12. Social-post structure (#196–210)

**Before (broetry):**
```
I got rejected from 12 jobs last year.

Best thing that ever happened to me.

Read that again.

Agree? 👇
#Career #Growth #Leadership #Mindset #Hiring #JobSearch
```
**After:**
```
I was rejected from 12 jobs last year, and looking back it was the best thing that could have happened. Each "no" pushed me to tighten how I told my story, and I learned that my network counted for more than my resume. I now lead a team of eight at a fintech startup in Toronto.

#JobSearch
```
**Why:** Normal paragraphs. No hook formula, no "read that again", no engagement bait, one relevant hashtag. Every fact is kept (12 rejections, "best thing", the network lesson, team of 8, fintech, Toronto), and nothing is added: the source never says how the job was found, so the rewrite doesn't either. Adding a warm closing line or a backstory detail the writer didn't give is the most common failure on social posts.

## 13. Rhythm and punctuation (#46, #110, #139–140)

- **Uniform sentences** (all about 20 words, subject first): join two short related sentences with a semicolon or "and", and split one long sentence. Open some sentences with a subordinate clause or a prepositional phrase.
- **Em dashes:** keep the writer's rate if they use them. In AI-heavy text, replace most with what the sentence needs: a colon before a list, parentheses for an aside, commas for a light pause, or a full stop.
- **Do not remove all dashes and semicolons** and leave only commas and periods. That monotony is now a tell of its own.
- **Repeated sentence openings** ("She… She… She…", "This… This…"): restructure them.

## 14. Mannered metaphor (#130–138)

**Before:** "It is less like a database and more like a shared memory: dependable, steady, and quietly reliable."
**After:** "Everyone sees the same notes, even after editing offline."
**Why:** The metaphor and the three 2026 adjectives replace a concrete claim. Write the claim.

**Before:** "The data lives in the dashboard, where the numbers finally get honest."
**After:** "The dashboard shows the figures."

## 15. Docs habits (#217–219, #221)

**Objection nobody raised.**
**Before:** "This isn't mainly about prompt length, and I'm not arguing that documentation doesn't matter. The issue is whether the agent can use the instruction when it acts."
**After:** "The issue is whether the agent can use the instruction when it acts."
**Why:** Remove only the unsupported defense. Keep an objection when the text names its source or answers it in full.

**Fake alternative.**
**Before:** "Session tokens are rotated every 24 hours. A tempting approach would be to rotate them by restarting the auth service on a cron job, but that would drop every active session. Rotation happens in place, and clients refresh transparently."
**After:** "Session tokens are rotated every 24 hours, in place, and clients refresh transparently."
**Why:** Ask what each sentence adds. If it only records a rejected draft idea, cut it. Keep real alternatives a reader might weigh in a design doc.

**Heading echo.**
**Before:** "## Performance / Speed matters. / When users hit a slow page, they leave."
**After:** "## Performance / When users hit a slow page, they leave."

**Old-version narration.**
**Before:** "This function was added to replace the previous approach of iterating through all items, which caused O(n²) performance."
**After:** "This function uses a hash map for O(1) lookups, avoiding the O(n²) cost of scanning every item."

## 16. Sayings, fake-candid openers, hyphen pile-ups, dropped subjects (#73, #113, #220, #222, #223)

**Formulaic saying.**
**Before:** "Symmetry is the language of trust. Efficiency becomes a trap when teams forget the human layer."
**After:** "Symmetric layouts often feel more predictable to users. Teams can over-optimize workflows and miss how people actually use them."
**Why:** Replace the aphorism with the specific claim behind it, as long as the text supports that claim. If it supports nothing, cut the line.

**Fake-candid opener.**
**Before:** "Is it worth the price? Honestly? It depends on how often you'll use it."
**After:** "Whether it's worth the price depends on how often you'll use it."
**Why:** The staged pause ("Honestly?", "Look,", "Real talk:", "Let's be honest") is the tell. "Honestly" in the middle of a casual sentence is fine.

**Hyphen pile-up.**
**Before:** "The cross-functional team delivered a high-quality, data-driven report. The team is cross-functional, the report is high-quality, and the method is data-driven."
**After:** "The cross-functional team delivered a data-driven report."
**Why:** The second sentence only repeated the first. Keep a hyphen before a noun where grammar needs it, and drop it after the noun ("the report is high quality").

**Dropped subject.**
**Before:** "No configuration file needed. Results preserved automatically."
**After:** "You don't need a configuration file. The system saves the results automatically."

## 17. Over-correction: what not to do

| Tempting fix | Why it fails | Better |
|---|---|---|
| "delve into" → "explore" | Same inflated sentence with a different word | "This section covers…" or cut |
| Remove every em dash and use only commas | Punctuation monotony is a 2026 tell | Use colons, parentheses, semicolons as needed |
| Make every sentence short | GPT-6's 8–20-word sentence signature | Mix lengths, including some long ones |
| Add "honestly," "so yeah," a typo | Fake-casual scaffolding (#113); misrepresents the writer | Plain, direct sentences |
| Invent a statistic to replace "significant growth" | Made-up specifics (#27); dishonest | Keep "grew", or ask for the figure |
| Replace "experts argue" with a named expert you made up | Fabrication | Cut, or flag as unsupported |
| Turn every list into prose | Steps and specifications should be lists | Keep real lists; remove decorative bold and emoji |
| Add "Here's the thing:" to sound conversational | Stock phrase on the list (#73) | Just say the thing |
| Cut every "in order to" and "the fact that" | Humans use these more than AI; AI copyedits delete them | Cut only stock AI filler ("It is important to note that") |
| Turn every passive into active voice | Models underuse the passive (#44), so some passives read as human | Restore dropped subjects; leave ordinary passives |
| Rewrite a quoted phrase because it contains "pivotal" | It is the speaker's word | Leave quotations, titles and code untouched |
