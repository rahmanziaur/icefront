"""Keynote session organiser email (Session Chair / Moderator / Volunteer).

usage: python tools/build_organiser_email.py OUT.html tools/template.html
Merge columns: Recipient, Name, Role, Phone, Session, Day, Date, Time, Room, Mode, Speaker,
Affiliation, TalkTitle, MeetingLink, Chair, Moderator, Volunteer
"""
import sys, html, re
from urllib.parse import quote, unquote

M, GOLD, INK = "#9b2e2b", "#d9a441", "#444444"
CONTACT = "icefront@mbstu.ac.bd"
MAP_URL = "https://maps.app.goo.gl/Rxr3Cnvu3v18nn1EA"


def section_bar(text):
    return f'''
  <tr>
  <td bgcolor="{M}" align="center" style="padding: 8px 12px; font-weight: bold; color: rgb(255, 255, 255); letter-spacing: 1px;">{text}</td>
  </tr>'''


def mailto(subject, body):
    url = f"mailto:{CONTACT}?subject={quote(subject, safe='')}&body={quote(body, safe='')}"
    # keep merge tags literal ({{Name}}, not %7B%7BName%7D%7D) so the mail-merge tool fills them in
    url = re.sub(r"%7B%7B([\w%]+?)%7D%7D", lambda m: "{{" + unquote(m.group(1)) + "}}", url)
    return html.escape(url, quote=True)


def row(label, value):
    return (f'<tr><td style="padding:5px 12px 5px 0px;font-weight:bold;color:{M};white-space:nowrap;vertical-align:top;width:110px">{label}</td>'
            f'<td style="padding:5px 0px;vertical-align:top">{value}</td></tr>')


def session_card():
    rows = "".join([
        row("Session", "<b>{{Session}}</b>"),
        row("Your role", '<span style="display:inline-block;background-color:' + GOLD + ';color:#ffffff;font-weight:bold;padding:2px 10px;border-radius:10px">{{Role}}</span>'),
        row("Date", "{{Day}} – {{Date}}"),
        row("Time (BST)", "<b>{{Time}}</b>"),
        row("Room", "{{Room}}"),
        row("Mode", "{{Mode}}"),
        row("Speaker", "<b>{{Speaker}}</b><br>{{Affiliation}}"),
        row("Talk title", "<i>{{TalkTitle}}</i>"),
        row("Meeting link", "{{MeetingLink}}"),
    ])
    return f'''
  <tr>
  <td style="padding: 18px 16px 6px;">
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
    <div style="font-size:10.5px;color:#777777;margin-top:6px">Please get in touch with your team before the session.</div>
  </td>
  </tr>'''


def duties_card():
    duties = [
        ("All organisers", [
            "Be at the room <b>15 minutes</b> before the session; for hybrid/online sessions, join the meeting link <b>10 minutes</b> early.",
            "Keynote format: <b>40 minutes talk + 5 minutes Q&amp;A</b>. Please keep strictly to the scheduled time.",
        ]),
        ("Session Chair", [
            "Welcome the audience, introduce the keynote speaker and the talk.",
            "Lead the Q&amp;A, keep the session on time and thank the speaker at the close.",
        ]),
        ("Moderator", [
            "Introduce the Session Chair and coordinate with the speaker before the session.",
            "Run the meeting (admit the speaker, screen sharing) and give the time signals.",
        ]),
        ("Volunteer", [
            "Set up and test the projector, laptop, microphones and meeting audio before the session.",
            "Support the Moderator and Session Chair, pass the microphone during Q&amp;A and take photos.",
        ]),
    ]
    blocks = "".join(
        f'''<tr><td style="padding:0px 0px 10px">
          <div style="font-size:12.5px;font-weight:bold;color:{M};margin-bottom:3px">{who}</div>
          <ul style="margin:0px;padding-left:18px">{"".join(f"<li style='margin:0px 0px 3px'>{d}</li>" for d in items)}</ul>
        </td></tr>'''
        for who, items in duties)
    return f'''
  <tr>
  <td style="padding: 12px 16px 6px;">
    <div style="font-size:14px;font-weight:bold;color:{M};margin:0px 0px 8px;border-left:4px solid {GOLD};padding-left:8px">Roles at a Glance</div>
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse;font-size:12px;line-height:1.55;color:{INK}">
    <tbody>{blocks}</tbody></table>
  </td>
  </tr>'''


