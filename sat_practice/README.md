# Test Day

Offline test-day simulator. Open `index.html` in any browser (press F11 for full screen). It makes no network requests.

Flow: sign in → home (click your name to edit your test center, address, date and times) → Check In Now →
9 check-in steps (personal info, device, test overview, testing tools, desk, security pledge, exam download,
device lock, start code) → Reading and Writing Module 1 and 2 (27 questions, 32:00 each) → 10:00 break →
Math Module 1 and 2 (22 questions, 35:00 each) → "Your test is complete, and your answers have been submitted."

- Timers run out and advance automatically, like test day.
- To move on early: on the Check Your Work page, click **Next** 3 times quickly. During the break, click the timer 3 times.
- Scores and answer explanations: Home → Your Tests → **Past** → View Answers.

## Editing
Questions live in `src/data/*.js`, the app in `src/app.html`. Run `python3 build.py` to rebuild `index.html`.
