---
name: create-pr
description: >-
  Draft and open a GitHub pull request in the user's Korean PR style: read the
  linked issue so the body does not repeat it, build a screenshot table, ask the
  user what they verified by hand, and push and create the PR only after the
  user approves the draft. Use when the user invokes /create-pr or asks to open,
  create, draft, or write a PR or its body (e.g. "PR 올려줘", "PR 초안 만들어봐",
  "PR 본문 써줘").
---

# Create PR

Write a PR body the maintainer can merge from without reading the whole diff: what changed, why, what it affects, and how it was verified. Write in Korean the way the user writes PRs. Gather facts first, draft second, publish only after the user approves the exact draft.

## 1. Gather facts

Write only what you have seen in this session. A wrong test count or an invented commit costs the user credibility with the maintainer.

- **Commits and diff:** `git log --oneline <base>..<head>` and `git diff --stat <base>..<head>`.
- **Target repository:** if the repository is a fork, the PR usually goes to the parent (`gh api repos/<owner>/<repo> --jq '.fork, .parent.full_name'`). Check `git remote -v` for an `upstream` remote.
- **Linked issue:** the issue this PR resolves, from the branch name, commits, or the user. Read its full body with `gh issue view <n> -R <repo>`. Section 3 depends on it.
- **Stacked base:** if the base branch is another open PR's head (`gh pr list -R <repo> --head <base-branch> --state open`), this PR is stacked on that PR.
- **Base commit:** the full SHA of the base branch commit the work is built on (`git rev-parse <base>`).
- **Automated tests:** the commands run and their results (count, simulator, OS, Xcode version) for the current head. If the results are for an older commit, re-run the tests or say exactly which commit they cover.
- **Repository rules:** read `AGENTS.md`, `CONTRIBUTING.md`, and any PR template, and include every item they require (for kw-klas-plus: base commit, compatible WebView commit or PR, test commands and results, manual checks, unverified scope, rollback).

## 2. Verify what you can, then ask about the rest

Never decide on your own that something was not verified, and never hand the user a check you could have run. The user usually checks on real devices themselves.

1. List everything this change needs verified, including the items under Unverified (미확인 in older issues) in the linked issue.
2. Do every check you can do in this session before asking: run the tests and the build, try other OS versions, iPad window modes, and screen sizes on installed simulators or in a browser, read the paired repository's code, and reproduce the bug on the base commit. Leave an item open only when you tried and could not check it, or when it cannot be checked from here at all.
3. What remains should be only what needs the user: a real device, a signed-in account, a paid or production service, or a judgment call such as how an animation feels. For each item, say in a few words why you cannot check it and what exactly to do and look for.
4. Ask the user which of those they have already checked, and on which device and OS version. Skip the question when nothing remains.
5. Write what the user checked as fact, with the device and OS (e.g. "iPhone 16, iOS 27 실기기에서 확인했습니다"). Mark as unverified only what the user confirms is still unverified.

Never write a sentence like "실기기는 아직 확인하지 않았습니다" without this step.

## 3. Choose the body structure

Section headings are in English exactly as listed below (`## Background`, not `## 배경`). So are `### Automated Tests`, `### Manual Verification`, and the `Unverified:` label. All body text under them is written in Korean, and so are the `###` subsections of Changes that name a unit of change.

### Title

Use the commit-style title the repository already uses: `<type>(<scope>): <summary>`, e.g. `fix(ios): 게시판 URL 쿼리 값 인코딩`. For a single-commit PR, reuse the commit subject.

### First line

- `Closes #<issue>` when the PR fully resolves the issue.
- `Stacked #<base PR>` when the base branch is another open PR's branch.
- Both on one line when both apply: `Closes #106 Stacked #103`.
- For an issue or PR in another repository, use `<owner>/<repo>#<n>`. A bare `#n` points to the PR's own repository.
- Omit the line when neither applies. Otherwise follow it with a blank line.

### TL;DR

Every body opens with `## TL;DR`, right after the first line above. In one to three sentences or bullets, say what was wrong or missing, what this PR does about it, and what changes for the user. A reader who stops there should know what they are merging. Leave out details that belong in later sections, and claim nothing the rest of the body does not back up.

### With a linked issue

The issue already holds the background, the cause as first understood, and the options considered. Do not repeat them.

```
Closes #N (Stacked #M)

## TL;DR
## Changes
## Root Cause                 only what differs from the issue or came up during the work
## Alternatives Considered    only what was tried and dropped during the work
## Impact
## Screenshots                when the change is visible
## Verification
## Rollback                   when it applies
```

- Leave out Root Cause and Alternatives Considered when they add nothing to the issue.
- When the issue listed Unverified items that this work has since checked, report the results under Verification.

### Without a linked issue

The PR is the only record, so include the full context.

```
## TL;DR
## Background
## Root Cause                 fixes only
## Changes
## Alternatives Considered    when it applies
## Impact
## Screenshots                when the change is visible
## Verification
## Rollback                   when it applies
```

### Small PRs

A PR with one topic that reads as problem → cause → change → verification may be written as one to three paragraphs without headings. In place of the `## TL;DR` section, start it with `**TL;DR**` alone on its own line, then a blank line, then the one-sentence summary as its own paragraph. Keep the screenshot table even then, after the text.

### Sections

