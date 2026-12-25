# AI Playbooks style guide

This guide sets the writing and design standard for every AI Playbooks post and its companion folder. A post that follows it reads as one continuous argument, shows its evidence in clean exhibits, and leaves the reader with one decision they can act on this week.

## Core principles

These principles govern every post and come before the rest of this guide. Where one of them clashes with an article rule below (a concrete opening, paragraphs that end on a fact, varied paragraph shape, no royal "we"), the article rule wins.

**Reader.** Readers are time-constrained, risk-averse leaders, some technical and some not, so every sentence has to work for both.

**Order.** Lead with the answer. Order the piece by the reader's decision path (recommendation, reasons, evidence, implications, alternatives, actions), never by the order in which the work was done. One governing thought runs through the post, the section openings alone make the case, and each point answers the question raised above it. Never force three parts or symmetry: let the evidence set the structure, with uneven sections where one point needs more proof.

**Three-depth read test.** The first paragraph gives the decision, the headings plus first sentences give the argument, and the full text gives the evidence.

**Paragraphs.** A working paragraph carries a point, the reason for it, named and dated evidence, and what it implies, and it ends in a position that makes the next paragraph necessary. Vary the order and length of those parts from paragraph to paragraph so they never settle into one template (section 3b). Background sits in its own context section. Write one idea per sentence, close each idea before the next opens, and give each idea full treatment in one place.

**Claims and numbers.** Invent no number, date, owner or commitment: leave it out or mark it [Pending]. A proposal reads as a proposal until someone has signed it off. Do not put "may", "might", "could", "somewhat" or "largely" on a claim; give the measured result, or a range with a confidence level and a date ("about 4 million members as of December 2026, medium confidence"). Every number carries its source, method and as-of date. Replace general statements with facts, numbers or named outcomes, because an untraceable number hurts more than a plain qualitative statement.

**Terms.** Spell out each acronym on first use, define each term once and keep its meaning fixed, and repeat the noun when a pronoun would reach back more than one sentence. Write "to" for ranges ("Q1 to Q3").

**Sources.** Put each link inside the sentence that cites it. Posts carry no separate Sources or References block.

**Actors.** Use active voice with a named actor, and describe people by their work function.

**Sentences about the post.** Leave them out: no throat-clearing ("In this section"), no forward references ("as discussed below"), no headings that narrate structure. Name the topic directly in each heading.

**Constructions to avoid.** Dramatized endings (state the risk plainly), negative parallelism ("not X, but Y": state Y), clever symmetric or FAQ-style headings, filler ("Here's the thing", "In a nutshell", "The rule is simple"), decorative triads, mirrored sections, repeated openings and canned conclusions.

**Banned words.** leverage, utilize, in order to, synergies, holistic, robust, deep dive, move the needle, going forward, moving forward, as it matures, in due course, to come, it should be noted, key takeaway, unlock value, drive alignment, transformative journey, seamless experience, navigate the landscape, foster collaboration, ultimately, in conclusion, comprehensive framework, various, a lot of, at the end of the day, basically, very, really, facilitate, empower, spearhead, streamline, underscore, showcase, pivotal, crucial, intricate, vibrant, additionally, consequently, that being said.

**Before publishing.** The answer comes first, the three-depth test passes, no dash, hedge or banned word remains, every number is sourced and dated, and the author reads the post aloud, rewrites anything they would not say, owns the thesis and final language, and approves it.

## 1. Voice

- Match the author's own writing samples, which the author keeps privately alongside the drafting files. Copy their rhythm, sentence length and plain verbs, and copy none of their personal details.
- Write as a practitioner who has done the work. The reader should sense real failure modes and know where the money sits.
- State a judgment directly when the evidence supports it, and label estimates as estimates with a confidence level.
- Credit what teams already do well before naming the gap, because fairness earns the right to critique. Do it with a fact ("its weekly reports are good"), not a "X is not the problem" line.
- Put a revenue lens on every business argument: where the money is, which decision moves it, and how success is measured in dollars.
- Name the point where extra effort stops paying, and say plainly when a proposal has gone past it.

