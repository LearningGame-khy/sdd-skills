#!/bin/sh
# Worktrees for SDD work (conventions §1): one feature or change = one worktree = one branch.
#
# Usage:
#   worktree.sh create <name>   create <repo>/.worktrees/<name> on a new branch sdd/<name>
#                               from the base branch, and print its path
#   worktree.sh check <name>    exit 0 if the current checkout is the worktree for sdd/<name>;
#                               otherwise print where that worktree is (exit 1) or that it
#                               does not exist (exit 2)
#   worktree.sh base            print the base branch and the merge-base with HEAD
#
# The base branch is $SDD_BASE_BRANCH, else origin/HEAD, else main, else master.
# Exit code 3 from create means git could not write (for example a read-only .git in an agent
# sandbox); the printed command must then be run by the user.
set -eu

die() { echo "$*" >&2; exit 2; }

git rev-parse --git-dir >/dev/null 2>&1 || die "NOT-RUN worktree: not a git repository"

base_branch() {
  if [ -n "${SDD_BASE_BRANCH:-}" ]; then echo "$SDD_BASE_BRANCH"; return; fi
  b=$(git symbolic-ref --quiet --short refs/remotes/origin/HEAD 2>/dev/null || true)
  if [ -n "$b" ]; then echo "$b"; return; fi
  for b in main master; do
    if git rev-parse --verify --quiet "$b" >/dev/null; then echo "$b"; return; fi
  done
  die "NOT-RUN worktree: no base branch found (set SDD_BASE_BRANCH)"
}

# The main checkout, even when called from inside another worktree.
main_root() {
  common=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null || git rev-parse --git-common-dir)
  case "$common" in
    /*) ;;
    *) common="$(pwd)/$common" ;;
  esac
  dirname "$common"
}

worktree_for_branch() {
  git worktree list --porcelain | awk -v want="branch refs/heads/$1" '
    /^worktree / { path = substr($0, 10) }
    $0 == want    { print path; exit }'
}

cmd="${1:-}"
case "$cmd" in
  create)
    name="${2:-}"
    [ -n "$name" ] || die "usage: worktree.sh create <name>"
    root=$(main_root)
    path="$root/.worktrees/$name"
    branch="sdd/$name"
    existing=$(worktree_for_branch "$branch")
    if [ -n "$existing" ]; then
      echo "EXISTS $existing $branch"
      exit 0
    fi
    base=$(base_branch)
    if ! git -C "$root" check-ignore -q ".worktrees/$name" 2>/dev/null; then
      echo "NOTE .worktrees/ is not ignored by git; ask the user before adding '.worktrees/' to .gitignore"
    fi
    if git -C "$root" worktree add "$path" -b "$branch" "$base" >/dev/null 2>&1; then
      echo "CREATED $path $branch $base"
    else
      echo "RUN git -C \"$root\" worktree add \"$path\" -b \"$branch\" \"$base\""
      exit 3
    fi
    ;;
  check)
    name="${2:-}"
    [ -n "$name" ] || die "usage: worktree.sh check <name>"
    current=$(git rev-parse --abbrev-ref HEAD)
    if [ "$current" = "sdd/$name" ]; then
      echo "OK $(git rev-parse --show-toplevel) sdd/$name"
      exit 0
    fi
    existing=$(worktree_for_branch "sdd/$name")
    if [ -n "$existing" ]; then
      echo "ELSEWHERE $existing (current branch: $current)"
      exit 1
    fi
    echo "MISSING no worktree for sdd/$name (current branch: $current)"
    exit 2
    ;;
  base)
    base=$(base_branch)
    echo "BASE $base $(git merge-base HEAD "$base")"
    ;;
  *)
    die "usage: worktree.sh create <name> | check <name> | base"
    ;;
esac
