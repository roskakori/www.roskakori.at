#!/bin/sh
set -ex
uv run build_to_tmp
printf '%s\n' 'Upload /tmp/roskakori.at/ to the web server manually.'
