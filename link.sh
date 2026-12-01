#!/bin/zsh
# Link every skill in this repo into ~/.agents/skills, then link that into
# ~/.claude/skills so Claude Code sees it too (run once per machine, and again
# after adding a skill).
set -e
REPO="${0:A:h}"
AGENTS="$HOME/.agents/skills"
CLAUDE="$HOME/.claude/skills"
mkdir -p "$AGENTS" "$CLAUDE"

# link <source> <target>: create or refresh a symlink; never replace a real file.
link() {
  if [[ -L "$2" ]]; then
    ln -sfn "$1" "$2"
  elif [[ -e "$2" ]]; then
    echo "skip: $2 exists and is not a symlink" >&2
    return 1
  else
    ln -s "$1" "$2"
  fi
}

for dir in "$REPO"/skills/*(/); do
  name="${dir:t}"
  link "$dir" "$AGENTS/$name" || continue
  link "$AGENTS/$name" "$CLAUDE/$name" || continue
  echo "linked $name"
done
