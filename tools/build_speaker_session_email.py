"""Keynote/plenary speaker email with their final session details and meeting link.

usage: python tools/build_speaker_session_email.py OUT.html tools/template.html
Merge columns: Recipient, Title, Full Name, Session, Day, Date, Time, Room, Mode, Format, TalkTitle,
MeetingLink, Chair, Moderator, Volunteer
"""
import sys
from build_organiser_email import M, GOLD, INK, CONTACT, section_bar, mailto, row, directions

TEMPLATE_URL = ("https://github.com/rahmanziaur/icefront/raw/e4ec2180ef1cb23742c04b0ed43f9324231a07d5/"
                "presentation%20template/ICEFronT%202026_Template.pptx")


def card(inner, top=M):
    return f'''
  <tr>
  <td style="padding: 18px 16px 6px;">
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;border:1px solid #e8cfcd;border-top:4px solid {top};border-radius:6px;background-color:#ffffff">
    <tbody><tr><td style="padding:14px 16px">{inner}</td></tr></tbody></table>
  </td>
  </tr>'''


def heading(text):
    return f'<div style="font-size:14px;font-weight:bold;color:{M};margin:0px 0px 8px;border-left:4px solid {GOLD};padding-left:8px">{text}</div>'


def session_card():
    rows = "".join([
        row("Session", "<b>{{Session}}</b>"),
        row("Talk title", "<i>{{TalkTitle}}</i>"),
        row("Date", "{{Day}} – {{Date}}"),
        row("Time (BST)", "<b>{{Time}}</b>"),
        row("Room", "{{Room}}"),
        row("Mode", "{{Mode}}"),
        row("Format", "{{Format}}"),
        row("Meeting link", '<b style="color:' + M + '">{{MeetingLink}}</b>'),
    ])
    return card(f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" '
                f'style="border-collapse:collapse;font-size:12.5px;line-height:1.5;color:{INK}"><tbody>{rows}</tbody></table>')


def team_card():
    cells = "".join(
        f'''<tr><td style="padding:7px 10px;border:1px solid #e8cfcd;background-color:#faf4f3;font-weight:bold;color:{M};white-space:nowrap;width:110px">{label}</td>
        <td style="padding:7px 10px;border:1px solid #e8cfcd">{tag}</td></tr>'''
        for label, tag in (("Session Chair", "{{Chair}}"), ("Moderator", "{{Moderator}}"), ("Volunteer", "{{Volunteer}}")))
    return f'''
  <tr>
  <td style="padding: 12px 16px 6px;">
    {heading("Your Session Team")}
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse;font-size:11.5px;line-height:1.5;color:{INK}">
    <tbody>{cells}</tbody></table>
    <div style="font-size:10.5px;color:#777777;margin-top:6px">Your Moderator will be in touch before the session and will look after you on the day.</div>
  </td>
  </tr>'''


def notes_card():
    notes = [
        "<b>Face-to-face:</b> please arrive at your room <b>15 minutes</b> before your session.",
        "<b>Online / hybrid:</b> please join the meeting link <b>15 minutes</b> early to test audio, camera and screen sharing.",
        "Please keep strictly to your time: <b>{{Format}}</b>.",
        f'Slides may use the <a href="{TEMPLATE_URL}" style="color:{M};font-weight:bold">ICEFronT 2026 presentation template</a> (optional). '
        f'Kindly email your slides to <a href="mailto:{CONTACT}" style="color:{M}">{CONTACT}</a> in advance as a backup.',
        "All times are Bangladesh Standard Time (BST, UTC+6).",
    ]
    lis = "".join(f"<li style='margin:0px 0px 4px'>{n}</li>" for n in notes)
    return f'''
  <tr>
  <td style="padding: 12px 16px 6px;">
    {heading("Notes for Speakers")}
    <ul style="margin:0px;padding-left:18px;font-size:12px;line-height:1.55;color:{INK}">{lis}</ul>
  </td>
  </tr>'''


def confirm():
    who = "Name: {{Title}} {{Full Name}}\nSession: {{Session}}\nDate/Time: {{Date}}, {{Time}} (BST)\nMode: {{Mode}}"
    yes = mailto("Speaker confirmation - {{Session}} - {{Full Name}}",
                 "Dear ICEFronT 2026 Organising Committee,\n\nI confirm my session details and will join as scheduled.\n\n"
                 f"{who}\n\nKind regards,\n{{{{Title}}}} {{{{Full Name}}}}")
    chg = mailto("Speaker - change request - {{Session}} - {{Full Name}}",
                 "Dear ICEFronT 2026 Organising Committee,\n\nI need to discuss a change to my session (please describe):\n\n\n"
                 f"{who}\n\nKind regards,\n{{{{Title}}}} {{{{Full Name}}}}")

    def btn(url, label, bg, fg):
        return (f'<tr><td style="padding:0px 0px 8px"><table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tbody><tr>'
                f'<td bgcolor="{bg}" style="border-radius:5px;border:2px solid {M}"><a href="{url}" target="_blank" '
                f'style="display:block;padding:10px 14px;color:{fg};text-decoration:none;font-size:13px;font-weight:bold;line-height:1.3">{label}</a></td>'
                f'</tr></tbody></table></td></tr>')
    return section_bar("CONFIRM YOUR SESSION") + f'''
  <tr>
  <td style="padding: 16px 24px 8px;background-color:#faf4f3;border-bottom:1px solid #e8cfcd">
    <p style="margin:0px 0px 12px;font-size:13px;line-height:1.55;color:{INK}">Kindly confirm your session details for <b>{{{{Session}}}}</b>:</p>
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse"><tbody>
      {btn(yes, "&#9745;&nbsp;&nbsp;I confirm my session details", M, "#ffffff")}
      {btn(chg, "&#9998;&nbsp;&nbsp;I need to discuss a change", "#ffffff", M)}
    </tbody></table>
    <p style="margin:4px 0px 12px;font-size:10.5px;line-height:1.5;color:#777777">Clicking a button opens a pre-filled email to {CONTACT}; just press <b>Send</b>.</p>
    <p style="margin:0px 0px 8px;font-size:12px;line-height:1.55;color:{INK}">Should you have any queries, do not hesitate to write to us at <a href="mailto:{CONTACT}" style="color:{M};font-weight:bold">{CONTACT}</a>.</p>
  </td>
  </tr>'''


def main(out_path, tpl_path):
    tpl = open(tpl_path, encoding="utf-8").read()
    edits = [
        ("BRIEF SCHEDULE AND KEYNOTES", "YOUR SESSION DETAILS AND MEETING LINK"),
        ('<p style="margin:0px 0px 12px">//To be completed</p>',
         '<p style="margin:0px 0px 12px">Thank you once again for accepting our invitation to speak at <b>ICEFronT 2026</b>, '
         '19–20 December 2026, MBSTU, Tangail. Please find below the final details of your <b>{{Session}}</b>, '
         'including the meeting link and your session team.</p>'),
    ]
    anchor = '    <p style="margin:18px 0px 2px">Sincerely yours,'
    edits.append((anchor, "  </td>\n  </tr>\n" + section_bar("YOUR SESSION") + session_card() + team_card() + notes_card()
                  + directions() + confirm() + '\n  <tr>\n  <td style="padding: 10px 24px 10px; line-height: 1.6;">\n' + anchor))
    for old, new in edits:
        assert tpl.count(old) == 1, old
        tpl = tpl.replace(old, new)
    assert "Dear {{Title}} {{Full Name}}," in tpl
    open(out_path, "w", encoding="utf-8").write('<meta charset="utf-8">\n' + tpl)
    print("ok", len(tpl))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
