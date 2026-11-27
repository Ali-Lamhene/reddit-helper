#!/usr/bin/env bash
# Installs reddit-reader (https://github.com/aebrer/reddit-reader, MIT) at the reviewed commit.
# Do not change the commit without reviewing the new code first.
# Works on Linux, macOS and Windows (Git Bash, which Claude Code uses on Windows).
#
# Exit codes: 0 ready, 2 git missing, 3 Python 3.10+ missing, 4 install failed, 5 installed but Reddit unreadable.
set -uo pipefail

REPO="https://github.com/aebrer/reddit-reader"
COMMIT="271feef"
DEST="${HOME}/tools/reddit-reader"

case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) OS="windows"; VENV_PY="${DEST}/.venv/Scripts/python.exe" ;;
  Darwin*)              OS="macos";   VENV_PY="${DEST}/.venv/bin/python" ;;
  *)                    OS="linux";   VENV_PY="${DEST}/.venv/bin/python" ;;
esac
echo "System: ${OS}"

if ! command -v git >/dev/null 2>&1; then
  echo "MISSING: git" >&2
  exit 2
fi

# Find a Python 3.10 or newer.
PY=""
for candidate in python3 python "py -3"; do
  if $candidate -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' >/dev/null 2>&1; then
    PY="$candidate"
    break
  fi
done
if [ -z "${PY}" ]; then
  echo "MISSING: Python 3.10 or newer" >&2
  exit 3
fi
echo "Python: $($PY --version 2>&1)"

if [ -d "${DEST}/.git" ]; then
  echo "reddit-reader already present in ${DEST}"
else
  mkdir -p "$(dirname "${DEST}")" && git clone --quiet "${REPO}" "${DEST}" || { echo "FAILED: clone" >&2; exit 4; }
fi

git -C "${DEST}" fetch --quiet origin && git -C "${DEST}" checkout --quiet "${COMMIT}" || { echo "FAILED: checkout ${COMMIT}" >&2; exit 4; }

if [ ! -x "${VENV_PY}" ]; then
  $PY -m venv "${DEST}/.venv" || { echo "FAILED: venv (on Debian/Ubuntu, install python3-venv)" >&2; exit 4; }
fi
"${VENV_PY}" -m pip install --quiet -r "${DEST}/requirements.txt" || { echo "FAILED: pip install" >&2; exit 4; }

echo "Interpreter: ${VENV_PY}"
echo "Checking it can read Reddit..."
if "${VENV_PY}" "${DEST}/scripts/read_subreddit.py" AskReddit --sort new --limit 1 >/dev/null; then
  echo "READY: reddit-reader (commit ${COMMIT})"
else
  echo "Installed, but reading Reddit failed. The agent will fall back to copy-paste." >&2
  exit 5
fi
