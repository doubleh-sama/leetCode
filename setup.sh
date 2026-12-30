#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$0")"
case "$(uname -s)" in
    MINGW*|MSYS*|UCRT*) exec ./lc.cmd setup ;;
esac
exec python3 -I lc.py setup
