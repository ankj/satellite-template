#!/usr/bin/env bash
# Doorbell de-duplication lock.
#
# An issue created with several labels fires one GitHub "labeled" event per
# label, so several doorbell runs start at once for the same issue. Asking the
# model to "check first" proved unreliable (two replies per issue in testing),
# so the lock is mechanical: each run tries to push a file named after the
# issue's current turn to the branch claude/doorbell-locks. Git refuses the
# second non-fast-forward push, so exactly one run wins.
#
# Usage: scripts/doorbell-lock.sh <issue-number> <comment-count>
#   comment-count = the issue's number of comments right now. A new comment
#   (a new turn) gives a new key; runs racing on the same turn share a key.
# Exit 0: this run holds the lock and should act.
# Exit 1: another run already holds it; stop without changes.
# Exit 2: git error; stop without changes (the reconciler will catch up).
set -u
issue="${1:?issue number}"
count="${2:?comment count}"
repo="$(basename "$(git rev-parse --show-toplevel)")"
key="${repo}-${issue}-c${count}"
branch="claude/doorbell-locks"

for _ in 1 2 3 4 5; do
  if ! git fetch -q origin "$branch" 2>/dev/null; then
    echo "lock: cannot fetch $branch" >&2
    exit 2
  fi
  base="$(git rev-parse FETCH_HEAD)"
  if git cat-file -e "$base:$key" 2>/dev/null; then
    echo "lock: $key already taken"
    exit 1
  fi
  # Build a commit that adds the key file, without touching the working tree.
  idx="$(mktemp -u)"
  GIT_INDEX_FILE="$idx" git read-tree "$base"
  blob="$(printf '%s %s\n' "$(date -u +%FT%TZ)" "$RANDOM$RANDOM" | git hash-object -w --stdin)"
  GIT_INDEX_FILE="$idx" git update-index --add --cacheinfo 100644 "$blob" "$key"
  tree="$(GIT_INDEX_FILE="$idx" git write-tree)"
  rm -f "$idx"
  commit="$(git -c user.email=noreply@anthropic.com -c user.name=Claude \
    commit-tree "$tree" -p "$base" -m "doorbell lock $key")"
  if git push -q origin "$commit:refs/heads/$branch" 2>/dev/null; then
    echo "lock: acquired $key"
    exit 0
  fi
  sleep $((RANDOM % 3 + 1))
done
echo "lock: gave up after 5 attempts" >&2
exit 2
