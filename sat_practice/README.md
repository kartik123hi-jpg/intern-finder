# Test Day

Test-day simulator. Open `index.html` in any browser (press F11 for full screen). Everything works offline except the
graphing calculator: opening **Calculator** in the Math section loads the Desmos graphing calculator from desmos.com
(docked on the left, with Expand and a drag handle to resize). Offline, a basic calculator is shown instead.
**Reference** opens the reference sheet in a movable window you can keep open while you work.

Flow: sign in → home (click your name to edit your test center, address, date and times) → Check In Now →
9 check-in steps (personal info, device, test overview, testing tools, desk, security pledge, exam download,
device lock, start code) → Reading and Writing Module 1 and 2 (27 questions, 32:00 each) → 10:00 break →
Math Module 1 and 2 (22 questions, 35:00 each) → "Your test is complete, and your answers have been submitted."

- Timers run out and advance automatically, like test day.
- To move on early: on the Check Your Work page, click **Next** 3 times quickly. During the break, click the timer 3 times.
- Scores and answer explanations: Home → Your Tests → **Past** → View Answers.

## Editing
Questions live in `src/data/*.js`, the app in `src/app.html`. Run `python3 build.py` to rebuild `index.html`.

## Desktop app

`desktop/` wraps the same `index.html` in Electron so it opens as its own app
(own window and icon, no browser bar, F11 for full screen).

Build (from `sat_practice/`):

```
python3 build.py                      # also copies index.html into desktop/app/
cd desktop && npm install
npm start                             # run it locally
npx electron-builder --win dir --x64  # Windows app folder -> dist/win-unpacked
makensis installer.nsi                # Windows installer -> dist/Test Day Setup 1.0.0.exe
npx electron-builder --mac dir --arm64 --x64   # Mac .app bundles (unsigned)
```

The Windows installer is unsigned, so the first time Windows may show
"Windows protected your PC": click More info, then Run anyway. It installs for
the current user only (no admin), adds Desktop and Start menu shortcuts, and
can be removed from Settings > Apps.

### Small Windows installer (`Test-Day-Setup.exe`, about 175 KB)

`desktop/installer-lite.nsi` builds a tiny installer that copies `index.html`
to `%LOCALAPPDATA%\Programs\Test Day` and adds Desktop and Start menu
shortcuts that open it in its own window using Edge (or Chrome) app mode.
Rebuild with `python3 build.py` then `makensis desktop/installer-lite.nsi`.
