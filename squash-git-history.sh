#!/usr/bin/env bash
#
# squash-git-history.sh
#
# Shrinks a repository's .git folder so it holds only the current content:
#   1. backs up the existing .git to a .tar.gz next to the repo (unless --no-backup)
#   2. replaces the current branch's history with ONE commit of the current tree
#   3. deletes every other ref (other branches, tags, stash, remote-tracking refs)
#   4. expires the reflog and runs an aggressive gc so old objects are deleted
#   5. optionally archives the slimmed .git (-a) and force-pushes (-p)
#
# Usage:
#   ./squash-git-history.sh [options] [path/to/repo]
#
# Options:
#   -m MSG       commit message for the single commit (default: "Initial commit (history squashed YYYY-MM-DD)")
#   -a           also write a compressed archive of the new, slim .git (<repo>-git-compact-<date>.tar.gz)
#   -p           force-push the squashed branch to 'origin' afterwards (rewrites the remote!)
#   -y           don't ask for confirmation
#   --no-backup  skip the backup of the old .git (not recommended)
#   -h           show this help
#
# Notes:
#   - Uncommitted changes must be committed or stashed first; the script refuses a dirty tree.
#     Untracked and ignored files are left alone and are NOT added.
#   - This rewrites history. Anyone else with a clone must re-clone after a force-push.

set -euo pipefail

MSG=""
ARCHIVE=0
PUSH=0
YES=0
BACKUP=1

die()  { echo "Error: $*" >&2; exit 1; }
info() { echo "==> $*"; }

usage() { sed -n '2,/^$/p' "$0" | sed 's/^# \{0,1\}//'; exit 0; }

# ---- parse options ---------------------------------------------------------
REPO="."
while [[ $# -gt 0 ]]; do
  case "$1" in
    -m) [[ $# -ge 2 ]] || die "-m needs a message"; MSG="$2"; shift 2 ;;
    -a) ARCHIVE=1; shift ;;
    -p) PUSH=1; shift ;;
    -y) YES=1; shift ;;
    --no-backup) BACKUP=0; shift ;;
    -h|--help) usage ;;
    -*) die "unknown option: $1 (try -h)" ;;
    *)  REPO="$1"; shift ;;
  esac
done

command -v git >/dev/null || die "git is not installed"

# ---- checks ----------------------------------------------------------------
cd "$REPO" || die "cannot cd into $REPO"
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || die "$REPO is not inside a git work tree"
TOP="$(git rev-parse --show-toplevel)"
cd "$TOP"

[[ -d .git ]] || die ".git is not a plain directory here (submodule or linked worktree?) - run this in the main repository"

BRANCH="$(git symbolic-ref --quiet --short HEAD)" || die "HEAD is detached - check out a branch first"
git rev-parse --verify --quiet HEAD >/dev/null || die "branch '$BRANCH' has no commits yet"

if ! git diff --quiet || ! git diff --cached --quiet; then
  die "you have uncommitted changes - commit or stash them first"
fi

if [[ "$(git worktree list | wc -l)" -gt 1 ]]; then
  die "this repo has extra linked worktrees - remove them first (git worktree list)"
fi

if [[ $PUSH -eq 1 ]]; then
  git remote get-url origin >/dev/null 2>&1 || die "-p given but there is no 'origin' remote"
fi

NAME="$(basename "$TOP")"
STAMP="$(date +%Y%m%d-%H%M%S)"
PARENT="$(dirname "$TOP")"
[[ -n "$MSG" ]] || MSG="Initial commit (history squashed $(date +%Y-%m-%d))"

COMMITS="$(git rev-list --count HEAD)"
OTHER_REFS="$(git for-each-ref --format='%(refname)' | grep -vx "refs/heads/$BRANCH" || true)"
N_OTHER="$(printf '%s' "$OTHER_REFS" | grep -c . || true)"
SIZE_BEFORE="$(du -sh .git | cut -f1)"

# ---- confirm ---------------------------------------------------------------
echo
echo "Repository : $TOP"
echo "Branch     : $BRANCH ($COMMITS commits -> 1)"
echo "Other refs : $N_OTHER will be deleted (branches, tags, stash, remote-tracking)"
echo ".git size  : $SIZE_BEFORE"
[[ $BACKUP -eq 1 ]] && echo "Backup     : $PARENT/$NAME-git-backup-$STAMP.tar.gz"
[[ $PUSH   -eq 1 ]] && echo "Push       : git push --force origin $BRANCH  (rewrites the remote)"
echo

if [[ $YES -eq 0 ]]; then
  read -r -p "This permanently removes all history. Continue? [y/N] " ans
  [[ "$ans" =~ ^[Yy]$ ]] || { echo "Aborted."; exit 1; }
fi

# ---- 1. backup -------------------------------------------------------------
if [[ $BACKUP -eq 1 ]]; then
  BACKUP_FILE="$PARENT/$NAME-git-backup-$STAMP.tar.gz"
  info "Backing up .git to $BACKUP_FILE"
  tar -czf "$BACKUP_FILE" -C "$TOP" .git
fi

# ---- 2. one commit holding the current tree --------------------------------
info "Creating a single commit from the current tree"
NEW_COMMIT="$(git commit-tree "HEAD^{tree}" -m "$MSG")"
git update-ref "refs/heads/$BRANCH" "$NEW_COMMIT"

# ---- 3. delete all other refs ----------------------------------------------
if [[ -n "$OTHER_REFS" ]]; then
  info "Deleting $N_OTHER other refs"
  while IFS= read -r ref; do
    [[ -n "$ref" ]] && git update-ref -d "$ref"
  done <<< "$OTHER_REFS"
fi
rm -rf .git/refs/original .git/logs/refs/stash 2>/dev/null || true

# ---- 4. drop unreachable objects -------------------------------------------
info "Expiring reflog and garbage-collecting (this can take a while)"
git reflog expire --expire=now --expire-unreachable=now --all
git worktree prune
git gc --prune=now --aggressive --quiet

SIZE_AFTER="$(du -sh .git | cut -f1)"

# ---- 5. optional archive and push ------------------------------------------
if [[ $ARCHIVE -eq 1 ]]; then
  ARCHIVE_FILE="$PARENT/$NAME-git-compact-$STAMP.tar.gz"
  info "Archiving slim .git to $ARCHIVE_FILE"
  tar -czf "$ARCHIVE_FILE" -C "$TOP" .git
fi

if [[ $PUSH -eq 1 ]]; then
  info "Force-pushing $BRANCH to origin"
  git push --force origin "$BRANCH"
  echo "   Collaborators must re-clone (or: git fetch && git reset --hard origin/$BRANCH)."
fi

# ---- summary ---------------------------------------------------------------
echo
info "Done. .git: $SIZE_BEFORE -> $SIZE_AFTER   commits: $COMMITS -> 1"
git log --oneline -n 1
