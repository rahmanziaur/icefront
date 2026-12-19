"""Gala Dinner invitation: keynote speakers, session chairs, moderators and registered authors.

usage: python tools/build_gala_email.py OUT.html tools/template.html
Merge columns: Recipient, Name, Role, Sessions / Papers
"""
import sys
from build_organiser_email import M, GOLD, INK, CONTACT, section_bar, row

MAP_URL = "https://maps.app.goo.gl/XRcED6oZ94UxaLwm6"
VIDEO_ID = "sicvuPgTlcQ"
VENUE = "BURO Institute of Innovation and Development (BIID), Tangail"
PHOTO = "https://raw.githubusercontent.com/rahmanziaur/icefront/main/images/gala/day1-highlights.jpg"
HELP = [("Mr ASM Delowar", "+8801713585542", "+880 1713-585542"), ("Dr Zia", "+8801738652939", "+880 1738-652939")]


def card(inner, border=f"border:1px solid #e8cfcd;border-top:4px solid {M}"):
    return f'''
  <tr>
  <td style="padding: 14px 16px 6px;">
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;{border};border-radius:6px;background-color:#ffffff">
    <tbody><tr><td style="padding:14px 16px;font-size:12.5px;line-height:1.6;color:{INK}">{inner}</td></tr></tbody></table>
  </td>
  </tr>'''


def heading(text):
    return f'<div style="font-size:14px;font-weight:bold;color:{M};margin:0px 0px 8px;border-left:4px solid {GOLD};padding-left:8px">{text}</div>'


def details():
    rows = "".join([
        row("Date", "<b>Saturday, 19 December 2026</b> (this evening)"),
        row("Venue", f"<b>{VENUE}</b>"),
        row("Bus departs", "<b>6:00 PM</b> sharp"),
        row("Pick-up point", "In front of the <b>12-Storey Building (Academic Building # 3)</b>, MBSTU &ndash; "
                             "the same building where the Inaugural Session was held"),
        row("Return", "Two buses to <b>Notun Bus Stand (নতুন বাসস্ট্যান্ড), Tangail</b> after the dinner"),
    ])
    return card(f'<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" '
                f'style="border-collapse:collapse;font-size:12.5px;line-height:1.5;color:{INK}"><tbody>{rows}</tbody></table>')


def before_bus():
    spots = ["Mawlana Bhashani's Mazar", "Darbar Hall", "Kagmari Sammelan Monument", "Jamidar Bari"]
    lis = "".join(f"<li style='margin:0px 0px 3px'>{s}</li>" for s in spots)
    return f'''
  <tr>
  <td style="padding: 12px 16px 6px;">
    {heading("Before the Bus: Explore the Campus")}
    <p style="margin:0px 0px 6px;font-size:12.5px;line-height:1.55;color:{INK}">You are welcome to visit the historic sites on and around the campus before departure:</p>
    <ul style="margin:0px 0px 8px;padding-left:18px;font-size:12.5px;line-height:1.55;color:{INK}">{lis}</ul>
    <p style="margin:0px;font-size:12.5px;line-height:1.55;color:{INK}">Please be back at the pick-up point <b>on time &ndash; the buses leave at 6:00 PM</b>.</p>
  </td>
  </tr>'''


def directions_help():
    calls = "".join(
        f'<tr><td style="padding:3px 12px 3px 0px;font-weight:bold;color:{INK};white-space:nowrap">{n}</td>'
        f'<td style="padding:3px 0px"><a href="tel:{tel}" style="color:{M};font-weight:bold;text-decoration:none">&#128222; {shown}</a></td></tr>'
        for n, tel, shown in HELP)
    return f'''
  <tr>
  <td style="padding: 10px 16px 6px;">
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;border:1px solid #e8cfcd;border-left:4px solid {GOLD};border-radius:6px;background-color:#faf4f3">
    <tbody><tr><td style="padding:14px 16px;font-size:12.5px;line-height:1.55;color:{INK}">
      <div style="font-size:14px;font-weight:bold;color:{M};margin-bottom:4px">&#128205; Directions to the Gala Dinner</div>
      {VENUE}
      <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:12px 0px 12px"><tbody><tr>
        <td bgcolor="{M}" style="border-radius:5px;border:2px solid {M}"><a href="{MAP_URL}" target="_blank"
          style="display:block;padding:10px 14px;color:#ffffff;text-decoration:none;font-size:13px;font-weight:bold;text-align:center">Open in Google Maps&nbsp;↗</a></td>
      </tr></tbody></table>
      <div style="font-weight:bold;color:{M};margin-bottom:2px">Can't find the pick-up point or venue? Please call us:</div>
      <table role="presentation" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse;font-size:12.5px"><tbody>{calls}</tbody></table>
    </td></tr></tbody></table>
  </td>
  </tr>'''


