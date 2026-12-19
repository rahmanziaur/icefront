# icefront
Helping participants

## ICEFronT 2026 email assets

Assets for the ICEFronT 2026 "Brief Schedule and Keynotes" merge email.

- `email-brief-schedule-and-keynotes.html` – the email body (open in a browser, select all, copy into the mail-merge draft).
- `email-keynote-speakers.html` – version for keynote speakers (merge columns: Title, Full Name, Recipient).
- `email-presentation-pdf.html` – asks registered authors to email their presentation PDF to their session's Chair, Moderator and Volunteer (built by `tools/build_presenter_email.py`).
- `email-speaker-sessions.html` – final session details and meeting link for each keynote/plenary speaker (built by `tools/build_speaker_session_email.py`).
- `email-keynote-organisers.html` – briefing for keynote Session Chairs, Moderators and Volunteers (built by `tools/build_organiser_email.py`; merge sheet kept offline as it holds contact details).
- `images/logos/` – header, partner and ranking logos used by the email.
- `images/speakers/` – keynote speaker photos (square, 240 px), served to the email via `raw.githubusercontent.com`.
- `tools/build_email.py` – regenerates the email from `tools/template.html`:
  `python tools/build_email.py email-brief-schedule-and-keynotes.html tools/template.html`
  (add `keynote` as a third argument to build `email-keynote-speakers.html`)
