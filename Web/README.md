# Casebook 10 — Offline Detective

This update adds **100 original, English-language logic cases**, for a total of 260 cases (existing Volumes 1–2, plus 20 each in Volumes 3–7).

- Volume 3: Around the World
- Volume 4: Crimes Through History
- Volume 5: Secrets of East Asia
- Volume 6: Mysteries of New York
- Volume 7: Murder on the Night Train (original fictional railway investigations)

For the new volumes, every puzzle has a unique mathematically verified solution, six marked rooms, a map legend, original illustrated station symbols and character portraits, selectable witnesses, automatic row/column crosses, notes, undo, clue-compatible highlights, a local constraint-based solver, a next-step tool and a culprit confirmation. Difficulty labels are guided by board size (5×5 through 8×8) rather than human playtests. The original cases use their existing gameplay and solver coverage; not all of the old 160 are digitized.

## Update your existing Netlify website
1. Keep the current website address to retain existing progress when possible. First, in the old site use Backup / repair to save a JSON/text backup if you can access your current progress. Do not delete the old iOS icon until you have a backup.
2. Unzip this package and deploy its **contents** as the new root of the existing Netlify site (not a new site).
3. Visit https://graceful-cuchufli-b829b2.netlify.app/launch-94.html in Safari while connected. The library should show v10 and 260 cases.
4. Select **Manage offline download** → **Download all cases**. Keep the page open until the completion message. The bundle is roughly 53 MB unpacked. Interrupted downloads can resume.
5. To test, use Airplane Mode and revisit the library and cases. If using Add to Home Screen, open the new Home Screen app while online and download inside that app because its storage can differ from Safari's. If it opens blank, keep using Safari and consider the native build option. Do not delete old progress first.
6. If necessary, Backup / repair supports JSON backup and restore. Cache resets never deliberately delete saved progress, but iOS may independently purge website storage.

All 260 cases and their assets are included in the optional offline cache. The service worker installs a small core, downloads the rest only upon request, never triggers automatic page reloads, and uses the existing start URL as a compatibility entry. The cache can be removed by iOS; a native bundled app is the more robust choice for permanent offline access.

## Native iPhone build
The separate Casebook-v10-iOS-Build-Kit.zip contains an Xcode project, bundled website ZIP and GitHub Actions workflow to compile an unsigned IPA. It still requires compilation on macOS and signing/provisioning before installation.

## Validation and limitations
- New puzzles independently checked by Python generation and JavaScript constraint solver; unique solution and culprit verification for all 100.
- Existing puzzle content and progress keys kept; the new original cases use separate keys.
- All image assets local. Browser storage may be different between Safari and a Home Screen app.
- The new maps are original schematic floor-plan illustrations and portraits with reusable icon styles, not copies of the original Murdoku art.
- Node DOM-logic simulation: volume filters, portraits, candidate highlighting, notes, automatic crosses, undo, solver and progress reload passed. Service-worker simulation: core installation, interrupted-download recovery, full 2,809-file cache and offline requests for both legacy and original cases passed.
- A real graphical browser could not be launched in this environment; physical iPhone, Netlify deployment and Xcode compilation were not verified.
