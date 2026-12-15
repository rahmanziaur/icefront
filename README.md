# icefront
Helping participants

## ICEFronT 2026 email assets

Assets for the ICEFronT 2026 "Brief Schedule and Keynotes" merge email.

- `email-brief-schedule-and-keynotes.html` – the email body (open in a browser, select all, copy into the mail-merge draft).
- `images/logos/` – header, partner and ranking logos used by the email.
- `images/speakers/` – keynote speaker photos (square, 240 px), served to the email via `raw.githubusercontent.com`.
- `tools/build_email.py` – regenerates the email from `tools/template.html`:
  `python tools/build_email.py email-brief-schedule-and-keynotes.html tools/template.html`
