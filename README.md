# Casebook 10 — native offline iPhone build kit

This project contains the complete web app in Web.zip (260 cases). It is a **source project**, not an already compiled or signed IPA. It is designed to run the entire game from bundled files in WKWebView with no website, network, browser service worker, or offline-download step. Progress is mirrored to native UserDefaults using a WKWebView script bridge.

## Option A: Xcode (Mac)
1. Extract this build kit. Open Terminal in its directory; run `bash prepare-web.sh`.
2. Open Casebook.xcodeproj in Xcode. Choose the Casebook scheme and your iPhone.
3. Select the target's Signing & Capabilities tab, choose your own team, and if needed change the bundle identifier to a unique ID.
4. Build and run on your iPhone. Xcode handles signing if correctly configured.
5. Check the library in Airplane Mode. Open a case, make a placement, quit the app, reopen and confirm it is saved.

## Option B: unsigned IPA via GitHub Actions (Windows or Mac)
1. Create a **private** empty GitHub repository (the project contains your personal puzzle collection). Extract the build kit and push the entire extracted directory, including hidden .github, using Git. Web.zip is the bundled web files and must be included.
2. In GitHub, Actions → Build Casebook offline IPA → Run workflow, or push to main.
3. In the successful run's Artifacts section, download Casebook-v10-unsigned, extract the artifact ZIP and find Casebook-v10-unsigned.ipa.
4. The IPA is **unsigned**. An appropriate iOS signing and provisioning process is required before it can be installed. A third-party signing service may support re-signing uploaded apps; confirm its requirements. Do not try to install an unsigned IPA directly.

On macOS, `bash build-ipa.sh` produces the same unsigned IPA locally.

## Move progress from your old web app
In the old app, open Backup / repair and choose Show backup text or Download progress backup. Store that backup separately. In the native app use Backup progress → paste the text or select the JSON file → Restore backup. Do not delete the original app until you have confirmed your saved cases appear.

The native wrapper and GitHub Actions build recipe have not been compiled or tested on a physical iPhone in this Linux environment. All artwork is local and no analytics or web requests are intentionally made by the wrapper.
