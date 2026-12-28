#!/bin/sh
# Starts the game from its own folder, wherever that folder is.
cd "$(dirname "$(readlink -f "$0")")" || exit 1
exec ./flightsim.x86_64 "$@"
