---
name: explain-coding-test
description: Explain a coding-test or algorithm problem (Baekjoon, Programmers, LeetCode, a company test) in Korean - how to approach it, how to tell its type (DP, backtracking, BFS, greedy...) with the thought process behind that call, a solution, and a line-by-line visualization of how arrays and variables change as the code runs. Use when the user asks to explain, solve, or walk through a coding-test problem or its solution (e.g. "이 문제 설명해줘", "풀이 알려줘", "백준 1234 어떻게 풀어").
---

# Explain Coding Test

Teach one coding-test problem so the learner could solve a similar one alone next time. The goal is the reasoning, not just an accepted answer: how to read the problem, why it is this type and not another, and what the code actually does to its data, line by line.

Write in Korean. Always write the solution in Python first, even when the problem page or the user's own code uses another language. Use another language only when the user asks for it, and then still give the Python version unless the user says not to.

## Getting the problem

- If the user gives a link or number (e.g. 백준 1234, 프로그래머스 42627), read the problem page. If it cannot be read, ask the user to paste the statement; do not solve from memory of a problem with that number.
- If the user gives their own code, explain and trace their code first, then point out bugs or a better approach.
- Note the limits (N, values, time, memory) before anything else. They drive the type and complexity decisions below.

## Explanation structure

Use these sections in this order.

### 1. 문제 요약
Restate the problem in two or three plain sentences: input, output, and the one condition that makes it hard. Give the limits in a short list.

### 2. 접근 방법
How to approach the problem before writing code:
- Work a small example by hand (the sample input, or a smaller one). Show what changes at each step.
- Say what the brute-force solution would be and its complexity, then check it against the limits. If it is too slow, say exactly which part repeats work.
- Name the key observation that removes that repeated work. This is the core of the explanation; make it explicit, not implied.

### 3. 유형 판단 기준과 사고 흐름
Explain why this problem is the type it is, as a chain of thought the learner can reuse:
- List the signals in the statement and limits, and what each one suggests. Example: "N ≤ 10 → 모든 경우를 다 봐도 됨 → 완전탐색/백트래킹 후보", "최솟값을 묻고 이전 결과가 다음 결과를 만든다 → DP 후보", "가중치 없는 격자 최단 거리 → BFS".
- Show the decision as a short flow: 신호 → 후보 유형 → 탈락시킨 유형과 이유 → 최종 유형. Always say why at least one tempting alternative was rejected (e.g. "그리디는 반례 [..] 때문에 안 됨").
- For DP, state the state definition, recurrence, base case, and fill order. For backtracking, state the choice at each level and the pruning condition. For graph search, state what a node and an edge are. Apply the same idea to other types: name the pieces that type needs.
- Use the signal table in `references/type-signals.md` as a checklist, but explain only the signals that apply to this problem.

### 4. 풀이 코드
- Give one complete, runnable solution with fast input (`sys.stdin.readline`) where input is large.
- Number the lines (or keep line numbers stable) so the trace in section 5 can refer to them.
- Add short Korean comments only where a line carries an idea from section 2 or 3.
- State the time and space complexity and show why, tied to the limits.
- Right after the code, add a **파이썬 문법·라이브러리 설명** list. Cover each library function or less obvious syntax the code uses, such as `heapq`, `collections.deque`/`Counter`/`defaultdict`, `itertools.permutations`/`combinations`, `bisect`, `functools.lru_cache`, `sys.setrecursionlimit`, list/dict/set comprehensions, `[[0] * m for _ in range(n)]`, unpacking (`a, b = map(int, input().split())`, `*rest`), slicing, `enumerate`, `zip`, `sorted(key=lambda ...)`, and `for ... else`. For each item:
  - Say what it does in one plain sentence, and point to the line that uses it.
  - Show the plain-loop equivalent when the syntax is compact. Example: `dist = [[-1] * m for _ in range(n)]` → "n번 반복하면서 길이 m짜리 -1 리스트를 새로 만들어 붙이는 것과 같음".
  - Give its time complexity when it matters for the solution (e.g. `heappush`/`heappop` O(log N), `deque.popleft` O(1) vs `list.pop(0)` O(N), `x in set` O(1) vs `x in list` O(N)).
  - Warn about the trap it hides, when there is one: `[[0] * m] * n` shares one row across all rows, `heapq` is a min-heap only (push `-x` for a max-heap), `lru_cache` needs hashable arguments, and the default recursion limit is about 1000.
  - Explain each item once per response. Skip basics the code only uses trivially (`print`, `range`, `len`) unless the user asks.
- Run the code on the sample input(s) before presenting it. If it fails or is too slow, fix it first. Never present an untested solution as correct; if you could not run it, say so.

### 5. 코드 실행 시각화
Show how the data changes as the code runs, line by line. This section is required.

1. Pick a small input that exercises the interesting part: the sample input, or a smaller one if the sample is too long to trace. Say which input you use.
2. Get the trace by running the code, not by hand, whenever the solution is Python: use `scripts/trace_solution.py` (see below). It records each executed line with the values of the variables you name. Hand-trace only when the code cannot be run, and say so.
3. Build the visualization from that trace:
   - **Interactive (preferred):** when an inline visualization tool is available, render a step-through widget: the code with the current line highlighted, the arrays/grids/queues/heaps drawn as cells with changed cells marked, scalar variables in a small table, and 이전/다음 buttons plus a step slider. Each step shows a one-line Korean note on what that line just did. Keep loop-heavy traces short by grouping repeated iterations (see below).
   - **Text (fallback, and also when the user asks for text):** a trace table with columns `단계 | 줄 | 코드 | 변화된 값 | 설명`, followed by snapshots of the main array/grid at key moments, drawn in code blocks with the changed cell marked (e.g. `[0, 1, *3*, 0]`).
4. Keep it readable:
   - Show every step for the first one or two loop iterations, then summarize repetitive iterations (e.g. "i = 3~7 반복: dp[i] 계속 갱신") and show the full state again where something meaningful happens (a pruning, a heap pop, a DP cell that takes the other branch, the final answer).
   - Show only the variables that matter for the idea; skip loop-invariant inputs after the first step.
   - The last step must show the final state and the printed answer, and that it matches the expected output.

### 6. 정리
- One or two sentences: the key observation and the type, in words the learner can recall in a test.
- Common mistakes for this problem (off-by-one, recursion limit, visited timing in BFS, `heapq` being a min-heap, integer overflow in other languages...), only those that apply.
- One or two similar problems to practice next, with links. Only recommend problems you are confident exist with that number and title; otherwise give the title and say to search it.

## Tracing script

`scripts/trace_solution.py` runs a Python solution on given stdin and prints a JSON list of steps: `{step, line, code, vars}` for each executed line, where `vars` holds the watched variables after that line runs.

```bash
python3 scripts/trace_solution.py solution.py --input input.txt --watch dp,i,j --max-steps 300
```

- `--watch` names the variables to record (local or global). Use the arrays and counters the explanation talks about.
- `--max-steps` caps the trace; long traces are a sign to pick a smaller input.
- Write the solution and input to a scratch directory, not the user's project, unless the user asks to keep them.
- The script copies values with `copy.deepcopy`, so mutated lists show their state at each step.

## Accuracy

- Check the solution against every sample and at least one edge case you construct (smallest N, all equal values, no answer case) before explaining.
- Every value in the visualization must come from an actual run or a careful hand trace; never invent intermediate values.
- If the type judgement is genuinely ambiguous (e.g. both greedy and DP work), say both work and why you chose one.
