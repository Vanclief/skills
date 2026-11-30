---
name: explainer
description: >-
  Make a visual explainer: one self-contained HTML page that explains a pull
  request, issue, bug, plan or design with pictures and only the words the
  pictures need, so the reader sees what is wrong, what changes and what is
  theirs to do, without reading code. Use when the user asks for an explainer,
  a visual explanation, to explain or show something visually, or for a page
  that explains a PR, issue, bug, plan or design. A question answered in chat
  is the explain skill, not this one.
---

The reader knows the product, has not read the code, and gives the page a few minutes. They read the top, look at the pictures, and open only what they want more of. When they close it they can say what happens today, what the change does, and what is theirs to do or decide. The pictures carry the explanation: someone who looks only at the top box, the headings and the pictures still gets the story. Words are labels, plus the few sentences a picture cannot say.

**Only what is true.** Read the issue, the pull request, the code and the data before drawing anything. Every value on the page is one you read; a number taken from someone else's text says whose. A value you invented says "made-up example". What you could not confirm says "not confirmed". A value you worked out and nobody observed carries an asterisk (rule 10 below). Never fill a slot of the template with something you did not read: a missing reason or option is left out, and you say so when you hand the page over. No names, emails or phone numbers of real people, and no secrets: write the role instead ("the booker's name"). Why: the page gets forwarded, and a picture is believed more easily than a paragraph.

## What a reader can hold

A page fails when it is complete instead of clear. A reader holds about four new things at a time, and that is true of a reader who knows the product. So the page has a short main path, and everything else is one click away.

1. **The answer comes first.** The page opens with a box of three lines: what happens today, what the change does, and what is the reader's to do or decide. Someone who reads only that box knows the outcome. The third line names the decision itself ("Decide whether cancelling waits for the tax change"), not how many there are, and links to it.
2. **Then the map.** Under the box, the stops of the page in order, each a few words and a link to its section. Three to five stops. The reader always knows where they are and how much is left.
3. **One idea per section, five sections at most.** A section is one heading, one picture and at most three sentences. A second idea is a second section, or it is depth. The limits in rules 3, 5 and 6 count the heading and the sentences of the section. They do not count the labels inside a picture, the one-sentence part cards, or the options of a decision.
4. **Depth is folded.** Counts beyond the headline, limits, rare cases, the full before-and-after table, what is not in the change, what was dropped, how a number was obtained: each goes in a closed fold under the section it supports, and its label says what is inside ("Known limits (3)"). Three folds per section at most; what belongs to no section goes under the last one. The main path makes sense with every fold closed.
5. **Two new words per section.** A word is new when the reader does not already use it: a field, a role, a label you coined ("staff shortcut"), an everyday verb used in a special sense ("holds", "within reach"). Prefer the reader's own word, and never coin one that looks like a product word (a "lead" who hands out access, in a product that has sales leads). A new word you keep is clickable and opens one sentence that says what it means. When it first appears as a label in a picture, its clickable copy is in the sentence under that picture. One name for each thing, the same one everywhere on the page.
6. **Three numbers per section.** Each number says what it counts in the same line, and means the same thing wherever it appears again. The rest are depth. A section whose point is a count shows it as a big figure.
7. **Whole sentences.** A heading is a sentence the reader would understand if you read it to them with nothing else in front of them. "A stolen support account can make itself Admin in every complex", not "The same account, stolen: it makes itself Admin in the other 69". Cut whole sentences, never the words inside one.
8. **Like things are grouped.** Ten checks, six refusals or eight fields shown as equal cards are a wall. Sort them by what they have in common, into three groups at most, and draw the groups: "the two sides match", "the amounts fit". The full list, one line each, is a fold.
9. **The page is about the subject, not about the work.** How the change was built (commits, line counts, review rounds, test runs) is one line in a fold under the last section, and it says who reports it. What a developer looks up (operations, tables, who may do what) is a fold as well, never a section.
10. **A caveat is said once.** The date you read the data goes in the source line. A value you worked out and did not observe carries an asterisk, and the legend says what the asterisk means. A caveat repeated under every picture stops being read; one that changes a decision is written inside that decision.

