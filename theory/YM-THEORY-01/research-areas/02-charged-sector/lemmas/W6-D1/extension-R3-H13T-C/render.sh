#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p pdf
python3 render.py