def return_trip():
    return card(f'''{heading("&#128652; After the Dinner: Getting Home")}
      Two buses will take guests from the venue to <b>Notun Bus Stand (নতুন বাসস্ট্যান্ড), Tangail</b>.
      From Notun Bus Stand there are <b>regular bus services to Dhaka (Mohakhali / Gabtoli)</b>.''',
                border="border:1px solid #e8cfcd")


def video():
    # email clients strip <iframe>, so the video is a linked thumbnail that opens YouTube
    url = f"https://www.youtube.com/watch?v={VIDEO_ID}"
    return section_bar("THE VENUE") + f'''
  <tr>
  <td style="padding: 14px 16px 6px;">
    <p style="margin:0px 0px 10px;font-size:12.5px;line-height:1.55;color:{INK}">Take a look at tonight's venue, the <b>{VENUE}</b>:</p>
    <a href="{url}" target="_blank" style="text-decoration:none">
      <img src="https://img.youtube.com/vi/{VIDEO_ID}/maxresdefault.jpg" alt="Play video: BURO Institute of Innovation and Development - Tangail" width="568"
        style="display:block;width:100%;max-width:568px;height:auto;border:0px;border-radius:6px">
    </a>
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="margin:8px 0px 4px"><tbody><tr>
      <td bgcolor="#ffffff" align="center" style="border:2px solid {M};border-radius:5px"><a href="{url}" target="_blank"
        style="display:block;padding:8px 14px;color:{M};text-decoration:none;font-size:13px;font-weight:bold">&#9654;&nbsp;&nbsp;Watch the venue video on YouTube</a></td>
    </tr></tbody></table>
  </td>
  </tr>'''


def feature_photo():
    return section_bar("DAY 1 HIGHLIGHTS") + f'''
  <tr>
  <td style="padding: 14px 16px 6px;">
    <img src="{PHOTO}" alt="ICEFronT 2026 Opening Ceremony highlights" width="568"
      style="display:block;width:100%;max-width:568px;height:auto;border:0px;border-radius:6px">
    <p style="margin:8px 0px 0px;font-size:11px;line-height:1.5;color:#777777;text-align:center">Opening Ceremony, ICEFronT 2026 &ndash; 19 December 2026, MBSTU</p>
  </td>
  </tr>'''


def main(out_path, tpl_path):
    tpl = open(tpl_path, encoding="utf-8").read()
    anchor = '    <p style="margin:18px 0px 2px">Sincerely yours,'
    edits = [
        ("BRIEF SCHEDULE AND KEYNOTES", "GALA DINNER INVITATION"),
        ("Dear {{Title}} {{Full Name}},", "Dear {{Name}},"),
        ('<p style="margin:0px 0px 12px">//To be completed</p>',
         '<p style="margin:0px 0px 12px">Thank you all for your support and cooperation in making the first day\'s '
         '<b>Inaugural Session</b> and <b>Technical Sessions</b> of <b>ICEFronT 2026</b> a great success.</p>'
         f'<p style="margin:0px 0px 12px">It is our pleasure to invite you to the <b>Gala Dinner this evening</b> at the '
         f'<b>{VENUE}</b>. Buses will depart from MBSTU at <b>6:00 PM</b>. The details are below.</p>'),
        (anchor, "  </td>\n  </tr>\n" + section_bar("GALA DINNER") + details() + before_bus() + directions_help()
         + return_trip() + video() + feature_photo()
         + '\n  <tr>\n  <td style="padding: 10px 24px 10px; line-height: 1.6;">\n'
         + '    <p style="margin:6px 0px 0px">We look forward to seeing you this evening.</p>\n' + anchor),
    ]
    for old, new in edits:
        assert tpl.count(old) == 1, old
        tpl = tpl.replace(old, new)
    open(out_path, "w", encoding="utf-8").write('<meta charset="utf-8">\n' + tpl)
    print("ok", len(tpl))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