## 2. House rules

- No em dashes or en dashes. Use commas, colons, parentheses or a conjunction.
- No sentence fragments and no two- or three-word sentences in prose. Complete sentences of six to ten words are welcome. Vary sentence length so the rhythm reads naturally aloud.
- Impersonal voice by default, with first person allowed where the author confirms the experience happened. Never the royal "we".
- Do not call a product or approach "cheap". Describe cost, value or the trade-off precisely.
- Use retail or fictional examples. No employer-specific details or internal figures.
- Banned phrases: "in today's fast-paced world", "the rapidly evolving landscape", "delve into", "let's dive in", "it's important to note", "it's worth noting", "tapestry", "game-changer", "unlock", "supercharge", "revolutionize".
- Replace hedging verbs ("might", "could", "may suggest") with a stated judgment, or drop the claim.
- Write "to" for ranges ("1926 to 2016").
- No arrows or symbols in prose. Write "Money, Math, Machine and Measure", not "Money → Math".

## 3. Structure of a post

Every post is a story with one spine: a single dollar, decision or household that travels through every section. If a section can be deleted without breaking the story, it does not belong.

| Part | Rule |
| --- | --- |
| Title | States an imperative or a counterintuitive claim, with one concrete number where possible. No clickbait: the post must pay off the title in its first exhibit. |
| Subtitle | One line that promises what the reader leaves with. |
| Hook | Open on a tension between what readers assume and what the evidence shows, made concrete with one number or scene, within the first three sentences. Let the number imply the question; never write "The question is". |
| Thesis | One paragraph near the top that names the moves the post will make. |
| Body | Three or four sections. Each heading makes a claim. When sections run in parallel, pair a short theme with the claim, separated by a colon ("Math: Size the opportunity before building"). Each section opens with its point. |
| Story | One practitioner or worked example that runs through the whole post, plus at most two short anonymized proof points from real, cited evidence. |
| Close | End on the reader's next step, something they can do this week, or on the last beat of the story (section 3a). No bold principles, no summary and no sermon. |

- Length: 800 to 1,200 words of prose. Longer means two posts.
- Every number has a source or is framed as a judgment. Every cited statistic carries its date, and its sample size where the source publishes one.
- Avoid repeating a sentence shape on a schedule, such as the same punchy closer at the end of every section.
- Avoid forced triads. Let the content decide how long a list is.

## 3a. Sounding human

Readers spot machine-written prose by its habits, not its facts. The first two AI Playbooks drafts averaged about 29 of these habits per 1,000 words, and the McKinsey article measured for comparison had 8. Keep a draft under 10 per 1,000, measured with [style_tells.py](style/style_tells.py).

**Banned framings.** Do not announce a point before making it. Cut: "The question that matters is", "The constraint is rarely X; it is Y", "A useful test is", "The practical starting point is", "The deciding question is", "The binding requirement is", "X shows the arithmetic", "useful rather than decorative", "which means the advantage shifts", "Together, the moves...", "at its core", "in other words", "the reality is", "here is why".

**Empty intensifiers.** Drop "genuine", "significant", "clearly", "credible", "honest", "sound", "disciplined", "practical", "actually", "robust", "meaningful", "crucial". Replace each with the number or fact that earns it, or cut it.

**Openings.** Open a paragraph on the example or the number, not on an abstract claim about the topic. "At the retailer, four million members receive each offer" beats "The retailer shows the arithmetic."

**Endings.** End a paragraph on its last fact. Never add a moral, a "which raises confidence" tail or a line about what the paragraph proved.

**Contrasts.** No "not X, but Y" reframes (core principles). At most one "rather than" and one ", while" contrast per section.

**Close.** End the post on the reader's next step, written as something they can do this week, or on the last beat of the story. No bold principles, no summary of the moves, no line about what will compound or decide the future.

