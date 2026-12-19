"""Registered authors: email your presentation PDF to your session's Chair, Moderator and Volunteer.

usage: python tools/build_presenter_email.py OUT.html tools/template.html
Merge columns: ID, PTitle, Fname, Lname, Sequence, Recipient, Affiliation, Session, SessionTitle, Date, Time,
Room, Mode, Chair, Moderator, Volunteer, SendTo
"""
import sys, html, re
from urllib.parse import quote, unquote
from build_organiser_email import M, GOLD, INK, CONTACT, section_bar, row, directions


def team_mailto():
    subject = "ICEFronT 2026 - {{Session}} - Paper ID {{ID}} - Presentation PDF"
    body = ("Dear Session Chair, Moderator and Volunteer,\n\nPlease find attached the presentation (PDF) for my paper.\n\n"
            "Paper ID: {{ID}}\nTitle: {{PTitle}}\nSession: {{Session}}, {{Date}}, {{Time}}\nRoom: {{Room}} ({{Mode}})\n"
            "Presenter: {{Fname}} {{Lname}}\n\nKind regards,\n{{Fname}} {{Lname}}\n{{Affiliation}}")
    url = f"mailto:{{{{SendTo}}}}?cc={CONTACT}&subject={quote(subject, safe='')}&body={quote(body, safe='')}"
    # keep merge tags literal so the mail-merge tool fills them in
    url = re.sub(r"%7B%7B([\w%]+?)%7D%7D", lambda m: "{{" + unquote(m.group(1)) + "}}", url)
    return html.escape(url, quote=True)


def action_box():
    return f'''
  <tr>
  <td style="padding: 18px 16px 6px;">
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;border:2px solid {M};border-radius:6px;background-color:#faf4f3">
    <tbody><tr><td style="padding:16px 18px;font-size:13px;line-height:1.6;color:{INK}">
      <div style="font-size:15px;font-weight:bold;color:{M};margin-bottom:6px">&#128206; Action required: email your presentation PDF</div>
      Please email your presentation slides <b>as a PDF</b> to your <b>Session Chair, Moderator and Volunteer</b>
      as soon as possible and <b>no later than 1 hour before your session starts</b>, with a copy to
      <a href="mailto:{CONTACT}" style="color:{M}">{CONTACT}</a>.
      <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:14px 0px 8px"><tbody><tr>
        <td bgcolor="{M}" style="border-radius:5px;border:2px solid {M}"><a href="{team_mailto()}" target="_blank"
          style="display:block;padding:11px 14px;color:#ffffff;text-decoration:none;font-size:14px;font-weight:bold;text-align:center">&#9993;&nbsp;&nbsp;Email my presentation PDF to my session team</a></td>
      </tr></tbody></table>
      <div style="font-size:11px;color:#777777;line-height:1.5">The button opens a pre-addressed email &mdash; <b>attach your PDF</b>, then press Send.
      If it does not open, send your PDF to: <b style="color:{INK}">{{{{SendTo}}}}</b></div>
    </td></tr></tbody></table>
  </td>
  </tr>'''


def session_card():
    rows = "".join([
        row("Paper ID", "<b>{{ID}}</b>"),
        row("Paper title", "<i>{{PTitle}}</i>"),
        row("Session", "<b>{{Session}}</b> – {{SessionTitle}}"),
        row("Date", "{{Date}}"),
        row("Time (BST)", "<b>{{Time}}</b>"),
        row("Room", "{{Room}}"),
        row("Mode", "{{Mode}}"),
    ])
    return f'''
  <tr>
  <td style="padding: 14px 16px 6px;">
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;border:1px solid #e8cfcd;border-top:4px solid {M};border-radius:6px;background-color:#ffffff">
    <tbody><tr><td style="padding:14px 16px">
      <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse;font-size:12.5px;line-height:1.5;color:{INK}"><tbody>{rows}</tbody></table>
    </td></tr></tbody></table>
  </td>
  </tr>'''


def team_card():
    cells = "".join(
        f'''<tr><td style="padding:7px 10px;border:1px solid #e8cfcd;background-color:#faf4f3;font-weight:bold;color:{M};white-space:nowrap;width:110px">{label}</td>
        <td style="padding:7px 10px;border:1px solid #e8cfcd">{tag}</td></tr>'''
        for label, tag in (("Session Chair", "{{Chair}}"), ("Moderator", "{{Moderator}}"), ("Volunteer", "{{Volunteer}}")))
    return f'''
  <tr>
  <td style="padding: 12px 16px 6px;">
    <div style="font-size:14px;font-weight:bold;color:{M};margin:0px 0px 8px;border-left:4px solid {GOLD};padding-left:8px">Your Session Team</div>
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse;font-size:11.5px;line-height:1.5;color:{INK}">
    <tbody>{cells}</tbody></table>
  </td>
  </tr>'''


