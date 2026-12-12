#!/usr/bin/env bash
# bitzzdev push script.
#
# Ensures every push uses the bitzzdev identity (bitzzdev@gmail.com) and
# targets github.com/bitzzdev/<repo> as the primary remote. GitLab
# (gitlab.com/bitzzdev/<repo>) is updated by CI/CD using the GITLAB_TOKEN
# secret stored in the GitHub repository bitzzzdev/<repo>, never by local
# git push.
#
# Branch lifecycle: dev -> pre-prod -> prod
#   - All work lands on dev first.
#   - CI runs on dev. When dev CI passes, the change is auto-promoted to
#     pre-prod on all remotes.
#   - Promotion pre-prod -> prod requires explicit human verification.
#
# Usage:
#   ./bitzzdev/push.sh [REMOTE]           # default remote: origin
#   ./bitzzdev/push.sh --repo OWNER/REPO  # explicit repository
set -euo pipefail

REMOTE="${1:-origin}"
REPO="${DEVSK_REPO:-}"

if [[ "$1" == "--repo" ]]; then
    REPO="$2"
    shift 2
    REMOTE="${1:-origin}"
fi

# ---- Identity: commits use bitzzdev@gmail.com ---------------------------
git config user.name  "bitzzdev"
git config user.email "bitzzdev@gmail.com"

# ---- Resolve the repository slug ---------------------------------------
if [[ -z "$REPO" ]]; then
    REPO="$(git remote get-url --push "$REMOTE" 2>/dev/null \
          | sed -n 's#.*[:/]\([^/]*\)/#\1#p; s#\.git$##p' | head -1)"
fi
if [[ -z "$REPO" || "$REPO" != */* ]]; then
    echo "error: could not determine repository slug (expected OWNER/REPO)" >&2
    exit 2
fi

OWNER="${REPO%%/*}"
NAME="${REPO#*/}"

echo "Repository: $REPO"
echo "Primary remote ($REMOTE): $REMOTE  (push to github.com/$REPO)"
echo "Identity: bitzzdev <bitzzdev@gmail.com>"
echo "GitLab mirror (gitlab.com/bitzzdev/$NAME): updated by CI/CD via GITLAB_TOKEN"
echo "Branch lifecycle: dev -> pre-prod -> prod"
echo

# ---- Verify the working branch is dev -----------------------------------
CURRENT="$(git rev-parse --abbrev-ref HEAD)"
if [[ "$CURRENT" != "dev" ]]; then
    echo "error: must be on branch dev to push (currently on $CURRENT)" >&2
    echo "Switch to dev first: git checkout dev" >&2
    exit 3
fi

# ---- Push dev to the primary GitHub remote ------------------------------
echo "Pushing dev to $REMOTE..."
git push "$REMOTE" dev:dev

echo "dev pushed to $REMOTE. Watch CI on dev before promoting to pre-prod."
echo "When dev CI passes, run: ./bitzzdev/promote.sh --to pre-prod"
echo "Promotion pre-prod -> prod requires human verification."