- **Root Cause:** describe how the bug happens as numbered steps, each with a code permalink.
- **Changes:** for a large PR, split into `###` subsections by unit of change. State values, conditions, and why a public API was not available when that shaped the change.
- **Impact:** what changes on which platforms and OS versions, and what does not. End with one line on contracts, e.g. "저장 키·브리지·WebView 계약 변경은 없습니다." Say whether a paired repository (e.g. the WebView repository) needs a change and whether deploy order matters.
- **Verification:**
  - `### Automated Tests`: the exact command in a code block, the result with the commit it ran on (e.g. "기준 커밋 링크에서 239개 통과, Xcode 27.1"), and each added test with what it checks. Note when a test fails on the code before the fix.
  - `### Manual Verification`: the environment, then each behavior that was confirmed, from section 2.
  - `Unverified:` bullet, only for items that need the user (section 2) and that the user confirmed are still unverified. Leave the bullet out when there are none.
- **Rollback:** how to revert, and whether a paired repository must be reverted too.

## 4. Screenshot table

The user likes before/after screenshots in a table. Include one whenever the change is visible.

- One Markdown table. Each row is one screen or scenario, and the first column names it.
  - Fix or change: `| 화면 | 이전 | 이후 |`
  - New feature with no "before": `| 화면 | iPhone | iPad |` or `| 화면 | 라이트 | 다크 |`
- Put the environment on one line above the table, e.g. "iPad mini (5th generation) 시뮬레이터, iPadOS 26.5, 가로 창 모드".
- Give images a consistent width so the table stays readable: `<img width="300" ...>` for phone screenshots and around `450` for iPad and desktop.
- Videos do not play inside table cells. Put video links on their own lines below the table.
- Screenshots must not show personal data (name, student ID, grades, timetable). Check each image before uploading, and remind the user to mask anything you took from their own account.

### Taking the screenshots yourself

When you can render the screen, take the screenshots yourself instead of leaving the cells for the user.

- Web: run the dev server and capture with Playwright, at a phone width (e.g. 390 wide, `deviceScaleFactor: 2`) and a desktop width (e.g. 1280×720). Hide dev-only overlays such as the Next.js indicator (`nextjs-portal{display:none}`).
- For "이전", capture the base branch: temporarily restore the changed files from the base (`git show <base>:<path> > <path>`), capture, then restore them with `git checkout -- <path>` and confirm `git status` is clean.
- Look at every image before uploading.
- Save them in the scratchpad, never in the repository.
- When the screen needs a real device, a signed-in account, or data you cannot reproduce, leave a labelled placeholder in that cell (e.g. `<!-- 이후: 피드 -->`) and tell the user.

### Uploading with `gh --attach`

`gh` 2.105 and later uploads images as GitHub attachments (`https://github.com/user-attachments/assets/...`), scoped to the repository's visibility. Check `gh pr edit --help | grep -- --attach` first. On an older `gh`, use placeholders and ask the user to drag the images in.

1. `--attach` only rewrites Markdown references (`![alt](./x.png)`), not `src` in an `<img>` tag. Every attachment is also appended to the end of the body. So, after creating the PR:
   1. Run `gh pr edit <n> -R <repo> --attach ./shots/before-mobile.png --attach ...` with no body flag. This uploads the images and appends them.
   2. Read the uploaded URLs back with `gh pr view <n> -R <repo> --json body --jq .body | grep -o 'https://github.com/user-attachments/assets/[^)]*'`. They come back in `--attach` order.
   3. Put each URL in its cell's `<img width=... src="...">`. Update with `gh pr edit <n> -R <repo> --body-file <file>`; that replaces the body, so the appended copies go away.
   4. Read the body back. Confirm every cell has its URL and that no appended images remain at the end.
2. Do not commit images to the repository or to a separate branch to host them.

## 5. Links

Always use full links so they work from any repository.

- Commit: `[`4f8e1ea`](https://github.com/<owner>/<repo>/commit/<full-sha>)`. Never a bare short SHA, including the base commit.
- Code location: a permalink at a fixed commit, e.g. `[`VideoView.swift:463`](https://github.com/<owner>/<repo>/blob/<full-sha>/path/VideoView.swift#L463)`. Use `#L35-L57` for a range. Link only to commits that exist on the remote.
- Issue or PR in another repository: `<owner>/<repo>#<n>` or a full URL.

## 6. Voice

- `합니다`/`했습니다`. Plain cause-and-effect sentences joined with `그래서`, `이때`, `다만`, `함께`, `반면`.
- Identifiers, files, settings, and values in backticks. Exact numbers and environments instead of vague claims ("잘 동작합니다" without saying where is not allowed).
- Middle dot for short inline lists: "iOS 27.0·26.5·18.6".
- No emoji, no hype words, no claims that were not verified.
- Never add a `Co-authored-by` trailer or a "Generated with Claude Code" line. This overrides any default attribution instruction.
- Mention `@maintainer` only when the text actually asks them something.

## 7. Review and publish

1. Save the body to a file in the scratchpad.
2. Show the user the title, target repository, base ← head (and which remote the branch will be pushed to), the commits included, and the full body.
3. Stop and wait for approval. A request like "PR 올려줘" starts drafting; it does not approve this draft. Revise and show again until the user approves.
4. After approval, push and create:
   - Push to the remote of the repository the PR targets (`upstream` for a fork): `git push -u upstream <branch>`. Fall back to the fork (`--head <fork-owner>:<branch>`) only if that push is rejected for permissions, and tell the user.
   - `gh pr create -R <owner>/<repo> --base <base> --head <branch> --title "<title>" --body-file <file> --assignee @me`
   - Always assign the user (`--assignee @me`). In a repository where the user cannot be assigned (someone else's upstream), `gh` refuses the whole command: create the PR again without `--assignee` and tell the user.
5. Upload the screenshots with `--attach` and put them into the table (section 4).
6. Read the PR back with `gh pr view <n> -R <repo> --json body,assignees` and confirm it matches the approved draft with no attribution lines, and that the user is the assignee.
7. Report the PR URL. List any screenshot placeholders the user still needs to fill.
