# AI Playbooks style guide

This guide sets the writing and design standard for every AI Playbooks post and its companion folder. A post that follows it reads as one continuous argument, shows its evidence in clean exhibits, and leaves the reader with one decision they can act on this week.

## 1. Voice

- Write as a practitioner who has done the work. The reader should sense real failure modes and know where the money sits.
- State a judgment directly when the evidence supports it, and label estimates as estimates with a confidence level.
- Credit what teams already do well before naming the gap, because fairness earns the right to critique.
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
| Hook | A concrete scene, startling number or contrarian statement within the first three sentences. |
| Thesis | One paragraph near the top that names the moves the post will make. |
| Body | Three or four numbered sections. Each heading makes a claim ("Size the prize before writing any code"), never a topic label ("Sizing"). Each section opens with its conclusion and hands a question to the next. |
| Story | One practitioner or worked example that runs through the whole post. |
| Close | Where the argument leads over the next few years and the one decision to make now. Never a summary or a sermon. |

- Length: 800 to 1,200 words of prose. Longer means two posts.
- Every number has a source or is framed as a judgment.
- Avoid repeating a sentence shape on a schedule, such as the same punchy closer at the end of every section.
- Avoid forced triads. Let the content decide how long a list is.

## 4. Exhibits

At least one exhibit per major claim, and at most four per post.

**Rules for every exhibit**
- The title is a full-sentence action title that states the finding ("Only a quarter of net worth can be reached within days"), never a label ("Figure 1: Net worth").
- A one-line subtitle gives the subject and the units.
- A source line sits bottom left in small grey text.
- One message per exhibit, readable in ten seconds.
- One accent color carries the point. Everything else is neutral grey.
- In the post, a short bold label ("Exhibit 2") sits above the image. The image carries its own title.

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

## 7. Pre-publish checklist

1. The thesis fits in one sentence, and the hook lands within three sentences.
2. Every heading makes a claim, and the spine passes through every section.
3. Every number has a source or is labeled as an estimate.
4. Each exhibit has an action title, a subtitle with units, a source line and one accent color.
5. No banned phrases, dashes, fragments, royal "we", hedging or arrows.
6. Examples are retail or fictional, with no employer-specific details or internal figures.
7. The companion folder exists, its links open signed out, and the post links to it.
8. The prose has been cut by at least 20% from the first full draft and read aloud once.
9. The close names a direction and one decision, not a summary.

## 8. Design kit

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

To make a new exhibit, copy `exhibits.py` and `aiplaybooks.mplstyle` next to your script, call the helper that fits the message, and write the action title before anything else.
