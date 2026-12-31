#!/usr/bin/env bash
# Deploys frontend/ to Fly.io on one Machine (spec 050). Extra arguments go to `fly deploy`.
# Public build values are in fly.toml; frontend/.env.fly.local (NAME=value lines) can override them. Server secrets go in with `fly secrets`.
set -euo pipefail
cd "$(dirname "$0")/../frontend"

# The public values are in fly.toml's [build.args]; frontend/.env.fly.local, if present, overrides them.
values=.env.fly.local

fly=$(command -v fly || command -v flyctl || echo "$HOME/.fly/bin/flyctl.exe")
args=()
[ -f "$values" ] && while IFS= read -r line || [ -n "$line" ]; do
  line=${line%$'\r'}
  case $line in
    '' | '#'*) ;;
    NEXT_PUBLIC_*=* | WAITLIST_ONLY=*) args+=(--build-arg "$line") ;;
    # Build arguments are readable in the image history, so a secret here would leak.
    *) echo "frontend/$values may only hold NEXT_PUBLIC_* and WAITLIST_ONLY. Found: ${line%%=*}" >&2; exit 1 ;;
  esac
done < "$values"

exec "$fly" deploy --remote-only --ha=false "${args[@]}" "$@"
