#!/usr/bin/env bash
# Installs reddit-reader (https://github.com/aebrer/reddit-reader, MIT) at the reviewed commit.
# Do not change the commit without reviewing the new code first.
set -euo pipefail

REPO="https://github.com/aebrer/reddit-reader"
COMMIT="271feef"
DEST="${HOME}/tools/reddit-reader"

if [ -d "${DEST}/.git" ]; then
  echo "reddit-reader already present in ${DEST}"
else
  mkdir -p "$(dirname "${DEST}")"
  git clone "${REPO}" "${DEST}"
fi

git -C "${DEST}" fetch --quiet origin
git -C "${DEST}" checkout --quiet "${COMMIT}"

python3 -m venv "${DEST}/.venv"
"${DEST}/.venv/bin/python" -m pip install --quiet -r "${DEST}/requirements.txt"

echo "Checking it can read Reddit..."
if "${DEST}/.venv/bin/python" "${DEST}/scripts/read_subreddit.py" AskReddit --sort new --limit 1 >/dev/null; then
  echo "reddit-reader is ready (commit ${COMMIT})."
else
  echo "Installed, but reading Reddit failed. The agent will fall back to copy-paste." >&2
fi
