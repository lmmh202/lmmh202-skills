---
name: create-mock-exams
description: Create an expected exam paper (예상문제, 예상 시험지) from lecture materials, the exam types the user reports, and optionally a past exam (족보) whose format must be matched. Questions are always in English; all solutions come after the last question and explain each question and its answer in Korean. The deliverable is a PDF with answer space after each question. Use when the user asks for 예상문제, 예상 시험지, mock exams, or practice exams for a course.
---

# Create Mock Exams

Write an expected exam paper for the user's course. Base it on the lecture materials and on what the user says will appear on the exam. If the user gives a past exam (족보), match its format exactly. Always use this layout: every question in English first, then every solution in Korean at the end.

## Inputs

- **Exam scope:** lecture slides, papers, notes, or a textbook range. Read all of it before writing. For PDFs, follow the PDF skill when it is available. Extract the text page by page, and render the pages whose equations, diagrams, or tables did not come through in the extracted text.
  - On this machine the PDF Python environment is `~/.venvs/pdf` (run scripts with `~/.venvs/pdf/bin/python`). It has pypdf, pdfplumber, PyMuPDF (`pymupdf`/`fitz`), pypdfium2, reportlab, Pillow, and pandas. The system `python3` has none of these, so never use it for PDFs, and do not `pip install` into it. `pdftotext`, `pdftoppm`, `qpdf`, `mutool`, and `tesseract` are not installed, and `pytesseract`/`pdf2image` are not in the venv, so render pages with pypdfium2 or PyMuPDF and do not rely on OCR. The PDF skill's examples use bare `python3`; run them with the venv interpreter instead.
  - The textbook `Data-Communications-and-Network-5e.pdf` is about 67 MB; read only the page range in scope, not the whole file.
- **Reported exam types:** topics or question types the user says will appear, such as "10 ALOHA calculation problems" or "draw the CSMA diagram". Cover every one of them, and mark each with ★.
- **Past exam (족보), optional:** a file, image, or pasted text. When one is given, its format is required (see below).
- **Extra materials in the course folder:** quiz notes, summaries, or earlier solution files. Read them too. They often show which formulas or examples the instructor stresses.

If the scope is unclear, ask once. Otherwise make sensible assumptions and state them at the top of the paper.

## Choosing the questions

1. Cover every reported exam type first. If the user gives a count (for example, "10 calculation problems"), write exactly that many and vary them. Use different given values, solve for different unknowns, and include inverse problems.
2. Then add questions the user did not mention but that are likely to appear:
   - worked examples from the slides, with new numbers
   - definitions and comparisons the slides emphasize, such as A vs B tables, advantages and disadvantages, and taxonomies
   - derivations the slides state but do not prove
   - diagrams or flowcharts the slides show
   - key claims, numbers, and assumptions from any assigned paper
3. Group the questions by chapter or topic, unless a past exam dictates another order.
4. Base every question on the given materials. Do not test content outside the scope.

## Matching a past exam (족보)

When a past exam is given, the paper must follow its format:

- the header (semester, course name, professor, and the 학번/이름 line), with the same wording and layout
- the number of questions and how parts are split, such as (a), (b), (c)
- the point notation and point totals, such as **[7]**
- the question style: how commands are phrased (Explain…, Derive…, Calculate…), whether there are multiple-choice, short-answer, or essay questions, and how long each question is
- the numbering scheme and any section headings
- the way equations, matrices, and given data are presented

Keep the past exam's question types and difficulty, and change the specific values and wording so the paper is new practice. If the past exam has several sets, you may write several sets in the same format. Each set has its own questions, and all solutions still come at the very end.

## Paper layout (always)

```
<title / header — from the 족보 if one is given>
<scope and assumptions, one or two lines in Korean>

---

# Questions
<all questions, in English, numbered consecutively>

---

# Solutions
<one entry per question, in the same order and with the same numbers>
```

