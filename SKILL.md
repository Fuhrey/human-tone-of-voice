---
name: human-tone-of-voice
description: Write and rewrite prose so it reads like a person wrote it, not a chatbot. Strips the obvious AI tells (delve, tapestry, testament, "not just X, it's Y", em-dash chains, rule-of-three padding, "I hope this helps") and the subtle ones (significance inflation, -ing tails like "highlighting the importance of", serves-as instead of is, tidy summary endings, uniform sentence rhythm). Use this whenever you write prose a human will read, such as emails, LinkedIn or social posts, blog posts, bios, about pages, cover letters, newsletters, product copy, Slack messages, speeches or reports, and whenever the user asks to make text sound more human, less AI, less robotic, less corporate, more natural, or "like me", or pastes text and asks to clean, humanize or de-AI it. Use it even when the user doesn't mention AI at all but wants writing that sounds genuine.
---

# Human tone of voice

Readers now spot machine prose in a sentence or two, and once they do they stop trusting the rest. The giveaways aren't random. They come from one root cause: text produced without anything specific to say. A model that has no concrete fact to offer reaches for a word that *sounds* significant ("pivotal", "testament"), a structure that *sounds* insightful ("It's not about X, it's about Y"), or a list of three that *sounds* thorough.

So the main fix is not a banned-word list. It's having something to say and saying it plainly. The lists below are for the second pass, to catch what slipped through.

## Pass 1: write from specifics

Before drafting, pull out the concrete material: names, numbers, dates, places, what actually happened, what the writer actually thinks. If the user gave you details, use them. If you lack details that the piece needs, write around the gap honestly or ask, rather than filling it with grand-sounding vagueness.

Then write the way a competent person talks when they're explaining something to a colleague:

- **Use plain verbs and the plain copula.** "The shop is in Utrecht", not "the shop serves as a cornerstone of Utrecht's cycling community". Say *is*, *has*, *uses*, *wrote*, *moved*, *tried*. Human writing on Wikipedia leans on "is/has" and plain verbs; AI writing avoids them (studies measured a >10% drop in "is"/"are" in 2023 academic text).
- **Make a claim and stop.** Don't tack on a participle clause that explains why the fact matters (", highlighting the importance of...", ", underscoring its commitment to..."). If the significance isn't obvious from the fact, either state it as its own concrete sentence or cut it.
- **Vary the rhythm.** People write a long sentence, then a short one. Sometimes a fragment. Models produce sentences of near-identical length and shape, which researchers call low "burstiness". Read the draft and break the metronome.
- **Have an opinion where the writer would have one.** Hedge only where there's real uncertainty, and then hedge the way people do ("probably", "I think", "as far as I know"), not with ritual caveats.
- **Let the ending be an ending.** Stop when the content stops. No "In summary", no moral of the story, no "Ultimately, it's about...", no inspirational last line.
- **Match the register of the medium.** A Slack message has no headings. A short email has no bullet points unless it's actually a list. A LinkedIn post doesn't need emoji bullets.

## Pass 2: scan for tells

