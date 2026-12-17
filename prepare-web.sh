#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p Casebook/Web
unzip -oq Web.zip -d Casebook/Web
test -f Casebook/Web/index.html
test -f Casebook/Web/originals/cases.js