def directions():
    return f'''
  <tr>
  <td style="padding: 10px 16px 6px;">
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;border:1px solid #e8cfcd;border-left:4px solid {GOLD};border-radius:6px;background-color:#ffffff">
    <tbody><tr>
      <td valign="middle" style="padding:14px 16px;font-size:12px;line-height:1.55;color:{INK}">
        <div style="font-size:14px;font-weight:bold;color:{M};margin-bottom:4px">&#128205; Venue &amp; Directions</div>
        Mawlana Bhashani Science and Technology University (MBSTU),<br>Santosh, Tangail-1902, Bangladesh
      </td>
      <td valign="middle" align="right" style="padding:14px 16px 14px 0px;white-space:nowrap">
        <table role="presentation" border="0" cellspacing="0" cellpadding="0"><tbody><tr>
          <td bgcolor="#ffffff" style="border:2px solid {M};border-radius:4px">
            <a href="{MAP_URL}" target="_blank" style="display:inline-block;padding:8px 14px;color:{M};text-decoration:none;font-size:12px;font-weight:bold;white-space:nowrap">Get Directions&nbsp;↗</a>
          </td>
        </tr></tbody></table>
      </td>
    </tr></tbody></table>
  </td>
  </tr>'''


def confirm():
    who = "Name: {{Name}}\nRole: {{Role}}\nSession: {{Session}}\nDate/Time: {{Date}}, {{Time}}\nRoom: {{Room}}"
    yes = mailto("Keynote organiser confirmation - {{Session}} - {{Role}} - {{Name}}",
                 "Dear ICEFronT 2026 Organising Committee,\n\nI confirm that I will serve as {{Role}} for {{Session}}.\n\n"
                 f"{who}\n\nKind regards,\n{{{{Name}}}}")
    no = mailto("Keynote organiser - unable to attend - {{Session}} - {{Role}} - {{Name}}",
                "Dear ICEFronT 2026 Organising Committee,\n\nI am unable to serve as {{Role}} for {{Session}}. Please contact me to arrange a replacement.\n\n"
                f"{who}\n\nKind regards,\n{{{{Name}}}}")

    def btn(url, label, bg, fg, border):
        return (f'<tr><td style="padding:0px 0px 8px"><table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tbody><tr>'
                f'<td bgcolor="{bg}" style="border-radius:5px;border:2px solid {border}"><a href="{url}" target="_blank" '
                f'style="display:block;padding:10px 14px;color:{fg};text-decoration:none;font-size:13px;font-weight:bold;line-height:1.3">{label}</a></td>'
                f'</tr></tbody></table></td></tr>')
    return section_bar("CONFIRM YOUR ROLE") + f'''
  <tr>
  <td style="padding: 16px 24px 8px;background-color:#faf4f3;border-bottom:1px solid #e8cfcd">
    <p style="margin:0px 0px 12px;font-size:13px;line-height:1.55;color:{INK}">Please confirm your availability as <b>{{{{Role}}}}</b> for <b>{{{{Session}}}}</b>:</p>
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse"><tbody>
      {btn(yes, "&#9745;&nbsp;&nbsp;I confirm my role", M, "#ffffff", M)}
      {btn(no, "&#9746;&nbsp;&nbsp;I am unable to attend – please contact me", "#ffffff", M, M)}
    </tbody></table>
    <p style="margin:4px 0px 12px;font-size:10.5px;line-height:1.5;color:#777777">Clicking a button opens a pre-filled email to {CONTACT}; just press <b>Send</b>.</p>
    <p style="margin:0px 0px 8px;font-size:12px;line-height:1.55;color:{INK}">Should you have any queries, do not hesitate to write to us at <a href="mailto:{CONTACT}" style="color:{M};font-weight:bold">{CONTACT}</a>.</p>
  </td>
  </tr>'''


def main(out_path, tpl_path):
    global tpl
    tpl = open(tpl_path, encoding="utf-8").read()


    def rep(old, new):
        global tpl
        assert tpl.count(old) == 1, old
        tpl = tpl.replace(old, new)


    rep("BRIEF SCHEDULE AND KEYNOTES", "KEYNOTE SESSION ORGANISER BRIEFING")
    rep("Dear {{Title}} {{Full Name}},", "Dear {{Name}},")
    rep('<p style="margin:0px 0px 12px">//To be completed</p>',
        '<p style="margin:0px 0px 12px">Thank you for kindly agreeing to serve as <b>{{Role}}</b> for <b>{{Session}}</b> at '
        '<b>ICEFronT 2026</b>, 19–20 December 2026, MBSTU, Tangail. Your session details, your session team and a short '
        'note on each role are given below.</p>')
    anchor = '    <p style="margin:18px 0px 2px">Sincerely yours,'
    rep(anchor, "  </td>\n  </tr>\n" + section_bar("YOUR KEYNOTE SESSION") + session_card() + team_card() + duties_card()
        + directions() + confirm() + '\n  <tr>\n  <td style="padding: 10px 24px 10px; line-height: 1.6;">\n' + anchor)
    open(out_path, "w", encoding="utf-8").write('<meta charset="utf-8">\n' + tpl)
    print("ok", len(tpl))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
