# Catalogue of AI writing tells

Compiled December 2026 from:

- Wikipedia, "Wikipedia:Signs of AI writing" (field guide maintained by WikiProject AI Cleanup): https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- Juzek & Ward, "Why Does ChatGPT 'Delve' So Much?", COLING 2025: https://aclanthology.org/2025.coling-main.426
- Stylometry and burstiness studies, e.g. https://arxiv.org/abs/2507.00838 and https://arxiv.org/pdf/2603.23219
- Press coverage of em-dash overuse (McGill OSS, VentureBeat, PCWorld) and the spread of AI vocabulary into speech (Scientific American).
- Community discussion (round 2): Hacker News threads ("Ask HN: How do people detect LLM text" item 47659807; "LLM cadence" items 47067234, 49513146; "How to stop Claude from saying load-bearing" item 48905248), r/linkedin and r/ChatGPT discussion as summarized by secondary sources (Reddit itself blocks automated reading), The Algorithmic Bridge "10 signs of AI writing that 99% of people miss", Decrypt "5 biggest tells", Sean Kernan "13 signs you used ChatGPT", Developers Digest on Claude tics, magicpost.in LinkedIn analysis (vendor data, treat numbers as indicative).

Wikipedia's own warning applies here: these are *symptoms* of text written without substance, not the problem itself. Fix the substance and most of them disappear.

## Contents
1. Content-level tells
2. Vocabulary, by era
3. Grammar and sentence structure
4. Formatting
5. Chat leftovers
6. What human writing does instead
7. Indicators that do NOT work
8. Community-spotted tells (Reddit, Hacker News, writers)

---

## 1. Content-level tells

**Undue emphasis on significance and legacy.** Everything is important, everything is a turning point. Phrases: stands/serves as, is a testament/reminder, a crucial/pivotal/vital/significant/key role or moment, underscores/highlights its importance, reflects broader, symbolizing its enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted.

> AI: "Founded in 2011, the shop stands as a testament to the family's enduring commitment to Utrecht's vibrant cycling culture."
> Human: "My dad opened the shop in 2011. He still does most of the wheel builds."

**Superficial analysis via -ing clauses.** A fact followed by a participle phrase that asserts meaning without evidence: highlighting, underscoring, emphasizing, ensuring, reflecting, symbolizing, contributing to, cultivating, fostering, encompassing, enhancing, "valuable insights", align/resonate with.

**Vague association.** "in connection with", "associated with", used to imply a link without saying what it is.

**Vague attribution.** "Industry reports", "Observers have cited", "Experts argue", "Some critics argue", "several sources" when one is cited.

**Formula conclusions.** "Despite its ... faces several challenges", "Despite these challenges", "Challenges and Legacy", "Future Outlook", "In summary", "In conclusion", "Overall". The tell is the rigid template, not mentioning challenges.

**Promotional tone (older models, still common in marketing copy).** boasts a, vibrant, rich (heritage), profound, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, diverse array, world-class.

**Notability padding (2025-26 models).** "has been featured in", "independent coverage", "maintains an active digital presence", "is recognized as".

## 2. Vocabulary, by era

A cluster of these is "one of the strongest tells" (Wikipedia). A single one is coincidence.

- **Core list:** Additionally (sentence-initial), align with, boasts, bolstered, crucial, deep dive, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate/intricacies, landscape (abstract), meticulous/meticulously, pivotal, robust, showcase, tapestry (abstract), testament, underscore (verb), valuable, vibrant.
- **2023 to mid-2024 (GPT-4 era):** delve, tapestry, testament, intricate, meticulously, boasts, garner, interplay, key, landscape, pivotal, underscore, vibrant.
- **Mid-2024 to mid-2025 (GPT-4o):** align with, bolstered, crucial, enhance, fostering, highlighting, showcasing, pivotal, underscore.
- **Mid-2025 to mid-2026 (GPT-5):** emphasizing, enhance, highlighting, showcasing, plus notability language.
- **Mid-2026 on (tentative):** challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally; more periods and commas; sentences clustered at 8 to 20 words.
- **Marketing/LinkedIn register (widely mocked):** game-changer, unlock, elevate, empower, harness, transformative, cutting-edge, seamless, synergy, holistic, journey, thrilled to announce, humbled, "in today's fast-paced world", "ever-evolving".
- **Grok-specific:** causal, empirical, correlate, underscore.

Juzek & Ward found ~50 words whose frequency in scientific abstracts jumped after ChatGPT's release, with "delve" up by an order of magnitude. They trace it to human-feedback fine-tuning: raters rewarded words that sounded sophisticated.

## 3. Grammar and sentence structure

**Copula avoidance.** serves as, stands as, marks, functions as, represents, boasts, features, offers, instead of plain *is* / *has*.

**Negative parallelism.** "Not only ... but also", "It's not just X, it's Y", "This doesn't just X; it Y", "No X, no Y, just Z", and more recently "Y rather than X". Wikipedia calls it "stereotypically an AI sign".

**Rule of three.** Adjective-adjective-adjective, phrase-phrase-phrase, used to make shallow analysis look complete.