def notes():
    items = [
        "Only the <b>presenting author</b> needs to send the PDF; co-authors receive this email for information.",
        "Please also bring your slides on a <b>USB drive</b> as a backup.",
        "Presentation time is strictly <b>10 minutes + 2 minutes Q&amp;A</b>.",
        "Please be in your room (or join online) <b>15 minutes</b> before the session starts and report to the Moderator.",
    ]
    lis = "".join(f"<li style='margin:0px 0px 4px'>{i}</li>" for i in items)
    return f'''
  <tr>
  <td style="padding: 12px 16px 6px;">
    <div style="font-size:14px;font-weight:bold;color:{M};margin:0px 0px 8px;border-left:4px solid {GOLD};padding-left:8px">Please Note</div>
    <ul style="margin:0px;padding-left:18px;font-size:12px;line-height:1.55;color:{INK}">{lis}</ul>
    <p style="margin:12px 0px 4px;font-size:12px;line-height:1.55;color:{INK}">Should you have any queries, do not hesitate to write to us at
    <a href="mailto:{CONTACT}" style="color:{M};font-weight:bold">{CONTACT}</a>.</p>
  </td>
  </tr>'''


def to_block():
    lbl = f'style="padding:2px 10px 2px 0px;font-weight:bold;color:{M};white-space:nowrap;vertical-align:top"'
    val = 'style="padding:2px 0px;vertical-align:top"'
    return f'''<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;border:1px solid #e8cfcd;border-left:4px solid {GOLD};border-radius:6px;background-color:#faf4f3;margin:0px 0px 16px">
    <tbody><tr><td style="padding:12px 16px;font-size:12.5px;line-height:1.5;color:{INK}">
      <div style="font-weight:bold;color:#777777;font-size:11px;letter-spacing:0.5px;text-transform:uppercase;margin-bottom:2px">To</div>
      <div style="font-size:14px;font-weight:bold;color:{M};margin-bottom:6px">{{{{Fname}}}} {{{{Lname}}}}</div>
      <table role="presentation" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse;font-size:12.5px;color:{INK}"><tbody>
        <tr><td {lbl}>Email:</td><td {val}>{{{{Recipient}}}}</td></tr>
        <tr><td {lbl}>Affiliation:</td><td {val}>{{{{Affiliation}}}}</td></tr>
        <tr><td {lbl}>Paper ID:</td><td {val}>{{{{ID}}}}</td></tr>
        <tr><td {lbl}>Title:</td><td {val}>{{{{PTitle}}}}</td></tr>
      </tbody></table>
    </td></tr></tbody></table>

    '''


def main(out_path, tpl_path):
    tpl = open(tpl_path, encoding="utf-8").read()
    greet = '<p style="margin:0px 0px 12px;font-weight:bold;color:rgb(153,0,0)">Dear {{Title}} {{Full Name}},</p>'
    anchor = '    <p style="margin:18px 0px 2px">Sincerely yours,'
    edits = [
        ("BRIEF SCHEDULE AND KEYNOTES", "PRESENTATION PDF SUBMISSION"),
        (greet, to_block() + greet.replace("{{Title}} {{Full Name}}", "{{Fname}} {{Lname}}")),
        ('<p style="margin:0px 0px 12px">//To be completed</p>',
         '<p style="margin:0px 0px 12px">Greetings from <b>ICEFronT 2026</b>. Your paper is scheduled in <b>{{Session}}</b>. '
         'To help the session run smoothly, please send your presentation PDF to your session team as described below.</p>'),
        (anchor, "  </td>\n  </tr>\n" + action_box() + section_bar("YOUR SESSION") + session_card() + team_card() + notes()
         + directions() + '\n  <tr>\n  <td style="padding: 10px 24px 10px; line-height: 1.6;">\n' + anchor),
    ]
    for old, new in edits:
        assert tpl.count(old) == 1, old
        tpl = tpl.replace(old, new)
    open(out_path, "w", encoding="utf-8").write('<meta charset="utf-8">\n' + tpl)
    print("ok", len(tpl))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