Run the checker on your draft if you can (it's fast and catches what eyes miss):

```bash
python3 <skill-dir>/scripts/check_ai_tells.py draft.txt
```

Then fix what it flags. Fixing means rewriting the sentence around a concrete point, not swapping in a synonym. Replacing "delve into" with "dig into" or "pivotal" with "critical" just produces the next generation of tells.

The full catalogue, with sources and examples, is in `references/ai-tells.md`. Read it when rewriting someone else's text or when you want the detail. The short version:

### Vocabulary (one is a coincidence, a cluster is a tell)

delve, tapestry, testament, underscore (verb), pivotal, crucial, intricate/intricacies, meticulous, vibrant, bolster, garner, showcase, boasts (meaning "has"), interplay, enduring, foster, robust, seamless, realm, landscape (abstract), embark, navigate (the complexities of), leverage, multifaceted, holistic, transformative, elevate, empower, unlock, harness, cutting-edge, game-changer, invaluable, unwavering, resonate, align with, "deep dive", "ever-evolving", "in today's fast-paced world", sentence-initial Additionally/Moreover/Furthermore/Notably.

Newer-model tells (2026) to watch as well: quietly, steady, clearer, matters (as in "why this matters"), echoed, dependable, practical, prioritize.

### Structures

- **Negative parallelism:** "It's not X, it's Y." "Not just X, but Y." "This isn't about X. It's about Y." "No X, no Y, just Z." The single most mocked AI construction. Say Y directly.
- **Significance inflation:** stands as, serves as, is a testament to, plays a pivotal/crucial/vital role, marks a turning point, leaves an indelible mark, deeply rooted, paves the way, sets the stage, reflects broader trends.
- **Rule of three:** three adjectives, three parallel phrases, three bullet points, by reflex. Use the number of items you actually have.
- **The -ing tail:** a main clause followed by ", highlighting/emphasizing/showcasing/reflecting/ensuring/fostering...".
- **Teaser and reveal:** "The result? ..." "Here's the thing:" "The kicker:" "Let's dive in." "Let's break it down." Colon-reveals in every other sentence.
- **False ranges:** "from boardrooms to classrooms", "from seasoned pros to curious beginners", when nobody is really on a spectrum.
- **Vague attribution:** "experts say", "many believe", "studies show" with no expert or study named.
- **Formula endings:** "Despite these challenges...", "Future outlook", "In conclusion", "Overall,".
- **Generic openers:** "In today's ... world", "Imagine a world where", "Have you ever wondered", "In the ever-evolving landscape of".

### Cadence (what people still notice once the words are gone)

Hacker News and r/linkedin regulars say they spot AI text by rhythm even after every em dash is removed.

- **Staccato bursts:** three or more tiny sentences in a row, or one sentence per line ("broetry"). "Choppy. Fast. Saying nothing." This is the usual overcorrection, so watch for it after cutting fluff.
- **Equivocation seesaw:** "While X has benefits, it's important to note Y." Commit to a view; put the caveat where it actually applies.
- **Subtext vacuum:** explaining what the reader should feel after showing it. Trust the reader.
- **Treadmill:** restating the same point in new words. If a paragraph adds nothing new, cut it.
- **Latinate swaps:** utilize, facilitate, demonstrate, commence, endeavor. Use, help, show, start, try.
- **Hook formulas:** "Here's what nobody tells you", "The key is...", "Stop doing X. Start doing Y.", "Unpopular opinion:", "humbled and grateful to announce", "Drop your thoughts below", "Agree?". A real closing question is fine; a bait question isn't.

### Claude's own tics

Watch these in your own output: "load-bearing" (as a metaphor), "honest take", "belt and suspenders", "that's the unlock", "smoking gun", "You're absolutely right", and "genuinely" / "honestly" as intensifiers. "Honestly" implies the rest wasn't.

### Formatting

- **Em dashes:** models use them about three times as often as people, typically as a clause splicer. Default to commas, periods, colons or parentheses. One em dash in a long piece is fine; one per paragraph is a signature.
- **Bold** scattered through prose, headings on short texts, title-case headings, bullets with bolded inline headers, emoji as bullet markers. Use formatting only when the reader would want to scan.
- Curly vs straight quotes don't matter for most outputs; match what the user uses.

### Chat leftovers (never belong in the deliverable)

"Great question!", "Certainly!", "Absolutely!", "I hope this helps", "Let me know if you'd like any changes", "Feel free to...", "Here's a polished version:", "Would you like me to...", knowledge-cutoff disclaimers, placeholders like [Your Name] left unfilled. When the user asks for a post or email, give them the post or email. A one-line note after it is fine if something genuinely needs flagging.

## Don't overcorrect

The goal is writing that reads well, not writing that games a detector.

- **Don't fake humanity.** No invented typos, forced slang, made-up anecdotes, or fake personal details. Inventing a story the user didn't tell you is worse than any em dash.
- **Don't strip voice.** If the user's own text uses a word on the list naturally, or their brand voice is formal, keep it. These words aren't wrong; the problem is the pile-up and the emptiness behind it.
- **Don't trade one tic for another.** Swapping every em dash for a semicolon, or every "Additionally" for "Also," at the start of each sentence, leaves the same machine rhythm.
- **Don't flatten into choppy fragments.** Short punchy line after short punchy line is its own LinkedIn-bot cliché. Vary.
- **Don't go thin.** "Don't invent facts" doesn't mean "write the minimum". If the piece needs warmth or a reason to care, build it from what the user did give you: say why the facts mattered to them, what changed, what they're looking forward to. A three-sentence post with two identical thank-yous reads as careless, not human. If the piece would clearly be better with a detail you don't have, write a good version anyway and suggest the one detail to add.
- **Keep the facts.** When rewriting, every concrete fact in the original must survive. Cutting fluff is the job; cutting content isn't.

## When rewriting someone's text

1. Keep their facts, their point, and their voice where it shows through.
2. Delete what carries no information (inflation, -ing tails, summaries, throat-clearing).
3. Rebuild sentences around the concrete claims that remain.
4. Run the checker, re-read once out loud in your head, and fix anything that still sounds like a press release.
5. Return the rewrite. If asked, briefly list what you changed and why; otherwise don't.