**Uniformity (low burstiness).** Human writers vary sentence length and complexity a lot; LLM output clusters around a narrow band and uses more standardized grammar. Stylometric methods (Burrows' Delta, function-word profiles) still separate the two reliably.

**Elegant variation (older models).** Repetition penalties produced needless synonym-swapping ("the city... the metropolis... the urban center").

**Teaser constructions.** "The result?", "Here's the thing:", "The best part?", "Let's dive in", "Let's break it down".

## 4. Formatting

- **Em dashes.** Used where people would use commas, parentheses or colons; often spaced (" — "). Measured at about 3.3x the human rate for GPT-4.1. Some 2026 models were tuned to avoid them, so their absence proves nothing; heavy presence still reads as AI.
- Title Case In Section Headings.
- Boldface scattered through prose.
- Bullet lists with **Bolded inline headers:** followed by a sentence.
- Headings on content too short to need them; multiple top-level headings.
- Emoji at the start of headings or bullets.
- Markdown leaking into places that don't render it.

## 5. Chat leftovers

"I hope this helps", "Of course!", "Certainly!", "You're absolutely right!", "Would you like...", "Is there anything else", "Let me know", "Here is a more detailed breakdown", "Great question", "as of my last knowledge update", "As an AI language model", placeholders such as [Your Name] or INSERT_URL_HERE, and hedges like "While specific details are limited..." or "based on available information".

## 6. What human writing does instead

From Wikipedia's "Signs of human writing" and the stylometry literature:

- Simple "is/has" sentences: "there is a", "it has a".
- Plain verbs over stiff ones: wrote not authored, moved not relocated, used not utilized, tried not attempted, died not passed away.
- Real superlatives when true: "the only", "the first", "one of the best".
- Honest qualifiers: "very", "perhaps", "tends to", "I think".
- Some natural wordiness: "as a result of", "the fact that". People aren't perfectly efficient.
- Specific nouns: names, places, numbers, dates, products, quotes.
- Uneven rhythm, occasional fragments, paragraphs of different lengths.
- Opinions, asides, and a point of view.

## 7. Indicators that do NOT work
8. Community-spotted tells (Reddit, Hacker News, writers)

Wikipedia lists these as unreliable, so don't chase them:

- Perfect grammar (plenty of people write cleanly).
- Mixed registers.
- "Bland" or "formal" prose as such; only specific words are overrepresented.
- Transition words in isolation.
- Detector scores alone (non-trivial error rates; humans detecting AI score near chance in some studies).

The practical upshot for a writer: removing tells is not about fooling detectors. It's about not spending the reader's attention on words that carry no information.


---

## 8. Community-spotted tells (Reddit, Hacker News, writers)

The recurring point on Hacker News: once the obvious words are gone, people still spot AI by **cadence**. "You can remove all em-dashes from a piece of text and it still becomes clear." The tells are moving from vocabulary to structure.

### Cadence
- **Staccato bursts / "broetry".** Three or more very short sentences in a row, or one sentence per line: "Choppy. Fast. Saying nothing at all." Heavily mocked on r/linkedin. Overcorrecting away from long AI sentences lands you here.
- **Monotone punchiness.** The same punchy, hook-y register held for the whole piece without ever relaxing.
- **Even metronome.** Sentences all roughly the same length (one writer measured ~27 words average for older ChatGPT).
- **Hook, then evidence pile.** Bold claim, then a stack of supporting bullets, repeated.
- **Treadmill.** Circling the same idea in new words; no sense of where the piece is going. A 2,500-word text that could be 500.

### Reasoning habits
- **Equivocation seesaw.** "While X has many benefits, it is important to note that Y." Every claim balanced in the same breath. Human sentences are "spiky": they commit.
- **Subtext vacuum.** Spelling out what the reader should feel or conclude after showing it ("...a moment that showed just how much the team had grown"). Humans trust the reader.
- **Abstraction over sensation.** "comprehensive", "foundational", "nuanced", "dynamic", "framework", "ecosystem" in place of the concrete thing.
- **Latinate bias.** utilize (use), facilitate (help), demonstrate (show), leverage (use), commence (start), endeavor (try).
- **Hedge stacks.** "Typically", "more often than not", "might", "don't always", piled into one paragraph.

### Openers and closers (especially LinkedIn and blogs)
- "Here's what nobody tells you about...", "Here's what changed everything", "Here's the thing"
- "The key is...", "Stop doing X. Start doing Y.", "The real problem is...", "Unpopular opinion:"
- "Let's be honest..." (fine when followed by real candor; hollow otherwise)
- "The result?" / "The kicker?" / "The best part?"
- "I'm humbled and grateful to announce...", "Thrilled to share..."
- "Drop your thoughts below", "Comment YES if this resonates", "Agree?"
- "Without further ado", "It goes without saying", "Have you ever wondered why...?"
- Colon titles: "Remote Work: Revolution or Risk?"
- "The core insight:", "The key takeaway:", "That's the real unlock."
- Note: one LinkedIn dataset (vendor, unverified) found a genuine closing question or P.S. did *not* hurt reach. Don't strip them by reflex; strip the fake ones.

### Formatting
- Answering an open, conversational question with an immediate bullet list.
- Emoji as bullet markers; heavy bolding.

### Claude-specific tics
Reported by users and developers (some people now run hooks to rewrite them):
- "load-bearing" (as a metaphor), "honest take", "belt and suspenders", "that's the unlock", "smoking gun", "You're absolutely right"
- "genuinely" / "honestly" as intensifiers. Weaker evidence, but a commenter counted "genuine/genuinely" 46 times in Claude's guiding documents, and people notice it. "Honestly" also backfires: it implies the rest wasn't.
- Opus 5.5 reportedly uses ~99% fewer em dashes than Opus 5, so on current Claude, cadence and the phrases above matter more than dashes.

### What human writing does (community view)
- Register shifts: a formal word next to slang or a blunt monosyllable.
- First-person moments and asides; switching between "you" and "I".
- A consistent personal idiom across pieces (AI "changes voice from one post to the next").
- Lived experience and concrete detail. On LinkedIn this drove reach far more than avoiding any phrase.
- Read-aloud test: if a sentence doesn't come out of your mouth naturally, rewrite it.
