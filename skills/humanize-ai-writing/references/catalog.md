# The Science of AI Writing: A Catalog of Patterns

Compiled 7 December 2026. Sources:
- Wikipedia's *Signs of AI writing* field guide and its Style, Markup and Comments subpages
- Peer-reviewed corpus studies in PNAS, Science Advances and ACL
- Graphite's *AI Tells* study (100,000 articles from nine models)
- The Tropes.fyi pattern directory
- The *AI Slop Detection* checklist on Wikipedia (120 tells)
- Journalism from Reuters Institute, The Washington Post, The NYT Magazine, Cornell and others

Duplicates across sources are merged into one entry each. Sources are listed at the end.

## Contents
- 0. Read this first: how much these signs prove
- 1. Content and meaning patterns (#1–35)
- 2. Vocabulary: AI-associated words (2a–2g, by era and by study)
- 3. Grammar and syntax (#36–52)
- 4. Rhetorical templates and sentence constructions (#53–93)
- 5. Structure and rhythm (#94–116)
- 6. Tone, voice and register (#117–130)
- 7. Imagery and metaphor (#131–138)
- 8. Formatting and punctuation (#139–150)
- 9. Chatbot residue (#151–160)
- 10. Citation and technical artifacts (#161–175)
- 11. Edit summaries and comments (#176–195)
- 12. Social media and LinkedIn tells (#196–210)
- 13. Fiction and creative-writing tells (#211–216)
- 14. Model idiolects
- 15. Signs of human writing (reverse tells)
- 16. Indicators that do not work
- 17. Additional patterns merged from the humanizer skill (#217–223)
- Sources

Look up a numbered pattern with: grep -n "^55\." catalog.md

---

## 0. Read this first: how much these signs prove

- **No single sign proves anything.** Wikipedia calls these "observations, not rules". Large language models (LLMs) learned from human writing, so humans also produce every one of these signs.
- **Evidence comes from clusters.** One "pivotal" means nothing. A post-2022 text that stacks AI vocabulary, negative parallelisms, trailing "-ing" clauses and inline-header lists is a strong signal.
- **Humans are poor detectors.** In 2025 studies, untrained readers did about as well as chance. People who use ChatGPT heavily reached about 90% accuracy with about 3% false positives.
- **Detectors are imperfect.** GPTZero and Pangram beat chance, but paraphrasing, unfamiliar models and formatting changes reduce their accuracy.
- **Tells change by era and by model.** "Delve" peaked in 2023–24 and then collapsed. Em dashes were heavily suppressed after late 2025. Graphite found that 65% of tells belong to one model family only.
- **Humans are converging on AI style.** Words such as "delve", "meticulous", "boast" and "swift" have risen in human podcasts and speech since ChatGPT. AI style is not converging back toward human style.
- **The root cause is regression to the mean.** Models choose the most statistically likely wording, and reinforcement learning from human feedback (RLHF) pushes them toward broadly agreeable prose. Specific, unusual facts get smoothed into generic, positive, important-sounding claims. The subject becomes *less specific and more exaggerated* at the same time.

---

## 1. Content and meaning patterns

1. **Undue emphasis on significance, legacy and broader trends.** Ordinary facts get tied to something bigger. Watch for: *stands/serves as, is a testament/reminder, pivotal/crucial/vital/key role or moment, underscores its importance, reflects broader, enduring/lasting legacy, setting the stage for, marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted, forms part of the wider…*
2. **Significance claims on mundane topics.** Etymology, population figures or a species' habitat all receive "importance" framing.
3. **Hedged importance.** The text admits the topic is minor, then explains why it matters anyway.
4. **Eco-connection padding in biology topics.** Overstated links to "the broader ecosystem". The text also dwells on conservation status even when none exists.
5. **"Has shaped discussions/debates about…"** The subject is placed amid broad public conversations, often listed in threes.
6. **Undue emphasis on notability and media coverage.** The text lists outlets that covered the subject and labels their type (*regional media, trade publications, independent coverage, profiled in*) without summarizing what they said.
7. **Undue emphasis on identification by primary or tertiary sources.** For example: *"His personal website identifies him as…"*, *"His parliamentary biography records…"*, *"is listed in…"*
8. **Undue emphasis on online presence.** *"maintains an active/strong digital/social media presence."*
9. **Superficial analysis.** Commentary is bolted onto facts, usually as a trailing "-ing" phrase: *highlighting, underscoring, emphasizing, ensuring, reflecting, symbolizing, contributing to, fostering, cultivating, encompassing, enhancing, valuable insights, aligns/resonates with.* Web-connected models may attribute this commentary to a real source that never said it.
10. **Vague expressions of connection.** *"associated with," "connected to," "in connection with,"* used instead of a plain relationship. "Was associated with leadership of ExampleCorp" replaces "was CEO of ExampleCorp".
11. **Vague attributions (weasel words).** *Experts argue, observers have cited, industry reports, some critics, several sources* (when one is cited), *scholars* (when one person is cited).
12. **Overgeneralizing opinions.** One or two sources are presented as a widely held view. "Such as" is put in front of a list that is actually complete.
13. **Formulaic "Challenges and Future Prospects" endings.** *"Despite its [praise], X faces several challenges…"* This is followed by a vaguely optimistic outlook or speculation about future initiatives.
14. **"Awards and recognition" sections.** "X and Y" headings in general, and this exact heading in particular.
15. **Hedging disclaimers about available sources.** *"While specific details are limited…", "not widely documented", "based on available information", "in the provided sources".* Private-life variants include *"maintains a low profile"* and *"keeps personal details private"*. These claims are often invented.
16. **Corrective-framing disclaimers (mid-2026 onward).** *"[claim] should be treated as [symbolic/approximate] rather than [definitive]", "…does not by itself establish…", "should not be confused with…"*
17. **Didactic "important to note" disclaimers.** These are typical of 2023 models: safety caveats, advice to an imagined reader, and notes that rules "vary by jurisdiction".
18. **Leads that treat a list title as a real thing.** *"Historic churches of X refers to…"*, which uses "refers to" as if the article were about a term.
19. **Smoothing the specific.** A sharp fact becomes a generic description, for example "inventor of the first train-coupling device" becomes "a revolutionary titan of industry".
20. **Portability.** The sentence could move unchanged to an article about another company, person or topic.
21. **Generic claims without evidence.** Statements any organization could make, with no specifics.
22. **Fake-profound wisdom.** Lines that sound deep but mean nothing concrete.
23. **Telling instead of showing.** The text labels things as "fascinating", "surprising" or "interesting" instead of showing why.
24. **Superficial balance.** Every point is followed by a "however". This includes both-sides filler such as *"while X has benefits, it also has drawbacks"*.
25. **Advice with no steps.** *"Optimize," "be strategic," "stay consistent"*, without explaining how.
26. **Hollow promises.** *"Everything you need to know," "the ultimate guide," "this comprehensive guide."*
27. **Made-up specifics.** Invented statistics, names, case studies or examples presented as real, such as "Sarah, a marketing manager…"
28. **Grandiose stakes inflation.** Ordinary topics are framed as world-historically significant.
29. **Invented concept labels.** Coined compound terms such as "the supervision paradox" are presented as established terms.
30. **Belaboring the obvious.** The text defends an uncontroversial point against an objection nobody raised.
31. **Premise stacking.** The text gives a paragraph of evidence before each point, sometimes several times over.
32. **One-point dilution.** One idea is restated many ways to pad the length.
33. **Lacks depth.** No specific statistics, names, sensory detail, humour or lived experience.
34. **Blandly positive skew.** The default tone is agreeable, upbeat and inoffensive.
35. **Content biases.** Western-centric framing, and thinner or invented content for less-documented languages and regions.

---

## 2. Vocabulary: AI-associated words

The strongest signal is many of these words used together. Wikipedia calls this "one of the strongest tells". Take the lists literally: overuse of a word does not mean its synonyms are overused too.

### 2a. Wikipedia's core list
*Additionally* (especially opening a sentence), *align with, boasts* (meaning "has"), *bolstered, crucial, deep dive, delve, emphasizing, enduring, enhance, fostering, garner, highlight* (verb), *interplay, intricate/intricacies, landscape* (abstract), *meticulous/meticulously, pivotal, robust, showcase, tapestry* (abstract), *testament, underscore* (verb), *valuable, vibrant.*

### 2b. Vocabulary by model era (Wikipedia)
| Era | Signature words |
|---|---|
| 2023–mid 2024 (GPT-4) | Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant |
| Mid 2024–mid 2025 (GPT-4o) | align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant |
| Mid 2025–mid 2026 (GPT-5) | emphasizing, enhance, highlighting, showcasing, plus notability/media-coverage phrasing |
| Mid 2026 onward (GPT-6) | challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally. Also shorter sentences of about 8–20 words and heavier use of periods and commas |
| Grok (any era) | pseudo-scientific *causal, empirical, correlate*, and persistent *underscore* |

### 2c. Juzek & Ward (ACL 2025): the 21 focal words in scientific English
In order of how much each rose from 2020 to 2024 (the top word rose about 6,700%): delves, delved, delving, showcasing, delve, boasts, underscores, comprehending, intricacies, surpassing, intricate, underscoring, garnered, showcases, emphasizing, underscore, realm, surpasses, groundbreaking, advancements, aligns.

### 2d. Kobak et al. (Science Advances 2025): excess words in about 15 million PubMed abstracts
- Largest frequency ratios in 2024: **delves (28×), underscores (13.8×), showcasing (10.7×)**
- Largest absolute increases: **potential, findings, crucial**
- Common marker set: *across, additionally, comprehensive, crucial, enhancing, exhibited, insights, notably, particularly, within*
- Also: *intricate, meticulously, pivotal, realm*
- In 2024, 379 "style" words were in excess, 66% of them verbs. The study estimates at least 13.5% of 2024 abstracts were LLM-processed, and up to about 40% in some subgroups.

### 2e. Reinhart et al. (PNAS 2025): word-rate multiples against humans
- **GPT-4o:** camaraderie 162×, tapestry 155×, intricate 119×, underscore 107×, unspoken 102×, amidst 100×, palpable 95×, solace 95×, fleeting 84×, unravel 83×
- **GPT-4o Mini:** camaraderie, tapestry, palpable, grapple, intricate, fleeting, ignite, vibrant, amidst, cacophony
- **Llama 3 Instruct:** unease, palpable, intricate, camaraderie, policymaker, reminder, pang, prioritize
- "Tapestry" appears in 23% of GPT-4o outputs and "amidst" in 27%.

### 2f. Graphite (2026): model-specific evaluative words
- **GPT-6 Astra:** dependable 59×, practical 26×, meaningful 13×
- **Claude Opus 5:** deliberate 26×, steady 6×, measured 4.2×, *"is genuinely"* (1,021 uses against 4 in human text)
- **Gemini 3.1 Pro:** profound 25×, immense 22×, incredibly 18×

### 2g. Other recurring word families (Guy Macon checklist, Tropes, Reuters Institute and others)
- **Delve family:** delve, dive into, deep dive, unpack, explore (meaning "discuss")
- **Abstract nouns:** tapestry, landscape, realm, sphere, ecosystem, fabric, paradigm, synergy, framework, *load-bearing*
- **Testament family:** testament to, beacon of, embodiment of, hallmark of
- **Importance adjectives:** pivotal, crucial, vital, paramount, critical, essential, *absolutely essential*
- **Display verbs:** showcase, highlight, underscore, emphasize, spotlight
- **Nurture verbs:** foster, cultivate, nurture, used with abstract objects
- **Corporate verbs:** leverage, utilize, harness, capitalize on, streamline
- **Uplift verbs:** elevate, enhance, empower, supercharge, unlock, amplify, boost
- **Tech-praise adjectives:** seamless, robust, cutting-edge, state-of-the-art, best-in-class, world-class
- **Complexity words:** intricate, multifaceted, nuanced, complex (as filler), *multifaceted considerations*
- **Care words:** meticulous, painstakingly, carefully crafted
- **Liveliness words:** vibrant, rich, bustling, thriving, dynamic
- **Journey metaphors:** journey, embark, navigate, voyage, path, *navigate the complexities/landscape of*
- **Hype words:** game-changer, revolutionary, groundbreaking, transformative, paradigm shift, unprecedented, invaluable, exceptional
- **Marketing words:** payoff, unlock, elevate, amplify, streamline, boost, leverage, wins, tangible
- **Sentence-opening transitions:** Additionally, Furthermore, Moreover, Notably, Importantly, Ultimately, Consequently
- **Empty intensifiers:** truly, incredibly, deeply, profoundly, remarkably, fundamentally, absolutely, entirely, highly
- **"Magic adverbs":** *quietly*, silently, subtly, arguably, used to add drama to plain events
- **Resonance verbs:** align with, resonate with, speak to, in line with
- **"Key" as a stock adjective:** key insight, key takeaway, key factor, key role
- **Era clichés:** *in today's fast-paced world, in the digital age, now more than ever, in an ever-evolving landscape*
- **Semi-formal words (Reuters Institute):** commendable, comprehend, swift, boast, resonate, navigate, nuanced
- **Precision words (Gemini):** exactly, precisely, specifically
- **Fiction-coded words (Reinhart):** camaraderie, palpable, solace, fleeting, unspoken, unease, pang, cacophony
- **Stiff synonyms for plain words:** authored (wrote), relocated (moved), utilized (used), attempted (tried), passed away (died)

---

## 3. Grammar and syntax (measured in corpus studies)

36. **Avoiding "is/are" (the copula).** *serves as, stands as, marks, functions as, operates as, represents, refers to* replace "is". "is" and "are" fell more than 10% in academic writing in 2023.
37. **Fake-strong verbs instead of "has".** *boasts, features, offers, maintains.*
38. **Elaborate career verbs.** *"ventured into politics as a candidate"* (was a candidate), *"began his career as"* (was).
39. **Present participial clauses.** GPT-4o uses them at **5.3× the human rate** (PNAS). This is the grammar behind the trailing "-ing" analysis in item 9.
40. **Nominalizations** (turning verbs into nouns): **2.1×** the human rate in GPT-4o, and 1.5–2× in other instruction-tuned models.
41. **"That" clauses as subjects:** **2.6×** the human rate.
42. **Phrasal coordination** ("X and Y" pairs): **1.9×** the human rate.
43. **Downtoners** (barely, nearly) are overused by GPT-4o and underused by Llama.
44. **Underuse of the agentless passive.** GPT-4o uses it at about half the human rate.
45. **Longer words.** 5.2–5.7 characters per word, against 4.9 for humans (Graphite).
46. **Uniform sentence length.** Sentence lengths vary much less than in human writing, often with long sentences of about 27 words on average. The newest models favour short sentences of about 8–20 words.
47. **Elegant variation and synonym cycling.** Older models had repetition penalties, so they rotate names for one thing (dashboard, interface, portal…).
48. **High lexical diversity within one text** but sameness across many texts (MTLD, a measure of vocabulary variety).
49. **Removal of wordy constructions.** AI copyedits delete *in order to, as a result of, the fact that, all of the*. Humans keep them.
50. **Fewer contractions.** This is especially true of Gemini over time. The Washington Post found ChatGPT recently started using more "it's" and "you're".
51. **Hedge stacking.** *may potentially, could possibly, can sometimes, typically, more often than not, not necessarily.*
52. **Few qualifiers and superlatives.** Humans write *very, perhaps, tends to, one of the best, the only, the first*. AI avoids flat superlatives and casual hedges.

---

## 4. Rhetorical templates and sentence constructions

53. **Negative parallelism: "Not just X, but (also) Y."** *Not only… but…* or *It's not just…, it's…* This is the most frequently cited tell.
54. **"Not X, but Y" / "It's not X, it's Y."** The text denies the first quality entirely.
55. **"Y rather than X" (the reversed form).** This is very common in 2026 output: *"rather than merely/simply/relying…"* Opus 5 uses "rather than merely" at 160× the human rate, and GPT-6 Astra uses "the _ is not simply" at 576×.
56. **"Less like a _ and more like a _"** (Claude, 105×).
57. **Negation across several sentences.** *"His family was renowned… His life, however, took a path…"*
58. **"Not X. Not Y. Just Z."** A triple negation before a reveal.
59. **"The question isn't X, it's Y."**
60. **Denial of intent.** *"My intention is not to promote X but to inform."*
61. **Corrective framing in general.** GPT-6 Astra describes what things are *not* 12× as often as humans.
62. **Rule of three.** Reflexive triads of adjectives, phrases or clauses, sometimes stretched to four or five, used to make thin analysis look complete. This is especially telling in places where nobody adds style, such as edit summaries.
63. **Trade-off-free promises: "without X".** *without sacrificing, without losing, without compromising, without requiring.*
64. **Flagging importance.** *"X matters because…"* (357× in Astra), *"the distinction matters"* (zero human uses), *"matters more than", "it is important to note", "it's worth noting", "it should be noted", "bears mentioning".*
65. **"At its core."** Also *at the end of the day, ultimately.*
66. **"When it comes to…"** Also *in terms of, with regard to.*
67. **"Plays a role in"** and *contributes to, is a factor in.*
68. **"Whether you're X or Y…"** An opener that tries to address every audience.
69. **False ranges: "From X to Y."** *"from startups to enterprises"*, with nothing meaningful between the two ends.
70. **Rhetorical question with an instant answer.** *"The result? A Y."*
71. **"The obvious question is…"** Also *you might be wondering, now this might make you wonder, have you ever wondered why…*
72. **The colon reveal.** A short setup, a colon, then a dramatic payoff.
73. **Faux insight.** *"What nobody tells you", "the part most people miss", "here's the thing", "the truth is", "the hard truth".*
74. **False-suspense transitions.** *"Here's the kicker", "this is where it gets interesting", "the best part is…"*
75. **"X is just Y."** Something is reduced to an unrelated vivid image.
76. **Arbitrary "one".** *"one key factor", "one crucial element"*, used to sound focused.
77. **"Imagine a world where…"** Also *picture this, what if I told you.*
78. **"Think of it as…"** A patronizing analogy.
79. **Interpretive asides.** The text tells the reader how to read it.
80. **Rhetorical self-correction.** *"Actually, let me rephrase that", "or rather".*
81. **Appeal to familiarity.** *"a classic", "famously", "notoriously"*, used as authority without support.
82. **Rapid-fire historical analogies.** Lists of companies or revolutions offered as false authority.
83. **Blogging clichés.** *"It goes without saying", "Without further ado", "Everyone wants to…", "Ah, yes…", "You have the power to…", "Look no further", "Unlock the power of", "Take it to the next level".*
84. **Vague future endings.** *"The future is bright", "only time will tell", "the sky's the limit".*
85. **Era openers.** *"In today's fast-paced world…"*
86. **Anaphora abuse.** The same sentence opening is repeated in quick succession.
87. **Comma-clipped trailing phrase.** A short tail hung off a comma to close a sentence.
88. **Quotable one-liners.** Lines built to be screenshotted that carry no information.
89. **Self-echo.** The text reuses its own distinctive phrase from earlier.
90. **Excessive enumeration in prose.** *"The first… The second… The third…"*
91. **Compulsive counting.** The text states the number of items before listing them ("Here are five ways…").
92. **Sweeping emotional statements.** *"AI in journalism isn't just a tool, it's a revolution."*
93. **Words that say nothing.** Long passages with no information.

---

## 5. Structure and rhythm

94. **Launching straight into a list,** even for open questions.
95. **Bullets for everything,** where prose would read better.
96. **Over-structured short answers.** A three-sentence reply is split into headers and bold labels.
97. **Headings over tiny sections** of one or two sentences, or headings that contain only other headings.
98. **Rigid outline structure.** Overview, then key features, then challenges, then future outlook, then conclusion.
99. **Section summaries and "In conclusion".** *In summary, Overall, To sum up, All in all.* Paragraphs end by restating their own point.
100. **Fractal summaries.** "Tell them what you'll tell them, tell them, tell them what you told them" at every level of the document.
101. **The tie-back.** The ending loops back to restate the original question.
102. **Never-ending conclusion.** The close stacks clause after clause.
103. **Mic-drop ending.** A final "deep" one-liner.
104. **Recap ending.** A closing paragraph repeats the whole piece.
105. **Preamble (announce, then answer).** The text restates the prompt or announces what follows before delivering it.
106. **Reasoning leak.** The text narrates its own moves or deliberation instead of producing the output.
107. **Short punchy fragments.** Standalone fragments used for manufactured emphasis.
108. **Fragment drumbeat and one-line paragraph stacks.**
109. **Repeated sentence starters.**
110. **Identical sentence shapes.** Same length and same structure, with no short-long rhythm.
111. **List dumps.** Long inventories of nouns in one breath.
112. **Content duplication.** Paragraphs or sections repeated almost word for word.
113. **Fake-unscripted scaffolding.** *"And honestly…", "So yeah…"*
114. **"Where / What / Why" headings.**
115. **Colons in titles,** several in a row.
116. **Abrupt cut-offs.** Older ChatGPT stopped mid-text when it hit its output limit.

---

## 6. Tone, voice and register

117. **No authorial voice.** The text talks *at* the reader, not to them. Nothing ties pieces together into one recognizable author.
118. **Only second or only third person.** Rarely first person, and no natural switching between them.
119. **Overly clean text.** No typos and no slips. A sudden jump to flawless grammar compared with the writer's other messages is a sign. Perfect grammar *alone* is not.
120. **Formal or academic register.** For example "glucose" where a person might write "blood sugar" (ChatGPT compared with Gemini).
121. **No informal features.** No slang, "gonna", interjections or exclamation marks. Humans use exclamation marks more than 100× as often as current models.
122. **Few parenthetical asides** compared with human writers.
123. **Promotional, travel-brochure tone (2023–25).** *nestled, in the heart of, natural beauty, boasts a, diverse array, commitment to, renowned, groundbreaking.*
124. **Customer-service register.** *"I have carefully reviewed…", "I apologize for any inconvenience I may have caused", "If there are specific issues, please point them out…"*
125. **Corporate jargon at board-meeting level.** Technically correct but "off".
126. **Sycophancy and opening flattery.** *"Great question!", "You're absolutely right!", "What a great idea."*
127. **Self-referential signposting.** *"In this article we will explore…", "Let's break this down", "Let's unpack…", "Let's dive in", "Buckle up".*
128. **False vulnerability.** Performed self-awareness or admitted bias.
129. **"We" voice in a single author's personal writing.**
130. **Mannered prose.** Metaphor and flourish replace direct statement, for example "a dial worth turning" instead of "a parameter worth varying". Claude Opus 5 and Gemini 3.1 Pro score about 2.5× the human level on this measure.

---

## 7. Imagery and metaphor

131. **Cute metaphors.** Abstract things perform human or physical actions, such as data "whispering insights".
132. **Things that "live" or "sit" somewhere.** *"where the data actually lives."*
133. **Honest-dashboard metaphors.** Systems that "get honest", "tell the truth" or "reveal".
134. **Mixed or stacked metaphors** in one sentence.
135. **Engine words as decoration.** fuel, engine, rocket, catalyst, flywheel.
136. **Magic-solution clichés.** secret sauce, magic, silver bullet, holy grail.
137. **Forced figurative language** that clarifies nothing.
138. **An obsession with ghosts, quiet and silence** (Sam Kriss in the NYT Magazine). In one test, "quiet" appeared 10 times in 759 words. Emotions get "draped" over sentences as a cheap literary effect.

---

## 8. Formatting and punctuation

139. **Em-dash overuse.** This applied especially from 2022 to September 2026. Em dashes appear where humans would use commas, parentheses or colons, often with spaces around them, which goes against typographic convention. GPT-4.1 used about 3.3× the human rate. After GPT-5.1, OpenAI and Gemini suppressed them heavily, and by 2026 Claude Opus 5 sits about at the human rate.
140. **Punctuation monotony (the new tell).** Models trained to avoid em dashes now rarely use semicolons, parentheses or dashes at all, and lean on commas and periods more than humans.
141. **Curly quotes and apostrophes** (“ ” ’) from ChatGPT and DeepSeek, sometimes mixed with straight quotes in one text. Gemini and Claude usually do not use them. Word processors also produce curly quotes, so this is weak evidence.
142. **Overuse of bold.** Bold appears mid-sentence in a "key takeaways" style.
143. **Inline-header lists.** Each bullet starts with a **bold label followed by a colon**.
144. **Title Case Headings.**
145. **Emoji at the start of headings or bullets.** 🚀 ✨ 📚 ✅. The Washington Post found about 70% of ChatGPT messages had an emoji, and about a third had ✅, at about 11× the human rate.
146. **Unicode decoration.** Arrows (→), special characters, Unicode bold or script fonts, and non-breaking spaces.
147. **Exclamation inflation** in social-media-style output.
148. **Tables for two facts,** or small, sparse tables that should be prose.
149. **Markdown in the wrong place.** `**bold**`, `## headings`, `---` dividers and `[text](url)` links pasted into plain text or wikitext. Wrapping the text in triple-backtick code blocks (often labelled "wikitext") is close to definitive.
150. **Wrong heading levels.** A level-1 title repeated at the top, skipped heading levels, or many level-1 headings.

---

## 9. Chatbot residue: text addressed to the user

151. **Assistant openers.** *"Certainly!", "Of course!", "Absolutely!", "Here is a…", "Here's a polished version", "Answer:"*
152. **Closing offers.** *"Would you like me to…", "Let me know if…", "I hope this helps", "Is there anything else…", "Feel free to reach out".*
153. **Leftover instructions to the user.** *"Check/verify before publishing", "Before creating a real Wikipedia page, you should have…"*, and hidden planning comments.
154. **Placeholder text.** *[Your Name], [Entertainer's Name], [insert statistic], XX%, (Add your URL here), "Founded in [Year] by [Founder Names]".*
155. **Placeholder dates** such as `2025-XX-XX` in citation fields.
156. **Placeholder URLs.** `INSERT_SOURCE_URL_##`, `example.com/source1`, `example.com/article`.
157. **Knowledge-cutoff statements (2022–23).** *"As of my last knowledge update…"*
158. **Refusals and AI disclaimers.** *"As an AI language model…", "I cannot offer medical advice, but…"*
159. **Pasted chatbot preamble.** For example "Claude responded:" or "ChatGPT" at the start of the text.
160. **Paraphrase menus.** *"Here are several neutral paraphrases: 1. Recommended… 2. More formal…"*

---

## 10. Citation and technical artifacts

161. **ChatGPT markers.** `:contentReference[oaicite:0]{index=0}`, `oai_citation`, `citeturn0search0`, and `({"attribution":{"attributableIndex":…}})`.
162. **UTM tracking tags.** `utm_source=chatgpt.com` or `utm_source=openai` (ChatGPT), `utm_source=copilot.com` (Copilot) and `referrer=grok.com` (Grok). This nearly proves ChatGPT was used, though possibly only to find sources.
163. **Gemini markers.** `[cite: 1]`, `[span_1](start_span)`, and `<mark>` tags.
164. **Grok markers.** `<grok-card …>` and `grok_render_citation_card_json`.
165. **DeepSeek markers.** `【85†L261-269】`.
166. **Perplexity markers.** `[attached_file:1]`, `[web:1]`, and `ppl-ai-file-upload` URLs.
167. **`:::writing{variant="document"}` directive blocks.**
168. **The ↩ back-arrow character** next to footnotes.
169. **Hallucinated references.** Dead links that the Internet Archive has never seen, invalid ISBN checksums, DOIs that do not resolve, and DOIs that lead to unrelated papers.
170. **Book citations without page numbers or URLs,** or with page numbers that do not support the claim.
171. **Broken reference syntax.** Faulty reference reuse after every full stop, named references defined but never used, and irrelevant PubMed IDs such as PMID 3.
172. **Outdated access dates.** For example, an access date a year older than the edit.
173. **Non-existent categories and templates,** shown as red links. Dropped "Category:" prefixes and malformed `{{DEFAULTSORT, Name}}`.
174. **Whole article wrapped in `<nowiki>` tags.**
175. **Maintenance templates already in place.** A draft that arrives already marked "declined" with no reviewer, or with "Use mdy dates" and similar tags that a new editor would not add.

---

## 11. Edit summaries, talk-page comments and requests (Wikipedia)

176. **Template-style edit summaries,** formerly in first person with emoji or markdown (*"**Concise edit summary:** Improved clarity, flow…"*). Newer ones are overly procedural.
177. **Canned assurance of compliance.** *refined, enhanced, streamlined, improved clarity and flow, neutral/encyclopedic tone, verifiability, in compliance with Wikipedia guidelines.*
178. **Mentions of "preserved/retained/avoided".** *"…while preserving the original meaning and references."*
179. **Overemphasis on sourcing.** *"added sourced content", "with independent secondary sources", "improved attribution".*
180. **Itemized parameter and template names** in summaries (*"Corrected infobox parameters (image_size)"*).
181. **"Addressed reviewer feedback"** stated as if it needed saying.
182. **"Submission statements" for reviewers** that argue the subject's notability.
183. **Long comments split into titled sections,** subject lines and transcluded maintenance banners.
184. **Misquoted policies and invented shortcuts,** sometimes just "WP".
185. **Policy legalese and good-faith assurances.** *"aligns with Wikipedia's mission", "I assure you…", "I have taken the time to…", "Going forward, I will…"*
186. **Formulaic statements of intent.** *"I am committed to…", "My aim is to…"*
187. **Overjustified edit suggestions.** *"These changes would enhance the article's…"*
188. **Requests for review.** *"Could an experienced/uninvolved editor please review…", "I welcome any further feedback/guidance."*
189. **Stock willingness to improve,** combined with apparent failure to understand the feedback.
190. **Claims of human effort.** *"These are my own thoughts"*, despite clear signs.
191. **Dismissing AI accusations.** *speculation, subjective, unsubstantiated, "let's focus on the content rather than…"*
192. **Letter-style salutations and closings,** *"Respectfully"*, *"concrete"* as an adjective, *"I am happy to…"*
193. **Canned unblock requests** that include apologies for "any potential disruption".
194. **Canned user pages.** *About Me, My Interests, Let's Connect!, Happy Editing! 🚀*
195. **Permissions gaming.** Mass, quick, harmless-looking AI rewrites made to build up an edit count.

---

## 12. Social media and LinkedIn tells

196. **"Broetry".** One sentence per line, top to bottom.
197. **Hook formulas.** *"I was fired. Best thing that ever happened.", "Unpopular opinion:", "Stop doing X."*
198. **"Thrilled/excited/humbled to announce".**
199. **"Read that again", "Let that sink in".**
200. **Engagement-bait closers.** *"Agree?", "Thoughts?", "What do you think?"*
201. **"7 lessons I learned…"** with generic lessons.
202. **Humblebrag setups.** *"I don't usually post this, but…"*
203. **Thread markers** (🧵, "1/") on posts that are not threads.
204. **Hashtag walls.**
205. **"That's it. That's the post."**
206. **"P.S. Repost if this helped."**
207. **"No fluff, just value", "real talk".**
208. **Generic replies.** *"Great insights!", "So true!"*, or comments that open with "Certainly!"
209. **Fake vulnerability arc.** *"I failed. I was broke. Then I discovered X."*
210. **Contrarian template.** *"Everyone says X. They're wrong."*

---

## 13. Fiction and creative-writing tells

211. **Recurring names and motifs.** A 2026 Cornell study found that nearly 90% of LLM-written stories contain at least one of 11 recurring words, including *Elias, Mara, Elara, lighthouse, keeper*. Wikipedia's notes also mention *Elara Voss* and *whispering woods*.
212. **Formulaic narrative structure.** Maryland and DeepMind researchers found the tells go deeper than surface habits. They survive cliché removal, varied sentence lengths and deleted repetition.
213. **Fiction-coded emotional vocabulary.** camaraderie, palpable (tension), solace, fleeting, unspoken, unease, pang, cacophony, amidst.
214. **Ghosts, quiet and silence,** and emotions described in abstract terms instead of shown.
215. **Overuse of triads,** because three-part lists are overrepresented as "good writing" in training data.
216. **Characters and scenes that are vague** instead of specific.

---

## 14. Model "idiolects": each model has its own style

- **ChatGPT and Grok** focus on broader context and write longer. **Claude and Gemini** are more concise (Wikipedia, 2024–25).
- **ChatGPT:** emoji (especially ✅), "not just X but Y", curly quotes, UTM tags, and, from GPT-6, *dependable / practical / meaningful*, *"another dimension"*, *"together these"*, *"matters because"*, and more hedging (*may provide, can provide, not necessarily*).
- **Claude (Opus 5):** *deliberate, steady, measured, "is genuinely", "rather than merely", "less like a _ and more like", "what comes next", "looking ahead"*. Also extremes (*single most, arguably the most, every single, enormously*), more concrete numbers and timeframes (*twenty minutes, a handful, six months*), em dashes at about the human rate, and rising mannered prose.
- **Gemini:** intensifiers at 13× the human rate (*incredibly, absolutely, entirely, highly*), *profound, immense, "furthermore the", "ultimately this", "additionally the", "this comprehensive guide"*, fewer contractions, precision words, and almost no em dashes.
- **Grok:** pseudo-scientific vocabulary (*causal, empirical, correlate*) and persistent *underscore*.
- **Llama:** *unease, palpable, reminder*. Its instruction-tuned versions avoid obscenities more than 100×.
- **Tells turn over quickly.** Only 45% of GPT-6 Astra's tells are shared with GPT-5.6. Well-known tells (em dash, *delve*, *crucial*, antithesis, *it is important to note*, *at its core*, *in conclusion*, sycophancy, signposting, hedging, lists) fell 41–86% from the earliest to the latest model in each family.

---

## 15. Signs of human writing (reverse tells)

- Text that predates **30 November 2022**, before ChatGPT launched
- A consistent personal style across years, including the writer's own quirks
- The ability to explain one's own editorial choices and mistakes
- Plain "is" and "has" sentences, and plain verbs (*wrote, moved, used, tried, died*)
- Flat superlatives (*one of the best, the only, the first*)
- Casual qualifiers and intensifiers (*very, perhaps, pretty, sort of, tends to*)
- Wordy constructions (*in order to, the fact that, as a result of*)
- First person and inclusive phrasing (*we all know, we're going to*)
- Direct address to the reader (*you can't, did you know*)
- Anecdotes and time markers (*he said, years ago, last year, mom*)
- Personal enthusiasm (*love to, excited to, my favorite*)
- Exclamation marks, parenthetical asides, slang, contractions and typos
- Varied sentence lengths, with a mix of short and long

---

## 16. Indicators that do *not* work

- **Perfect grammar.** Many people are skilled writers.
- **Mixed casual and formal registers.** These may reflect a technical writer, youth or neurodivergence, or several editors.
- **"Bland" or "robotic" feel.** Actual AI text often does not read as robotic.
- **Fancy or academic prose in general.** Only *specific* words are overused, not formal style as a whole.
- **Transition words in isolation.** Only a few, such as *Additionally* and *Notably*, are real tells.
- **Unsourced content.** Most of it predates LLMs, and AI text now often includes citations.
- **Bizarre markup errors.** Random `<span>` tags and similar debris usually come from editors or extensions.
- **Correct, complex markup.** Visual editors produce this routinely.
- **Avoiding repeated words.** Some school systems teach this, Italian schools for example.
- **AI-detector percentages on their own.**

---

## 17. Additional patterns merged from the humanizer skill

These come from the humanizer skill, which draws on the same Wikipedia guide plus its own review of AI drafts. They are most common in documentation, essays and technical writing.

217. **Answering objections nobody raised.** *"This isn't mainly about…", "I'm not saying/arguing…", "To be clear,", "Don't get me wrong", "This is not to say…", "Some might say… but".* An unattributed statement about what the writer does *not* mean, on a topic that appears nowhere else. A direct claim such as "the API is not thread-safe" is not this pattern. Related to #30 and #61.
218. **Rejecting fake alternatives.** *"A tempting approach would be…", "One might be tempted to…", "You might think… but", "It would be easy to just…".* An option no reader would consider is introduced, dismissed in a clause and never mentioned again. Often it is a leftover from an earlier draft. Several short rejections in one passage are a stronger sign.
219. **Heading restated in the first sentence.** A heading followed by a one-line paragraph that only repeats it ("## Performance" / "Speed matters.") before the real content starts.
220. **Formulaic sayings.** *"X is the language/currency/architecture of Y", "X becomes a trap when…", "X is not a tool but a mirror".* An ordinary claim turned into an aphorism with no detail. Related to #22 and #88.
221. **Narrating the previous version in docs.** "This function was added to replace the previous approach of…" in documentation or code comments. History belongs in changelogs, release notes and migration guides. Elsewhere, describe current behaviour.
222. **Hyphenated compound pile-up.** *cross-functional, data-driven, high-quality, real-time, long-term, end-to-end, client-facing, decision-making*, stacked together and hyphenated even after the noun ("the report is high-quality").
223. **Dropped subjects and headline fragments.** "No configuration file needed. Results preserved automatically." The actor disappears. Note: models *underuse* the ordinary agentless passive (#44), so the fix is to restore the subject, not to purge every passive.

---

## Sources

**Primary field guides**
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), read in full
- [Wikipedia: Signs of AI writing/Style](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style)
- [Wikipedia: Signs of AI writing/Markup](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Markup), partly read
- [Wikipedia: Signs of AI use in comments](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_use_in_comments), partly read
- [User:Guy Macon/AI Slop Detection](https://en.wikipedia.org/wiki/User:Guy_Macon/AI_Slop_Detection), 120 tells
- [Tropes: AI Writing Pattern Directory](https://tropes.fyi/directory), 49 patterns
- [Signs of AI writing (encyclopedia article)](https://en.wikipedia.org/wiki/Signs_of_AI_writing)

**Research**
- Reinhart et al., ["Do LLMs write like humans?"](https://pmc.ncbi.nlm.nih.gov/articles/PMC11874169/), *PNAS* 2025
- Kobak et al., ["Delving into LLM-assisted writing in biomedical publications"](https://pmc.ncbi.nlm.nih.gov/articles/PMC12219543/), *Science Advances* 2025
- Juzek & Ward, ["Why Does ChatGPT 'Delve' So Much?"](https://arxiv.org/html/2412.11385v1), ACL Findings 2025
- Graphite, ["AI Tells"](https://graphite.io/research/ai-tells), Sept 2026
- Cornell, ["Who is Elias the lighthouse keeper?"](https://news.cornell.edu/stories/2026/10/who-elias-lighthouse-keeper-ai-fiction-tells-same-old-story), Oct 2026
- [404 Media on the AI-fiction detection study](https://404media.co/ai-fiction-is-easy-to-detect-because-its-stupid-and-bad-research-finds)

**Journalism and commentary**
- [Reuters Institute: How AI-generated prose diverges from human writing](https://reutersinstitute.politics.ox.ac.uk/news/how-ai-generated-prose-diverges-human-writing-and-why-it-matters)
- Washington Post analysis of 328,744 ChatGPT messages, via [Decrypt](https://decrypt.co/348923/5-biggest-tells-something-written-ai) and [RTÉ](https://www.rte.ie/brainstorm/2025/1128/1545935-chatgpt-ai-writing-text-detection-words-phrases-emojis) (the original returned a 403 error)
- Sam Kriss, NYT Magazine, "Why Does A.I. Write Like … That?", via [Max Read](https://maxread.substack.com/p/will-ai-writing-ever-be-good) (the original refused automated access)
- [Sean Kernan: 13 Signs You Used ChatGPT](https://seanjkernan.substack.com/p/13-signs-you-used-chatgpt-to-write)
- [Plagiarism Today: Em dashes and spotting AI writing](https://www.plagiarismtoday.com/2025/06/26/em-dashes-hyphens-and-spotting-ai-writing/)
- [Rolling Stone: Are em dashes really a sign of AI writing?](https://www.rollingstone.com/culture/culture-features/chatgpt-hypen-em-dash-ai-writing-1235314945/)
- [Inc.: 7 words that suggest AI](https://www.inc.com/jessica-stillman/7-words-suggest-text-written-with-ai.html)

**Could not be read:** the NCC Group PDF (unreadable), the Chronicle of Higher Education's "10 Ways" piece (paywalled), the rest of Tom Parish's Substack piece (paywalled), and Hollis Robbins's post (URL not found).
