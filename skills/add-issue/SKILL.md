---
name: add-issue
description: >-
  Draft and open a GitHub issue in the user's Korean issue style: classify it as
  Bug, Feature, or Task, investigate the code for causes and evidence, ask the
  user which items are still unverified, and post only after approval. Use when
  the user invokes /add-issue or asks to write, draft, file, or open an issue
  (e.g. "이슈 올려줘", "이슈 초안 써줘", "이거 이슈로 만들어줘").
---

# Add Issue

Turn the user's short description into a complete issue, written in Korean the way the user writes issues. Investigate first, draft second, post last. Never post without the user's approval of the final text.

## 1. Find the target repository

- Use the git repository of the current working directory unless the user names another one.
- If that repository is a fork with issues disabled, file the issue in its parent: check with `gh api repos/<owner>/<repo> --jq '.fork, .has_issues, .parent.full_name'`.
- If it is still unclear, ask the user which repository to use.

## 2. Investigate before writing

- Read the code involved. Find the actual cause or the actual place a feature would go, and record each finding with its file path and line.
- Record the base commit: the commit of the default branch you read (for a fork, the upstream default branch).
- Note the environment that matters: platform, device, OS version, app version.
- Gather supporting sources such as official documentation, WWDC sessions, or related issues and PRs.
- Keep a separate list of every claim you have not confirmed yet. Section 3 uses it.

## 3. Verify what you can, then ask about the rest

Never decide on your own what is unverified, and never hand the user a check you could have run. The user often has already verified things you could not.

1. Work through the list from section 2 and do every check you can do in this session before asking: reproduce the bug, run the tests and the build, try other OS versions, iPad window modes, and screen sizes on installed simulators or in a browser, and read the paired repository's code and the official documentation. Leave an item open only when you tried and could not check it, or when it cannot be checked from here at all.
2. What remains should be only what needs the user: a real device, a signed-in account, a paid or production service, or a judgment call such as how an animation feels. For each item, say in a few words why you cannot check it and what exactly to do and look for.
3. Ask the user which of those they have already verified, and on which device and OS version. Skip the question when nothing remains.
4. Write the Unverified section with only the items the user confirms are still unverified. Fold what you or the user verified into the relevant section as fact, saying how it was verified.
5. If nothing remains unverified, leave the section out.

## 4. Draft the issue

### Choose the type

| Type | When | Label (use the repository's own names) |
|---|---|---|
| Bug | Something does not behave as intended | e.g. `fix` |
| Feature | A new feature or an improvement to an existing one | e.g. `feat` |
| Task | Refactoring, chore, docs, test, CI | e.g. `chore`, `docs`, `test`, `ci` |

Run `gh label list -R <repo>` and use only labels that exist. Add platform labels (e.g. `iOS`, `Android`, `Web`) when they exist and apply.

Setting labels needs triage or write access. Without it, GitHub drops `--label` on create without an error, and `gh issue edit --add-label` fails. Check `gh api repos/<owner>/<repo> --jq '.permissions.triage or .permissions.push'`. If it is `false`, still choose the labels, but tell the user before posting that a maintainer has to add them.

### Title

A plain Korean sentence that states the symptom or the goal. Do not prefix the title with a type such as `fix(ios):`; the labels carry the type and platform.

- Good: `iPadOS 26 창 모드에서 창 제어 버튼이 홈 웹 헤더 로고를 가림`

### Sections

Use only the sections that have content, in the order below. The `##` headings are in English exactly as listed (`## Background`, not `## 배경`). All body text under them is written in Korean.

Every issue opens with `## TL;DR`. In one to three sentences or bullets, say what is wrong or missing, who or what it affects, and what this issue asks for. A reader who stops there should know whether the issue concerns them. Leave out details that belong in later sections, and do not state an unconfirmed cause as fact.

**Bug**

```
## TL;DR
## Problem                symptom, a line or two of background if needed, screenshots or videos per platform
## Steps to Reproduce     environment (device, OS version), then numbered steps
## Root Cause             links to the code and the evidence
## Proposed Solution
## Impact                 effect on other platforms, web, docs, and deploy order, when it applies
## Unverified             only what section 3 leaves open
## Acceptance Criteria    - [ ] checklist
## References             base commit, related files, related issues and PRs
```

**Feature**

```
## TL;DR
## Background             why it is needed
## Proposal               what and how: AS-IS / TO-BE, an ASCII layout if it helps
## Impact                 when it applies
## Unverified             only what section 3 leaves open
## Acceptance Criteria
## References
```

**Task**

```
## TL;DR
## Background
## Tasks                  - [ ] checklist
## Acceptance Criteria
## References
```

### Writing style

- 합니다체. Short, factual sentences. Keep facts and proposals clearly apart.
- Put code identifiers, file names, and values in backticks. Use a fenced code block when a few lines of code show the problem.
- In Acceptance Criteria, write checkable items, including tests to add and devices or platforms to verify on.
- Attach screenshots and videos with `gh issue create --attach` only when both checks pass: `gh issue create --help | grep -- --attach` finds the flag (gh 2.105 and later), and `gh api repos/<owner>/<repo> --jq .permissions.push` is `true`. Without write access, for example when contributing from a fork, `gh` stops with `attaching files requires write access to the repository` and creates no issue.
  - Copy each file next to the body file under a short ASCII name, since a `#` in the path is read as alt text. Put `![alt text](./file.png)` where it belongs in the body and pass the same `./file.png` to `--attach`; `gh` rewrites the reference to the uploaded asset.
  - Only `gh issue create` has `--attach` (`gh issue edit` and `gh issue comment` do not, as of 2.105.0), so attach everything when creating the issue.
  - In a public repository the attachment is public. Check it for personal data (name, student ID, grades, timetable) before attaching.
  - Otherwise, leave a placeholder such as `<!-- iOS 스크린샷 -->` where it belongs and tell the user to attach it on GitHub after posting.

### Links

Always write references as full links so they work from any repository.

- Commit: `[`a8068dc`](https://github.com/<owner>/<repo>/commit/<full-sha>)`. Never a bare short SHA.
- Code location: a permalink at the base commit, e.g. `[`ProductWebUrls.kt:13`](https://github.com/<owner>/<repo>/blob/<full-sha>/path/to/ProductWebUrls.kt#L13)`. Use `#L10-L20` for a range.
- Issue or PR in the same repository: `#103` is fine. In another repository: a full URL, or `<owner>/<repo>#<n>`.
- Get the full SHA with `git rev-parse <ref>`, and make sure the commit exists on the remote you link to.

## 5. Review and post

1. Show the user the title, labels, target repository, and the full body.
2. Revise until the user approves.
3. Post with the body in a file so formatting survives. Run it from the body file's directory so the body's image references and the `--attach` paths match:
   `gh issue create -R <repo> --title "<title>" --label "<a>,<b>" --body-file ./<body>.md --attach ./<image>.png`
4. Report the issue URL. Check with `gh issue view` that each attached image now points at an uploaded asset (`https://github.com/user-attachments/assets/...`), and remind the user to attach anything left as a placeholder.
