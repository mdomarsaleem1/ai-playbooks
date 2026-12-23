# AI Playbooks style guide

This guide sets the writing and design standard for every AI Playbooks post and its companion folder. A post that follows it reads as one continuous argument, shows its evidence in clean exhibits, and leaves the reader with one decision they can act on this week.

## 1. Voice

- Write as a practitioner who has done the work. The reader should sense real failure modes and know where the money sits.
- State a judgment directly when the evidence supports it, and label estimates as estimates with a confidence level.
- Credit what teams already do well before naming the gap, because fairness earns the right to critique. Do it with a fact ("its weekly reports are good"), not a "X is not the problem" line.
- Put a revenue lens on every business argument: where the money is, which decision moves it, and how success is measured in dollars.
- Name the point where extra effort stops paying, and say plainly when a proposal has gone past it.

## 2. House rules

- No em dashes or en dashes. Use commas, colons, parentheses or a conjunction.
- No sentence fragments and no two- or three-word sentences in prose. Vary sentence length so the rhythm reads naturally aloud.
- Impersonal voice by default. Never the royal "we".
- Do not call a product or approach "cheap". Describe cost, value or the trade-off precisely.
- Use retail or fictional examples. No employer-specific details or internal figures.
- Banned phrases: "in today's fast-paced world", "the rapidly evolving landscape", "delve into", "let's dive in", "it's important to note", "it's worth noting", "tapestry", "game-changer", "unlock", "supercharge", "revolutionize".
- Replace hedging verbs ("might", "could", "may suggest") with a stated judgment, or drop the claim.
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

**Contrasts.** At most one "rather than" or "X, not Y" reframe and one ", while" contrast per section.

**Close.** End the post on the reader's next step, written as something they can do this week, or on the last beat of the story. No bold principles, no summary of the moves, no line about what will compound or decide the future.

**Numbers.** Write figures as numerals ($600,000, 12,000 buyers, 15 percent). Spell out only one to nine and numbers that open a sentence.

**People.** Put people in the story: the stylists, the marketing team, the manager who owns the system. A paragraph whose only subject is "the template", "the company" or "the initiative" reads as generated.

**Shape.** Let paragraph length follow the content. A two-sentence paragraph is fine when it carries one fact.

**Detector gate.** Before a post is scheduled or published, run all of its prose through [Sapling's free AI detector](https://sapling.ai/ai-content-detector) (no sign-up, 10 checks a day of up to 5,000 characters, so a 1,200-word post takes two checks) and through Pangram where an account is available. Record each score in the post folder's README. Restyling assistant-drafted prose does not move the score: in December 2026 tests, the Data-to-Revenue opening scored 98.8% AI on Sapling and a heavily restyled version scored 99.8%. The prose that ships has to be written or dictated by the author, with the assistant supplying the outline, numbers, exhibits and fact checks.

## 4. Exhibits

At least one exhibit per major claim, and at most four per post.

**Rules for every exhibit**
- The title is a full-sentence action title that states the finding ("Only a quarter of net worth can be reached within days"), never a label ("Figure 1: Net worth").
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
| Sentences under 12 words | at most 20% | 15% |
| Passive sentences | at most 10% | 9% |
| Compound sentences joined by "and" or "but" | at most 15% | 9% |
| Subordinate clauses per sentence | 0.7 to 1.0 | 0.96 |
| Verbs per noun | at least 0.55 | 0.60 |
| Nominalizations ("-tion", "-ment" nouns) | at most 7 per 100 words | 8 |
| Hedge words | at most 8 per 1,000 (house rule) | 15 |
| First person | none (house rule) | 1.8 per 1,000 |
| Reading grade (Flesch-Kincaid) | 9 to 12 | 14 |
| Headings | 3 to 4.5 per 1,000 words | 3.3 |
| Exhibits | 1 to 3 per 1,000 words | 0.9 |
| Machine-writing habits ([style_tells.py](style/style_tells.py)) | under 10 per 1,000 words | 8 (one article) |

Connect ideas with "because", "which" and "so" rather than stacking clauses with "and". Use "can" only for a real capability. Combine runs of short declarative sentences into one sentence with a clear cause or contrast.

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
11. Sapling, and Pangram where available, read the prose as human. No post is scheduled while either reads it as mostly AI.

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
