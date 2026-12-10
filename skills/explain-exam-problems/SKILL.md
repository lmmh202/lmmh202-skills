---
name: explain-exam-problems
description: Solve and explain exam or practice problems (예상문제, 족보, quizzes, problem sets) in Korean, sub-question by sub-question - the original English text, its Korean translation, then a step-by-step solution where every formula is written first with its exact source (slide, Example, paper equation) before any numbers. Use when the user asks for a 풀이 or solution of a question (e.g. "Q3 풀이 ㄱㄱ", "Easy Part 풀이해줘", "이 문제 풀어줘", "(b)도 풀이해봐"). Not for coding-test problems (use explain-coding-test) or for writing new questions (use create-mock-exams).
---

# Explain Exam Problems

Explain how to solve each requested problem so the user can reproduce the solution, with full working, on a closed-book exam with no calculator. Answers are short answers with the work shown, not essays.

## Before writing

- Read the problem's exact text from the source file (the mock exam PDF, past exam, or problem set). Do not work from memory or from an earlier summary. For PDFs use `~/.venvs/pdf/bin/python` with PyMuPDF (`import pymupdf`); the system `python3` has no PDF libraries.
- If the file has its own solution section, read it too, but check it rather than copying it. Re-derive every number, and run anything non-trivial in Python (CRC divisions, sums of many terms, probabilities). If the file's solution is wrong, say so and give the correct one.
- Find where each formula comes from in the course materials: lecture slide and page, Example number, figure or table, or paper equation and page. Cite it exactly as the materials name it, for example `[ch3.4 slide 12, Example 3.29]` or `[논문 Eq. (14) (p.603)]`. If a formula is not in the materials, say where it comes from instead (the problem's own definition, a midterm chapter, basic calculus).

## Layout

Write in Korean. Keep technical terms in English where the lecture uses them (syndrome, codeword, back-off, throughput, NAV).

```
# Qn. <topic in Korean>

**문제 공통 부분**                  ← only if the question has a shared stem, given data, table, or figure
원문: <English stem, verbatim>
번역: <Korean translation>
(given values as a table when there are several)

---

## (a)

**원문:** <English text of (a), verbatim>
**번역:** <faithful Korean translation of (a), not a summary>

**풀이:**
<steps>

**답:** <final answer, key numbers in bold>

---

## (b)
...

## 답 정리
| 소문항 | 답 |

## 자주 틀리는 곳
1. ...
```

- Interleave per sub-question: (a) 원문 → (a) 번역 → (a) 풀이 → (a) 답, then (b). Never put all translations in one block at the top.
- If the question has no sub-parts, use one 원문/번역/풀이/답 block.
- Reproduce figures and blank diagrams from the question as ASCII in a code block so the original is visible.
- When the user asks for several questions at once (a whole part), repeat this layout for each question and end with one summary table for the part.

## Math rendering

The chat view renders LaTeX (`$…$`, `$$…$$`) in normal text, but **not inside markdown table cells**. There the source shows raw, `_` pairs turn into italics (`\sum_{s'}P_{ss'}` shows as `sum{s'}P{ss'}`), and every `|` (as in `π(a|s)`, or `\|`) splits the cell into a new column.

- Never put LaTeX in a table cell. Write formulas in a cell as plain Unicode: `v_π(s) = Σ_a π(a∣s)·q_π(s,a)`, `γ`, `Σ`, `²`, `≈`.
- Never put a plain `|` in a cell, not even escaped as `\|`. Use the Unicode divides sign `∣` (U+2223) for conditional bars: `π(a∣s)`, `E[G_t ∣ S_t = s]`.
- If an answer is a long formula, or there are several, write them under the table instead of in it. `답 정리` can then use short labels like "식 ①, ② (아래)".
- Inline `$…$` is only for short formulas (one sum or one subscript group, like `$v_\pi(s')$`). A long inline formula, especially one with `\left( … \right)` or several `_{…}` groups, can fail to render and falls back to raw source with `_` turned into italics. Write any longer formula as display math: `$$…$$` alone on its own line, with a blank line before and after, never inside a bullet or table. Use plain `(` `)` instead of `\left(` `\right)`.
- Before sending, check every table row for `$`, `\`, and `|` inside a cell, and every inline `$…$` for length.

## Solving rules

**Formula first, with its source.** At every step that uses a formula:
1. Write the source in brackets, then the formula exactly as the source states it.
2. If the question asks for a different unknown, rearrange the formula step by step.
3. Only then substitute the given values with units, and calculate.

Never start a step with bare numbers such as `20 × 10^(−0.7)` without the formula they come from.

**Units.** Keep units through the calculation. Convert units in a separate, visible step: byte × 8 = bits, km → m, μW → mW (1 μW = 10⁻³ mW), MHz → Hz.

**No-calculator notation.**
- Leave values that need a calculator in exact form as the answer: 10^(−0.7), log₂1001, 10·log₁₀63, 0.9⁹. Add an approximation only as `(참고 ≈ …)`.
- Compute values that are easy by hand: log₂1024 = 10, 10^3 = 1000, 0.6³ = 0.216, 2⁴ = 16.
- For comparisons or yes/no decisions, show how to decide without a calculator. Use powers-of-two bounds (8 < 10 < 16), 1001 ≈ 2¹⁰, or log₂11 > 1 → C > 1 Mbps.

**Solve the way the lecture does.** Use the method, step order, and notation of the slides' worked examples, for example CRC binary division with AND/XOR where a leading 0 uses 0000. Name the Example you follow. Add a shortcut only after the lecture's method, and state when the shortcut is valid. For example, the shortcut "d_min = smallest nonzero weight" holds only for linear codes, over all codewords.

**Show every step.**
- Number the steps.
- Use a table when there are several cases or repeated operations: XOR per division step, a frame-time breakdown, codeword weights.
- Draw long division, timelines, and figures as ASCII in code blocks.

**Explain why.** Add one line of intuition where a step is not obvious, for example why the exponent is n − 1, why T_c has no δ, or why there are 2^k valid codewords.

**Check.** End a calculation with a quick check where one exists: re-divide to get syndrome 0, compute the same value by a second method, or check that the order of magnitude makes sense.

**Exam aids, where useful:**
- `> 함정:` a likely mistake for this step, such as using 0.75 instead of 0.25, putting SNR_dB into Shannon, or forgetting the PHY header.
- 채점 포인트: what the grader will look for.
- A full-mark answer (`만점 답안`) after each sub-question's solution, written in Korean (한글) even when the question is in English. Answer every part the question asks for, not just the final value: for "what is printed, and explain why", give both the output and the explanation.

## Follow-up questions

- When the user asks a concept question in the middle ("왜 16개야?", "M = 10의 8승이니?"), answer it directly and briefly with the source. Use a small table or a worked example, then return to the format above on the next 풀이 request.
- If an earlier explanation of yours had an error, correct it explicitly at the start of the next answer: state what was wrong and what is right.
