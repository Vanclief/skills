---
name: lesson
description: >-
  Make a lesson: one self-contained HTML page that teaches a concept step by
  step, one screen at a time, with one picture, two sentences and one question
  per step, words the reader can click, and a short check at the end. Use when
  the user wants to learn or be taught something, asks for a lesson, or says a
  subject is hard to understand and wants it explained visually from the
  ground up. A page about one pull request, issue, bug, plan or design is the
  explainer skill. A question about code answered in chat is the explain skill.
---

The reader wants to understand a subject they do not know yet, and goes through the lesson alone, at their own speed. When they close it they can answer the lesson's question in their own words and use its words correctly. A person holds about four new things at once, so every limit below is small on purpose: a screen that asks for more is skimmed and nothing stays.

**Only what is true.** Check the subject against a source before you draw it: the documentation, the code, or a run. An example you invented says "made-up example". Everything the lesson leaves out or makes smaller than it is goes in "What this lesson simplifies" on the last screen, with what is true instead. No names, emails or phone numbers of real people.

## Plan it before drawing

1. **One question.** The lesson answers one question the reader would ask, in their words: "What is garbage in a program's memory?" It is the title. Something that does not help answer it is not in the lesson. A lesson that compares two things still asks one question, and it may have two halves: "Go or Rust: who frees the memory, and what does it cost you?"
2. **Four to seven steps, one idea each.** Write the ideas as sentences and put them in the order they depend on each other. A subject that needs more is several lessons: build the first, and say "Lesson 1 of 3" and what the next ones cover.
3. **Start from the smallest part.** The first step shows the basic unit of the subject (a cell of memory, one row, one request). Each later step adds one thing to what the reader already has.
4. **The parts get their names before they move.** A step that shows something happening uses only words from earlier steps. If a process needs three new words, the words come first, in their own steps.
5. **Two new words per step at most.** A new word is clickable in the heading of its step and in the sentences under a picture, once per sentence, in any form (free, frees, freed). In questions, options and feedback it is plain text. One name for each thing, the same one on every screen.
6. **The real parts, drawn simply.** Draw the subject's own parts: cells, blocks, arrows, tables, boxes with real names. No characters and no metaphor world. A comparison breaks where the real thing differs, and the reader cannot tell where that is. Simplify the language, never the subject.
7. **One example through the whole lesson.** The same few names and values in every step (`req`, `order 42`), in the same places. A picture that returns keeps its layout and adds to it, so the reader sees what is new without searching.
8. **A comparison shows both sides in the same picture.** First the problem both sides solve, then each side on the lesson's one picture with the same example, so only the difference changes. The costs come after the mechanics, and the last step is a table with one row per thing compared: what is good in green, what it costs in orange, each claim with its source in small text. Its question is a concrete case to decide.

## A screen

One column, read from top to bottom, with nothing beside it. The progress dots are slim and the word list sits behind a button.

- **Heading:** the step's idea as a whole sentence, with its key word in color. It must not give away the answer to the step's question.
- **Picture:** one. What is new in this step is indigo. Everything from earlier steps is neutral.
- **Two sentences** under the picture, three at most. They say what the picture cannot. Names in the sentences are the names in the picture.
- **One question ("Your turn").** The reader answers before they are told: ask what happens next, or ask them to click the right thing in the picture. The answer then changes the picture (`svg.before` becomes `svg.after`) and one or two sentences say why. Every wrong option is something a person could believe. The best wrong option is what most people would guess.

The question card is the one loud thing on the screen: tinted, with a border and a badge on its edge. It goes calm once answered, and the eye goes back to the picture. Nothing else on a screen is styled to compete with it.

## Color

Text that is all black gives the eye nowhere to land. Color carries meaning, each color has one meaning, and a thing has the same color in the sentence as in the picture.