## The story

1. **One real case, from start to end.** Pick one real example (one row, one request, one account) and follow it through every picture with its real values in monospace, so the reader can track one value from picture to picture. Where the case does not reach a branch that matters, bring in a second one for that branch and say so.
2. **Start with what the reader can see.** The symptom as it reaches them in the product: the screen, the message, the row, the count, with the wrong part marked. Never a table from the code. The cause comes after. A risk or a design has no symptom yet: then "today" is the one real case as it stands now, drawn in the picture every later section repeats.
3. **A new thing sits next to the known thing it mirrors.** When the change adds something the reader has no picture of, find the thing they already use that works the same way and draw both in one layout, one row each: invoice and income on the first row, payable and expense on the second. The known row is neutral, the new one has the change's color, and in "today" its place is an empty dashed box.
4. **The same picture for every state.** Draw the flow once, then repeat the same layout for each state: when it works, when it fails, after the change. Nothing moves between the copies, and only what differs has color. A step that exists only after the change holds its place in the earlier pictures as a dim dashed outline. The reader compares two pictures instead of reading a paragraph.
5. **Mark the exact spot.** The step where it goes wrong gets the problem color and a few words above it ("where the user is lost"). Something that should happen and does not is drawn dim and crossed out ("never asked"), never left out.
6. **Three colors, three meanings.** Orange is the problem. Green is what this change adds or fixes. Amber is the reader's: to do, to decide, or not tested yet. Everything else is neutral, and the legend sits under the map. The words carry the same colors (`.c-bad`, `.c-good`, `.c-open`): in a heading, and in a sentence under a picture, the few words that name the problem, the fix or the open point have that color, so the text is never all black and the eye knows where to land. Two colored phrases per section at most; in a numbered heading the text sits in its own `<span>` so the colored words stay in the line. The marker (`mark`) goes on the one thing to remember, once per section at most.
7. **Name the parts, three at most.** A change with parts labels them (Part 1, Part 2) on the picture, at the place each one acts, and gives each one sentence under it. More about a part goes in its fold.
8. **A decision is a question with its options.** Each thing the reader must decide is one card: the question, the options side by side with what each one gives and costs, and the one you recommend, marked, with the reason. When nobody has worked out options yet, the card is the question and what waits on the answer. Each thing the reader must do is a callout that opens with the action. What happens next is a row of steps in order, each saying who does it.
9. **One example the reader steps through.** When the point is how one thing changes over a few events (a balance after each payment, a status after each approval), use `.stepper`: two to four buttons that each say what happens, and under them the same picture in its next state. One stepper per page, and it counts as the one picture of its section.
10. **Say where the change ends, folded.** What is not in this change and where it goes instead. What was considered and dropped, with the one reason.

## The words

- **Title:** the question the reader would ask, in their words: "Who opened the gym?" The ticket's own title goes in the small line above it, with the date you read the data.
- **The top box answers the title.** Three short sentences: today, the change, the reader's part. "Today" is the problem in one sentence; for a risk, what could happen. It replaces a lead paragraph.
- **The reader's vocabulary.** Product words, not code: no file paths, no function names, no code blocks. A field or status the reader will meet on a screen or in a log keeps its real name, in monospace.
- **Short sentences, plain words, present tense.**
- **The cut test.** Remove a sentence. If the main path still tells the story, the sentence goes in a fold or off the page. A sentence earns its place on the main path with a reason, a condition or a consequence that a picture cannot show.

## Sections

The main path, in this order. Each section is a numbered card and a stop on the map; the components are in `template.html`.

| Stop | Shows | Component |
|---|---|---|
| Top of the page | the answer, the map, the legend | `.gist`, `.map`, `.legend` |
| Today | the symptom as the reader meets it, for the one real case | `svg.dia`, `table.row` or `.figs` |
| Why | the same picture, the faulty step marked | `svg.dia` or `.flow` |
| After the change | the same picture again, the parts labelled where they act | `svg.dia`, `.parts` |
| One example, step by step | the one real case through its events, when the change is about a value that moves | `.stepper` |
| Your part | each decision, each action, then the steps in order | `.decide`, `.callout`, `.steps` |

