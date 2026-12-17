#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
bash prepare-web.sh
xcodebuild -project Casebook.xcodeproj -scheme Casebook -configuration Release -destination 'generic/platform=iOS' -derivedDataPath build CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO build
mkdir -p dist/Payload
rm -rf dist/Payload/Casebook.app
cp -R build/Build/Products/Release-iphoneos/Casebook.app dist/Payload/
test -f dist/Payload/Casebook.app/Web/index.html
test -f dist/Payload/Casebook.app/Web/originals/cases.js
(cd dist && rm -f Casebook-v10-unsigned.ipa && zip -qr Casebook-v10-unsigned.ipa Payload)
echo "Unsigned IPA: dist/Casebook-v10-unsigned.ipa — must be signed before installing."