| Color | Means | In the text | In the picture |
|---|---|---|---|
| Indigo, dotted underline | a new word, clickable | `button.t` | `.new`, `.acc` |
| Teal | the first kind of named thing | `code.k1`, `.c-k1` | `text.k1` |
| Magenta | the second kind of named thing | `code.k2`, `.c-k2` | `text.k2` |
| Orange | the problem, the wrong answer | `.c-bad` | `.gar`, `.lost`, `text.o` |
| Green | right, still fine | `.c-good` | `.ok`, `text.g` |
| Yellow marker | the one thing to remember | `mark` | not used |

- **Kinds of names:** decide what the subject's two kinds are (variables and blocks, clients and servers, tables and rows) and give every name its kind's color everywhere. A subject with one kind uses one. Never a third. The things a lesson compares (Go, Rust) are not names: they stay black and head their pictures ("In Go", "In Rust").
- **One marker per screen.** It goes on the few words the reader should still have tomorrow. Two markers on a screen mean neither is the one thing.
- **Headings** carry one or two colored words, in the color that word has in the lesson.
- **Feedback** can color the part that surprises: orange for the catch, green for what is fine.
- The first screen shows the key for the colors the lesson uses.

## The first and the last screen

**First:** the question as the title, with a line saying how many steps and how long, at about a minute a step. Then how a screen works, as three small drawings (they come with the template), and the steps as a grid of thumbnails. Each thumbnail is a small drawing of that step's own shapes in its own colors, and clicking it opens the step. Then the color key. Small drawings only: each one shows a real thing from the lesson, none is decoration.

**Last:** three questions answered from memory, with no picture. The third asks the lesson's own question back. When all three are answered the page shows "You can now say it": the answer in two or three sentences the reader could repeat to someone. Then what comes next, and "What this lesson simplifies", folded. A lesson that states facts from outside (documentation, a survey, a run) names them in a second fold, "Sources"; a number or a quote also names its source where it stands.

**A series:** the next lesson is a link once it is built, and "not built yet" until then. When you build a lesson, update the "Next" line of the one before it.

**Words:** every new word has an entry with a small picture and one sentence that uses only words the reader already has at that point.

## Build

1. **Start from the template.** Copy `template.html` from this skill's directory. Keep its style block, the arrowheads at the top of the body and the script at the end, and replace what is between: the filler says what goes in each place. The comment at the top lists the attributes the script reads. `example.html` is a finished lesson (six steps on memory and garbage): read the parts you need to see how a picture grows from step to step. The page is one file with no web fonts and no external scripts, images or stylesheets, so it opens from disk. Write it in the language the user writes to you in.
2. **Draw.** Pictures are inline SVG on a 1140-wide viewBox. SVG text does not wrap: break lines yourself, using the widths per character noted in the template. A drawing that repeats across steps goes in the hidden `<defs>` once and is placed with `<use>`. Inside such a drawing a CSS rule reaches text only through a single class (`text.h`), never through a parent.
3. **Save it** where the user says; otherwise as `.claude/explainers/lesson-<n>-<subject>.html` under the repository root, or under `~/.claude/explainers/` outside a repository. It is not part of any change: never stage or commit it.
4. **Look at every screen.** A screen you have not seen is not finished. The page opens a given state from its address: `#3` is the third screen, `#3:b` answers its question with option `b`, `#3:b:heap` also opens the word `heap`, `#3::words` opens the word list, and the last screen takes one answer per question (`#8:b,c,c`). The first screen is `#1`, so step 3 is `#4`.

   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --hide-scrollbars \
     --window-size=1280,1400 --screenshot=/tmp/lesson-3.png "file://$PWD/.claude/explainers/<file>.html#3:b"
   ```

   For each step render it unanswered and with the right answer, and check that the right answer shows "Yes." and the picture changes. Open one word per step. Fix text that leaves its box or sits on other text, arrows that miss their box, and anything on a screen that is louder than the question card.
5. **Read it as the reader.** Go through the screens in order and count: more than two new words on a step, more than three sentences, a word used before its step, a second marker, a name in black, a heading that answers the question. Each one is fixed before you hand over.
6. **Hand it over.** Reply with the `file://` link first, then in a few lines what the lesson covers and what the next lesson would be. Do not retell the lesson in chat.