Folded under the section each one supports, as `details.more`:

| Fold | Shows | Component |
|---|---|---|
| How often | counts and shares, with the period | `.figs` |
| Before and after | one line per thing the reader can observe, for the example | `table.ba` |
| What stays the same | what the reader feared would change, and does not | `.facts` |
| Known limits | what the change does not cover; what is not confirmed | list, `.callout` |
| The full list | every check, rule or field behind a grouped picture, one line each | `table.ba` or list |
| For the developer | operations, tables, who may do what | `table.ba` |
| How it was built | commits, tests and reviews in one or two lines, with who reports them | text |
| Not in this change | what is left out and where it goes, what was dropped | `.notin` |

The subject decides the stops. A bug has all four. A feature has no failure: show today without it, then after with it. When the normal case needs showing before the failure makes sense, it is the picture of "Today". For a change already merged, "today" is with it and the old state is "before". For a plan nothing has built yet, the "after" picture is the proposal and every open decision is a `.decide` card. For someone else's pull request, "your part" is what the reviewer should check. Leave out a stop the subject has nothing for; never pad one.

## Build

1. **Start from the template.** Copy `template.html` from this skill's directory. Keep its `<style>` block and the arrowheads at the top of the body, and replace the rest: it holds one of each component, with filler that says what goes there. Add a class only when no component fits. The page is one file with no scripts, no web fonts, no external images or stylesheets, so it opens from disk and can be sent as it is. Clickable words, folds and the stepper are plain HTML and CSS (`popover`, `<details>`, radio buttons) and need no script. Write it in the language the user writes to you in.
2. **Choose the picture.** A chain with no branches is `.flow`: it is HTML, so its text wraps by itself, and one question with several outcomes is one `.flow` row per outcome. A flow with branches, a loop, a store, or a thing inside a thing is an inline SVG on a 1200-wide viewBox. SVG text does not wrap: break the lines yourself, using the widths per character noted in the template. Draw the thing itself only when that makes it recognizable at a glance (a face, a phone, a QR); no decorative icons. The `aria-label` tells the picture's story in one sentence.
3. **Save it** where the user says; otherwise as `.claude/explainers/<subject>.html` under the repository root, such as `issue-698-amenity-qr.html`. It is not part of the change: never stage or commit it.
4. **Look at it.** A page you have not seen is not finished. Render it and read the screenshot, with the harness's browser tool or headless Chrome:

   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --hide-scrollbars \
     --window-size=1280,4000 --screenshot=/tmp/explainer.png "file://$PWD/.claude/explainers/<subject>.html"
   ```

   Raise the height if the page is cut off. A tall screenshot is shrunk when you read it, and the small text in a diagram can no longer be judged: cut each diagram out and read it at full size. With `sips`, the top must be at least 1 and the top plus the height less than the screenshot's height:

   ```bash
   sips -c <height> 1280 --cropOffset <top> 1 /tmp/explainer.png --out /tmp/explainer-part.png
   ```

   The folds are closed in that screenshot. To see inside them, render a copy with every fold open:

   ```bash
   sed 's/<details class="more"/<details open class="more"/g' .claude/explainers/<subject>.html > /tmp/explainer-open.html
   ```

   A screenshot shows only the first step of a stepper. To see every step, render a copy with all of them shown:

   ```bash
   sed 's/class="stepper"/class="stepper all"/' .claude/explainers/<subject>.html > /tmp/explainer-steps.html
   ```

   A screenshot cannot click a word either. To read the definitions, render a copy where they are plain boxes at the end of the page:

   ```bash
   sed 's/<div popover /<div /g' .claude/explainers/<subject>.html > /tmp/explainer-defs.html
   ```

   Fix text that leaves its box or sits on other text, arrows that miss their box, and copies of a diagram that do not line up.
5. **Read it as the reader, folds closed.** Read only the top box, the headings and the pictures: is the story there? Then count in each section: one idea, at most two new words, at most three numbers, at most three sentences. Move what is over into a fold. Check every value against what you read.
6. **Hand it over.** Reply with the `file://` link first, then, in a few lines, what is open or theirs to do. Do not retell the page in chat.