**Numbers.** Write figures as numerals ($600,000, 12,000 buyers, 15 percent). Spell out only one to nine and numbers that open a sentence.

**People.** Put people in the story: the stylists, the marketing team, the manager who owns the system. A paragraph whose only subject is "the template", "the company" or "the initiative" reads as generated.

**Shape.** Let paragraph length follow the content. A two-sentence paragraph is fine when it carries one fact.

**Detector gate.** Before a post is scheduled or published, run all of its prose through [Sapling's free AI detector](https://sapling.ai/ai-content-detector) (no sign-up, 10 checks a day of up to 5,000 characters, so a 1,200-word post takes two checks) and through Pangram where an account is available. Record each score in the post folder's README. Restyling assistant-drafted prose does not move the score: in December 2026 tests, the Data-to-Revenue opening scored 98.8% AI on Sapling and a heavily restyled version scored 99.8%. Section 3b sets out the full workflow, gate order and stop rule.

## 3b. Writing that reads as human

This is the workflow for producing prose that a reader, and an AI detector, takes as human. The assistant does the writing. The author's dictated answers are an optional shortcut, not a requirement.

**What detectors measure.** Two families. Perplexity tools (GPTZero, Fast-DetectGPT) score how predictable each next word is and how much sentence length varies. Trained classifiers (Sapling, Pangram, Desklib) learn the overall shape of model-written text and are hard to move by swapping phrases. Section 3a removes the habits readers notice; this section is about the deeper pattern detectors notice.

**What December 2026 testing showed.** The original Data-to-Revenue opening scored 98.8% AI on Sapling. Eight rewrites in different voices (conversational, scene with dialogue, lowercase chat, anecdote, dense specifics) all scored 99.4% to 100% AI on Sapling or ZeroGPT. A Paul Graham essay scored 0.8% on Sapling and 0% on ZeroGPT; a 2026 McKinsey article scored 99.5% on Sapling. Plan for the stop rule in step 6.


### Patterns and counter-patterns

| AI pattern | Evidence | Human counter-pattern | Rule here |
|---|---|---|---|
| Uniform, predictable wording (low perplexity, low burstiness) | Perplexity detectors score this directly ([Pangram](https://pangram.com/blog/why-perplexity-and-burstiness-fail-to-detect-ai), [GPTZero](https://gptzero.me/news/how-ai-detectors-work)) | Mix 6-to-10-word complete sentences with some over 30; prefer the accurate, less obvious word | Flow and rhythm; section 7 sentence bands |
| Noun-heavy, information-dense prose | LLMs use nominalizations at 1.5 to 2 times the human rate ([CMU, Reinhart et al.](https://arxiv.org/abs/2410.16107)) | Make people and verbs the subjects ("the stylists read their clients"), not abstractions ("client insight generation") | Section 7: at most 7 nominalizations per 100 words, 0.55 verbs per noun |
| Trailing "-ing" clauses ("reflecting the significance of...") | Present participle clauses at 2 to 5 times the human rate (CMU); "hazy trailing clauses" in Wikipedia's AI-cleanup guide ([TechCrunch](https://techcrunch.com/2025/11/20/the-best-guide-to-spotting-ai-writing-comes-from-wikipedia/)) | End the sentence on the fact; give the consequence its own sentence with a real subject | 3a Endings |
| Too few ordinary passives | GPT-4o used agentless passives at half the human rate (CMU) | Allow a plain passive where the actor doesn't matter ("the offer went out twice") | Section 7 passive cap stays at 10%; don't drive it to zero |
| Style words ("delve", "tapestry", "intricate", "palpable") | Excess-vocabulary shift puts at least 13.5% of 2024 biomedical abstracts as LLM-processed ([Kobak et al.](https://arxiv.org/abs/2406.07016v5)); "tapestry" about 150 times the human rate (CMU) | Plain words; name the thing | Language to avoid |
| Generic importance claims ("a pivotal moment", "a broader movement") and stock descriptors | Wikipedia AI-cleanup guide (TechCrunch) | The number or the consequence that makes it matter | 3a Banned framings, Empty intensifiers |
| Formulaic dashes and stacked parallel clauses | Wikipedia AI-cleanup guide ([FlowingData](https://flowingdata.com/2025/10/20/signs-of-ai-writing-on-wikipedia/)) | Commas, colons, a second sentence | House rule: no em dashes; 3a Contrasts |
| Lists of three, tidy summary closes, bold principles | Our own habit counter: first two drafts about 29 habits per 1,000 words against 8 for a McKinsey article | Let content set list length; end on the reader's next step | 3a Close; style_tells.py |

**Where the house style and the detectors pull against each other.** The house rules ask for impersonal voice, no short sentences and dense McKinsey-style prose. The research above describes the LLM signature as dense, noun-heavy and smooth, and Sapling scored a 2026 McKinsey article 99.5% AI. When a post must pass a detector, loosen three things: allow first person where the author confirms the experience, allow complete sentences of six to ten words, and favor verbs over nouns.

### Steps

1. **Plan.** Fix the title, thesis, section headings, every number and every exhibit first. These do not change during rewriting.
2. **Draft each section in the target voice.** Apply 3a, plus:
   - Open on a person doing something, or a number, never on a claim.
   - Vary sentence length on purpose: some complete sentences of 6 to 10 words, some over 30, and no fragments.
   - Make people and verbs the subjects; cut nominalizations and trailing "-ing" clauses.
   - Never chain participles at the end of a sentence ("ensuring scalability, driving adoption"). Give each consequence its own sentence with a real subject.
   - Never write three medium sentences of 12 to 16 words in a row; break the run with a short sentence or a long one.
   - Use at most one list of three per section; break the rest into uneven pairs or single items.
   - Prefer the plain, slightly unexpected word over the safe one ("wince", "clearance patio chairs") when it is accurate.
   - Name concrete things: a weekday, a product, a role, a place.
   - No tidy wrap-up sentence at the end of a paragraph.
   - First-person claims about the author's own experience go in only after the author confirms them.
3. **Score every paragraph on Desklib** (on the author's Mac: `~/muse/ai-detector/.venv/bin/python ~/muse/ai-detector/score.py draft.md`). Rewrite any paragraph above 0.5. Ignore the Fast-DetectGPT column until it is recalibrated; it scored the Paul Graham essay as more machine-like than an AI draft.
4. **Rewrite only flagged paragraphs.** Keep the facts, numbers, exhibit references and the paragraph's job. Change the order of sentences, the angle of the example, the verbs and the rhythm. Three rounds at most per paragraph.
5. **Gate, in this order.**
   - Desklib: every paragraph under 0.5 (lenient; a pass here is necessary, not sufficient).
   - ZeroGPT (free, no sign-up): whole text under 50% AI. It agrees with Sapling on the calibration passages. Do not use QuillBot or Scribbr; they scored an AI draft 0% AI.
   - Sapling (10 free checks a day): whole text under 50% AI, run once per finished post.
   - Pangram, where an account exists.
   Record every score in the post folder's README.
6. **Stop rule.** If the post still fails Sapling after the rewrite rounds, pick one:
   - **Dictation shortcut:** the author answers 8 to 10 questions (one per section) in their own words; the assistant keeps those sentences, orders and trims them, and adds numbers and exhibits.
   - **Publish with disclosure:** add one line under the subtitle, for example "Drafted with AI assistance; argument, numbers and exhibits checked by the author." Readers who run a detector then see a match with what the post says about itself.

**Never** add typos, nonsense words, swapped characters, invisible characters or paraphraser "humanizer" tools to lower a score. The goal is better writing, not a fooled detector.

## 4. Exhibits

At least one exhibit per major claim, and at most four per post.

**Rules for every exhibit**
- The title is a full-sentence action title of at most 90 characters that states the finding with its subject first ("Only a quarter of net worth can be reached within days"), never a label ("Figure 1: Net worth").
- A one-line subtitle gives the subject and the units.
- A source line sits bottom left in small grey text.
- One message per exhibit, readable in ten seconds.
- One accent color carries the point. Everything else is neutral grey.
- In the post, a short bold label ("Exhibit 2") sits above the image, and the image carries its own title.
- Cite every exhibit in the sentence that relies on it, as "(Exhibit 2)", so the reader knows when to look.
- Put a one-line italic note under each image that defines terms, states assumptions or confidence, and flags fictional data.

**Palette**

| Role | Hex |
| --- | --- |
| Accent (ledger blue), the one thing the reader should see | `#1F5FBF` |
| Ink, titles and labels | `#1A1A1A` |
| Secondary text, subtitles and sources | `#5F6368` |
| Neutral bars and context | `#B9B9AE` |
| Negative values, used sparingly | `#D9534F` at reduced opacity |
| Table rules | `#DDDDDD` |
| Table header fill | `#F2F2F2` |
| Grade fills (scorecards only) | A `#CAECC8`, B `#CCE3FD`, C `#F9DCA4`, D `#F9BEBE` |

**Type and canvas**
- Inter for every chart and table: titles 17 pt semibold, subtitles 11 pt, labels 10 to 11 pt, sources 9 pt.
- White background, no dark themes, no gradients and no 3D.
- Export PNG at 200 dpi, about 2,000 px wide, with tight margins.
- Charts: horizontal bars for comparisons, stacked or waterfall bars for decomposition, and plain tables when exact values matter. No pie charts.

**Flow diagrams**
- Draw every process, loop or sequence with [archify](https://github.com/tt-a1i/archify) and keep its native look from the archify GitHub examples: the classic preset, JetBrains Mono labels, its own type colors and its legend. Do not recolor flows to the chart palette.
- Write the flow as an archify JSON file in the post's folder, export it with `archify export-svg <type> <file>.json <name> --theme light --preset classic`, then run [restyle_archify.py](style/restyle_archify.py) to crop it and add the action title, subtitle and note in Inter.
- Keep a flow to seven nodes or fewer with at most one feedback loop, and label every arrow with a one-word verb ("sized", "funded").
- Name legend entries in the reader's words ("Move", "Decision gate"), not archify's defaults.

**Reference tables**
- When a reader needs a lookup rather than a finding, such as the parts of a system or a definition list, use a plain table image: two or three columns, a bold first column, hairline rules and no fill.
- Place each exhibit directly under the heading or the paragraph that cites it, never in a block at the end.

## 5. Publication design

The Substack site uses the same system so posts and exhibits look like one product.

| Element | Setting |
| --- | --- |
| Background | `#FAF9F6` (paper) |
| Accent (buttons and links) | `#1F5FBF` |
| Wordmark and post titles | Instrument Serif |
| Section titles | Inter |
| Body | Spectral |
| Logo | A square with one quarter filled in ledger blue |

## 6. Companion files

Each post that ships with a template, prompt or data gets one folder:

```
posts/
  YYYY-MM-topic/
    README.md      what is inside, how to use it, link back to the post
    template.md    the reusable artifact, filled in with fictional figures
    prompt.md      a prompt that reproduces the artifact from the reader's own data
    assets/        exhibits as PNG, named exhibit-N-short-name.png
```

- Add each new folder to the table in the root README.
- Fictional figures only. No real names, accounts or employers.
- Everything is shared under the repository's CC BY 4.0 license.

## 7. Measured targets

These bands come from measuring 15 McKinsey articles published in 2026 for structure and a sentence-level sample of one, with the same script that checks our drafts ([style_metrics.py](style/style_metrics.py)). Where a house rule is stricter than McKinsey, the house rule wins. Run the script on every draft before it ships.

| Metric | Target | McKinsey benchmark |
| --- | --- | --- |
| Piece length | 900 to 1,200 words | median 2,300 |
| Paragraph | 3 to 5 sentences, 55 to 85 words | 4 sentences, 76 words |
| Median sentence | 17 to 22 words | 20 |
| Sentences over 30 words | 3% to 15% | 13% |
| Sentences under 12 words | 10% to 30% | 15% |
| Runs of three medium sentences (12 to 16 words) | none | not measured |
| Passive sentences | at most 10% | 9% |
| Compound sentences joined by "and" or "but" | at most 15% | 9% |
| Subordinate clauses per sentence | 0.7 to 1.0 | 0.96 |
| Verbs per noun | at least 0.55 | 0.60 |
| Nominalizations ("-tion", "-ment" nouns) | at most 7 per 100 words | 8 |
| Hedge words | at most 8 per 1,000 (house rule) | 15 |
| First person | only for experience the author confirms | 1.8 per 1,000 |
| Reading grade (Flesch-Kincaid) | 9 to 12 | 14 |
| Headings | 3 to 4.5 per 1,000 words | 3.3 |
| Exhibits | 1 to 3 per 1,000 words | 0.9 |
| Machine-writing habits ([style_tells.py](style/style_tells.py)) | under 10 per 1,000 words | 8 (one article) |

Connect ideas with "because", "which" and "so" rather than stacking clauses with "and". Use "can" only for a real capability. Favor verbs over nouns: make people the subjects of sentences. Short complete sentences are fine between longer ones; combine them only when three or more run in a row.

## 8. Pre-publish checklist

1. The post opens on a tension made concrete with a number or scene, and the question and thesis land within three sentences.
2. Every heading makes a claim, parallel sections use "Theme: claim", and the spine passes through every section.
3. Every number has a source or is labeled as an estimate, and cited statistics carry a date and sample size.
4. Each exhibit has an action title, a subtitle with units, a source line, one accent color, an inline citation in the text and a note line under it.
5. No banned phrases, dashes, fragments, royal "we", hedging or arrows.
6. Examples are retail or fictional, with no employer-specific details or internal figures.
7. The companion folder exists, its links open signed out, and the post links to it.
8. The prose has been cut by at least 20% from the first full draft and read aloud once.
9. The close ends on a next step or a story beat, and style_tells.py reports under 10 habits per 1,000 words.
10. The draft passes the measured targets in section 7.
11. The post passes the detector gate in section 3b, or carries the disclosure line from that section's stop rule.
12. The core principles hold: answer first, three-depth test, acronyms spelled out, links inside citing sentences with no Sources block, and no banned word.

## 9. Design kit

The [style](style) folder holds the visual system so every exhibit and page matches:

| File | What it is |
| --- | --- |
| [logo.svg](style/logo.svg), [logo-256.png](style/logo-256.png) | The mark: a square with one quarter filled in ledger blue |
| [palette.png](style/palette.png) | Every color in section 4 with its hex code |
| [publication-design.png](style/publication-design.png) | The Substack layout, colors and type in one view |
| [aiplaybooks.mplstyle](style/aiplaybooks.mplstyle) | Matplotlib style file with the fonts, colors and spacing |
| [exhibits.py](style/exhibits.py) | Helpers for bar, waterfall, table and scorecard exhibits with title, subtitle and source line built in |
| [make_samples.py](style/make_samples.py) | Builds the four samples below from fictional figures |
| [samples](style/samples) | One finished example of each exhibit type |
| [restyle_archify.py](style/restyle_archify.py) | Turns an archify SVG export into a post exhibit in archify's native style, cropped, with the action title, subtitle and note (needs cairosvg, Pillow and the JetBrains Mono font) |
| [style_tells.py](style/style_tells.py) | Counts machine-writing habits per 1,000 words (stock framings, empty intensifiers, moral closers, bold-principle closes) and lists each hit with `--examples`; style_metrics.py reports the same count |
| [style_metrics.py](style/style_metrics.py) | Measures a draft against the targets in section 7 (needs spaCy and en_core_web_sm) |

To make a new exhibit, copy `exhibits.py` and `aiplaybooks.mplstyle` next to your script, call the helper that fits the message, and write the action title before anything else.