- **Questions are always in English.** That includes sub-parts, given data, and diagram instructions. Use the lecture's own English terms.
- **Solutions never appear under a question.** No hints and no answers in the Questions section. All solutions go after the last question.
- **Each solution is in Korean.** Keep technical terms in English where the lecture uses them, for example `vulnerable time` or `throughput`. Each solution has these parts:
  - **해석:** what the question asks, in Korean.
  - **풀이:** the full explanation, including formulas, every calculation step, diagrams (in fenced code blocks), and comparison tables where useful.
    - Always solve the way the lecture materials do. When the slides, notes, or textbook show a method for this kind of problem (a worked example, a stated procedure, a specific formula, a diagram, or a table), use that method, in the same order of steps and with the same notation, even if a shorter or different method exists. Name where the method comes from, for example (ch12 slide 15, Example 12.3). Use another method only when the materials show none, and say so in the solution.
    - Whenever a step uses a formula, first write the formula exactly as the source states it, with its source, for example `dB = 10·log₁₀(P₂/P₁)` (ch3.4 slide 7) or `T_c = DIFS + RTS + SIFS + CTS` (paper Eq. 15). Then, if the question needs another unknown, rearrange it step by step. Only after that, substitute the given values with their units and calculate.
    - Never start a step with numbers alone, such as `5 × 10^0.4 = 12.56 mW` or `−10 / (−0.5) = 20 km`, without the formula they come from. Keep units through the calculation, and convert units in a separate, visible step.
  - **답:** the final answer, stated clearly. Bold the key numbers or terms.
- Put shared formulas that many solutions use in a short block at the start of the Solutions section.

## Accuracy

- Check every numerical answer by running the calculation (for example, with Python). Do not copy numbers from the slides without checking them. If a slide or paper rounds a number or contains an error, give the exact value and explain the difference.
- Make sure each question can be answered from its given data, and has a single answer.
- Draw diagrams and flowcharts as ASCII in fenced code blocks so they read correctly as plain text; in the PDF, set them in a monospaced font.

## Output

The deliverable is always a single PDF. Do not make a DOCX, and do not leave a Markdown file behind.

1. **Draft in Markdown first.** Write the whole paper (questions and solutions) as a Markdown draft in the session's scratchpad directory, not in the course folder. Finish and check all content here: run every calculation, and fix questions and solutions in the draft before any PDF work. Write formulas in plain text with Unicode, such as `S = G·e^(−2G)`, not LaTeX.
2. **Build the PDF from the draft.** Save it in the course folder, for example `<course>/midterm-expected-questions.pdf`, and follow the naming of files already in that folder. Build it with reportlab in `~/.venvs/pdf`. Register a font that has Korean glyphs for the solutions, and use a monospaced font for ASCII diagrams so their columns line up.
   - Leave answer space after every question so the user can solve it on the page. This space is blank or ruled; it never contains hints or answers.
   - Size each space from the written solution, not from the question type. Count the lines the solution needs for that question or sub-part (its calculation steps, diagram rows, and answer), and leave about that many ruled lines plus one or two. Do not round up to half or full pages; most short answers need only two to four lines. Give each sub-part, such as (a) or (b), its own space.
   - Keep a question and its answer space on the same page. Start a new page before a question that does not fit.
   - Start the Solutions section on a new page so the user does not see the answers while solving.
   - Embed only the glyphs the paper uses. reportlab's `TTFont` subsets fonts on its own. PyMuPDF does not: `page.insert_text(..., fontfile=...)` or `insert_font` embeds the whole font file, and `Arial Unicode.ttf` alone is about 23 MB. For ASCII-only text added with PyMuPDF, such as page numbers, use a built-in font (`fontname="helv"`). If a TTF font is really needed there, call `doc.subset_fonts()` before saving.
3. **Check the PDF.** Render every page with pypdfium2 or PyMuPDF and look at it: no missing Korean glyphs (empty boxes), no cut-off questions or diagrams, no answer text in the Questions section, and Solutions starting on a new page. Also check the file size: a paper of about 30 pages should be well under 1 MB. If it is several MB, list the embedded fonts with PyMuPDF (`page.get_fonts()` and `doc.extract_font(xref)`), and remove the one that was embedded whole. Fix the draft or the build script and rebuild until it is clean.
4. **Delete the Markdown draft** and any build script once the PDF passes the check. Only the PDF stays.

- If the user later asks to change the paper, edit or rebuild from your current draft if it still exists in this session; otherwise regenerate the affected questions and rebuild the whole PDF.
- If the user is already solving part of the paper (for example "set1은 지금 풀고 있어서 여기엔 말고"), leave those pages exactly as they are. Build only the new question and solution pages with reportlab, matching the existing fonts, sizes, and layout. Then insert them with PyMuPDF `insert_pdf`: new questions go after the last question page of the target set, and new solutions go after that set's last solution. Renumber the footers of the pages that moved, using a built-in font as described above. Back up the original PDF in the scratchpad first. Afterwards, check that the text of every untouched page is unchanged, and that the file size is close to the original.
- In chat, briefly summarize what the paper covers: which reported types it includes, and what you added and why. Do not paste the whole paper into chat. Commit only when the user asks.
