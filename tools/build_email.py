import sys, html, re
# usage: build_email.py OUT.html template.html [authors|keynote]
KEYNOTE = len(sys.argv) > 3 and sys.argv[3] == "keynote"
out_path = sys.argv[1]
M, GOLD, INK = "#9b2e2b", "#d9a441", "#444444"
IMG = "https://raw.githubusercontent.com/rahmanziaur/icefront/main/images/speakers/"

day1 = [
    ("9:30 – 10:00 AM", "Attendance Reporting (Check-in) and Conference Kit Collection; Snacks and Tea", "ME Floor; Inaugural &amp; Plenary Venue"),
    ("10:00 – 11:00 AM", "Inaugural Ceremony – Hosted by TPC Secretary", "Inaugural &amp; Plenary Venue"),
    ("11:00 – 11:30 AM", "<b>Plenary Session 1</b> – Dr. Adnan Anwar, Deakin University, Australia", "Inaugural &amp; Plenary Venue"),
    ("11:30 AM – 12:00 PM", "<b>Plenary Session 2</b> – Professor Dr. Abul Kalam Azad, Brunei Darussalam", "Inaugural &amp; Plenary Venue"),
    ("12:00 – 12:30 PM", "Panel Discussion – presided over by the Honourable Vice-Chancellor", "Inaugural &amp; Plenary Venue"),
    ("12:00 – 1:12 PM", "Technical Sessions 1A–1B – Round 1 (Face-to-Face, 2 parallel)", "CSE # 338, CSE # 340"),
    ("12:00 – 12:40 PM", "<b>Keynote Session 1</b> – Prof. Jungpil Shin, PhD, University of Aizu", "Online"),
    ("1:15 – 2:00 PM", "Dhuhr Prayer and Lunch Break", "ME Floor"),
    ("2:00 – 3:00 PM", "Technical Sessions 1C–1F – Round 2 (Face-to-Face, 4 parallel)", "CSE # 338, CSE # 339, CSE # 340, ME # Conf-Room"),
    ("3:00 – 3:45 PM", "<b>Keynote Session 2</b> – Prof Dr. Md Arafatur Rahman, University of Wolverhampton<br><b>Keynote Session 3</b> – Professor Dr. Mohammad Abu Yousuf, IIT, Jahangirnagar University", "CSE # 339, CSE # 340"),
    ("3:45 – 4:00 PM", "Asr Prayer and Tea Break", "CSE Floor"),
    ("4:00 – 5:00 PM", "Technical Sessions 1G–1H – Round 3 (Online, 2 parallel)", "CSE # 338, CSE # 340"),
    ("5:00 – 5:30 PM", "Maghrib Prayer", "MBSTU Main Campus"),
    ("5:30 – 6:30 PM", "Campus Visit and Transfer to Dinner Venue", "MBSTU Campus"),
    ("7:00 – 8:30 PM", "Conference Dinner", "Near Campus"),
]
day2 = [
    ("9:30 – 10:00 AM", "Check-in, Tea and Snacks", "ME Floor"),
    ("10:00 – 10:45 AM", "<b>Keynote Session 6</b> – Professor Dr. Suryanti Awang<br><b>Keynote Session 7</b> – Md Shohel Rana, Ph.D.", "VC Room 1<br>ICT # 223"),
    ("10:00 – 11:00 AM", "Technical Sessions 2A–2B – Round 1 (Online, 2 parallel)", "ICT # 223, TE # Conf-Room"),
    ("11:00 – 11:45 AM", "<b>Industry Keynote Session 8</b> – Mr Nuruzzaman Milon<br><b>Keynote Session 9</b> – Professor Dr. Rafiqul Islam", "VC Room 1<br>ICT # 223"),
    ("11:00 AM – 12:00 PM", "Technical Sessions 2C–2D – Round 2 (Online, 2 parallel)", "ICT # 223, TE # Conf-Room"),
    ("12:00 – 12:45 PM", "<b>Keynote Session 10</b> – Dr. Mohammad Habibullah", "VC Room 1"),
    ("12:00 – 1:00 PM", "Technical Sessions 2E–2F – Round 3 (Online, 2 parallel)", "ICT # 223, TE # Conf-Room"),
    ("1:00 – 2:00 PM", "Dhuhr Prayer and Lunch Break", "CSE Floor"),
    ("2:00 – 3:00 PM", "Technical Sessions 2G–2I – Round 4 (Face-to-Face, 3 parallel)", "CSE # 338, ME # Conf-Room, ME # 238"),
    ("2:00 – 2:45 PM", "<b>Industry Keynote Session 11</b> – Mr Kazi Sadlil Rhythm, Google Inc.", "VC Room 1"),
    ("3:00 – 3:15 PM", "Tea Break", "CSE Floor"),
    ("3:15 – 4:00 PM", "Closing Session – Opening by TPC Chair, Prize Giving, Announcements, Thanksgiving by General Chair", "Inaugural &amp; Plenary Venue"),
    ("4:00 PM", "Asr Prayer and Departure", "MBSTU Campus"),
]

# (session label, photo file, name, designation, affiliation) in programme order
keynotes = [
    ("Plenary Session 1 · Day 1", "adnan-anwar.jpg", "Dr. Adnan Anwar", "Associate Professor, School of Information Technology", "Deakin University, Australia"),
    ("Plenary Session 2 · Day 1", "abul-azad.jpg", "Professor Dr. Abul K Azad", "Professor, Department of Chemical and Process Engineering", "Universiti Brunei Darussalam (UBD), Brunei"),
    ("Keynote Session 1 · Day 1", "jungpil-shin.jpg", "Jungpil Shin, Ph.D.", "Professor, School of Computer Science and Engineering", "The University of Aizu, Japan"),
    ("Keynote Session 2 · Day 1", "arafatur-rahman.jpg", "Dr. Md Arafatur Rahman", "Professor in Cybersecurity and Communication Networks", "University of Wolverhampton, UK"),
    ("Keynote Session 3 · Day 1", "abu-yousuf.jpg", "Professor Mohammad Abu Yousuf, PhD", "Professor, Institute of Information Technology; Former Vice Chancellor, University of Frontier Technology, Bangladesh", "Jahangirnagar University, Bangladesh"),
    ("Keynote Session 6 · Day 2", "suryanti-awang.jpg", "Professor Dr. Suryanti Awang", "Faculty of Computing", "Universiti Malaysia Pahang Al-Sultan Abdullah (UMPSA), Malaysia"),
    ("Keynote Session 7 · Day 2", "shohel-rana.jpg", "Md Shohel Rana, Ph.D.", "Associate Professor, School of Computing, College of Engineering", "Georgia Southern University, USA"),
    ("Industry Keynote 8 · Day 2", "nuruzzaman-milon.jpg", "Mr Nuruzzaman Milon", "Engineering Tech Lead", "Punt, Vancouver, Canada"),
    ("Keynote Session 9 · Day 2", "rafiqul-islam.jpg", "Professor Dr. Rafiqul Islam", "Professor in Computing, School of Computing, Mathematics and Engineering", "Charles Sturt University, NSW, Australia"),
    ("Keynote Session 10 · Day 2", "mohammad-habibullah.jpg", "Dr. Mohammad Habibullah", "Senior Power Systems Engineer", "Energy Queensland, Australia"),
    ("Industry Keynote 11 · Day 2", "kazi-sadlil-rhythm.jpg", "Mr Kazi Sadlil Rhythm", "Senior Software Engineer and Tech Lead", "Google, Dublin, Ireland"),
]


def section_bar(text):
    return f'''
  <tr>
  <td bgcolor="{M}" align="center" style="padding: 8px 12px; font-weight: bold; color: rgb(255, 255, 255); letter-spacing: 1px;">{text}</td>
  </tr>'''


def schedule(title, rows, venue_head):
    th = f'style="padding:7px 8px;background-color:{M};color:#ffffff;font-size:11px;font-weight:bold;text-align:left;border:1px solid {M}"'
    body = []
    for i, (t, p, v) in enumerate(rows):
        key = "Keynote" in p or "Plenary" in p
        bg = "#fbf3e2" if key else ("#faf4f3" if i % 2 else "#ffffff")
        td = f'style="padding:6px 8px;border:1px solid #e8cfcd;font-size:11px;line-height:1.45;vertical-align:top;background-color:{bg}"'
        body.append(f'<tr><td {td} width="22%"><span style="white-space:nowrap">{t}</span></td><td {td}>{p}</td><td {td} width="28%">{v}</td></tr>')
    return f'''
  <tr>
  <td style="padding: 18px 16px 6px;">
    <div style="font-size:14px;font-weight:bold;color:{M};margin:0px 0px 8px;border-left:4px solid {GOLD};padding-left:8px">{title}</div>
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse;color:{INK}">
    <tbody>
      <tr><td {th}>Time (BST)</td><td {th}>Programme</td><td {th}>{venue_head}</td></tr>
      {"".join(body)}
    </tbody></table>
  </td>
  </tr>'''


def card(k):
    label, img, name, desig, aff = k
    return f'''<td width="50%" valign="top" style="padding:6px">
        <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;border:1px solid #e8cfcd;border-top:4px solid {M};border-radius:6px;background-color:#ffffff">
        <tbody><tr><td align="center" style="padding:14px 10px 12px">
          <div style="display:inline-block;background-color:{GOLD};color:#ffffff;font-size:9px;font-weight:bold;letter-spacing:0.5px;text-transform:uppercase;padding:3px 9px;border-radius:10px;margin-bottom:10px">{label}</div>
          <img src="{IMG}{img}" alt="{html.escape(name)}" width="96" height="96" style="display:block;width:96px;height:96px;object-fit:cover;border-radius:50%;border:3px solid {GOLD};margin:0px auto 10px">
          <div style="font-size:13px;font-weight:bold;color:{M};line-height:1.3">{name}</div>
          <div style="font-size:10.5px;color:#555555;line-height:1.45;margin-top:4px">{desig}</div>
          <div style="font-size:10.5px;font-weight:bold;color:rgb(21,54,92);line-height:1.45;margin-top:4px">{aff}</div>
        </td></tr></tbody></table>
      </td>'''


def keynote_grid():
    rows = []
    for i in range(0, len(keynotes), 2):
        pair = keynotes[i:i + 2]
        cells = "".join(card(k) for k in pair)
        if len(pair) == 1:  # odd one out: centre it
            cells = f'<td colspan="2" align="center" style="padding:0px"><table role="presentation" width="50%" border="0" cellspacing="0" cellpadding="0"><tbody><tr>{card(pair[0]).replace("width=\"50%\" ", "", 1)}</tr></tbody></table></td>'
        rows.append(f"<tr>{cells}</tr>")
    return f'''
  <tr>
  <td style="padding: 12px 10px 14px;background-color:#faf4f3">
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse">
    <tbody>{"".join(rows)}</tbody></table>
  </td>
  </tr>'''


CONTACT = "icefront@mbstu.ac.bd"
_RAW = "https://github.com/rahmanziaur/icefront/raw/e4ec2180ef1cb23742c04b0ed43f9324231a07d5/"
TEMPLATE_URL = _RAW + "presentation%20template/ICEFronT%202026_Template.pptx"
SCHEDULE_PDF_URL = _RAW + "brief%20schedule/ICEFronT%20Brief%20Schedule%20and%20Keynotes-v.1.5.pdf"


def button(url, label):
    return (f'<table role="presentation" border="0" cellspacing="0" cellpadding="0"><tbody><tr>'
            f'<td bgcolor="{M}" style="border-radius:4px"><a href="{url}" target="_blank" '
            f'style="display:inline-block;padding:9px 16px;color:#ffffff;text-decoration:none;font-size:12px;font-weight:bold;white-space:nowrap">{label}</a></td>'
            f'</tr></tbody></table>')


def presenter_box():
    if KEYNOTE:
        heading, text = "For Keynote Speakers", "We would be grateful if you could prepare your keynote slides using the official <b>ICEFronT 2026 presentation template</b>."
        rule = "&#9201;&nbsp; Kindly keep to the session time allocated in the schedule below."
    else:
        heading, text = "For Presenters", "Please prepare your slides using the official <b>ICEFronT 2026 presentation template</b>."
        rule = ('&#9201;&nbsp; Presenters must strictly maintain the time: <span style="white-space:nowrap">10 minutes presentation</span> '
                '+ <span style="white-space:nowrap">2 minutes Q&amp;A.</span>')
    return f'''
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;border:1px solid #e8cfcd;border-left:4px solid {M};border-radius:6px;background-color:#fbf3e2;margin:4px 0px 14px">
    <tbody><tr><td style="padding:14px 16px;font-size:12.5px;line-height:1.6;color:{INK}">
      <div style="font-size:14px;font-weight:bold;color:{M};margin-bottom:6px">{heading}</div>
      {text}
      <div style="margin:10px 0px 12px">{button(TEMPLATE_URL, "&#11015;&nbsp; Download Presentation Template (.pptx)")}</div>
      <div style="background-color:#ffffff;border:1px dashed {M};border-radius:4px;padding:8px 10px;color:{M};font-weight:bold">
        {rule}
      </div>
    </td></tr></tbody></table>'''


def schedule_download():
    return f'''
  <tr>
  <td style="padding:6px 16px 16px">
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tbody><tr>
      <td valign="middle" style="font-size:10px;color:#777777">Highlighted rows are plenary and keynote sessions.<br>
        <span style="font-size:12px;color:{INK}">The brief schedule can be downloaded here:</span></td>
      <td valign="middle" align="right">{button(SCHEDULE_PDF_URL, "&#11015;&nbsp; Brief Schedule (PDF)")}</td>
    </tr></tbody></table>
  </td>
  </tr>'''
MAP_URL = "https://maps.app.goo.gl/Rxr3Cnvu3v18nn1EA"
NAME_TAG = "{{Title}} {{Full Name}}" if KEYNOTE else "{{Fname}} {{Lname}}"


def mailto(option):
    from urllib.parse import quote
    subject = (f"ICEFronT 2026 Keynote Speaker Check-in - {NAME_TAG}" if KEYNOTE
               else f"ICEFronT 2026 Check-in - Paper ID {{{{ID}}}} - {NAME_TAG}")
    details = f"Name: {NAME_TAG}" if KEYNOTE else f"Name: {NAME_TAG}\nPaper ID: {{{{ID}}}}\nAffiliation: {{{{Affiliation}}}}"
    body = (f"Dear ICEFronT 2026 Organising Committee,\n\n"
            f"I confirm receipt of the email containing the Brief Schedule and Keynote information.\n\n"
            f"I will attend ICEFronT 2026, 19-20 December 2026:\n"
            f"[X] {option}\n\n"
            f"{details}\n\nKind regards,\n{NAME_TAG}")
    url = f"mailto:{CONTACT}?subject={quote(subject, safe='')}&body={quote(body, safe='')}"
    # merge tags must stay literal ({{ID}}, not %7B%7BID%7D%7D) so the mail-merge tool can fill them in
    from urllib.parse import unquote
    url = re.sub(r"%7B%7B([\w%]+?)%7D%7D", lambda m: "{{" + unquote(m.group(1)) + "}}", url)
    return html.escape(url, quote=True)


def directions():
    return f'''
  <tr>
  <td style="padding: 18px 16px 6px;">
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


def checkin():
    options = ["I will attend Face-to-face on 19 and 20 Dec",
               "I will attend online",
               "I will join Face-to-Face but will NOT join Gala Dinner"]
    rows = "".join(f'''
        <tr><td style="padding:0px 0px 8px">
          <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0"><tbody><tr>
            <td bgcolor="{M}" style="border-radius:5px">
              <a href="{mailto(o)}" target="_blank" style="display:block;padding:11px 14px;color:#ffffff;text-decoration:none;font-size:13px;font-weight:bold;line-height:1.3"><span style="font-size:15px">&#9744;</span>&nbsp;&nbsp;{html.escape(o)}</a>
            </td>
          </tr></tbody></table>
        </td></tr>''' for o in options)
    return section_bar("CHECK-IN") + f'''
  <tr>
  <td style="padding: 16px 24px 8px;background-color:#faf4f3;border-bottom:1px solid #e8cfcd">
    <p style="margin:0px 0px 4px;font-size:13px;line-height:1.55;color:{INK}">Please <b>check in</b> to confirm you have received this email with the brief schedule and keynote information, and let us know how you will join.</p>
    <p style="margin:0px 0px 12px;font-size:13px;font-weight:bold;color:{M}">I will attend ICEFronT 2026, 19–20 December 2026:</p>
    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:collapse">
    <tbody>{rows}
    </tbody></table>
    <p style="margin:4px 0px 12px;font-size:10.5px;line-height:1.5;color:#777777">Clicking an option opens a pre-filled email to {CONTACT}; just press <b>Send</b>.</p>
    <p style="margin:0px 0px 8px;font-size:12px;line-height:1.55;color:{INK}">Should you have any queries, do not hesitate to write to us at <a href="mailto:{CONTACT}" style="color:{M};font-weight:bold">{CONTACT}</a>.</p>
  </td>
  </tr>'''


tpl = open(sys.argv[2], encoding="utf-8").read()
intro = (('<p style="margin:0px 0px 12px">On behalf of the Organising Committee, thank you for kindly agreeing to deliver a keynote at '
          '<b>ICEFronT 2026</b>, to be held on 19–20 December 2026 at MBSTU, Tangail. Please find below the brief schedule of the conference; '
          'your session is highlighted in the programme and listed with our keynote speakers.</p>') if KEYNOTE else
         '<p style="margin:0px 0px 12px">We are delighted to share the brief schedule of <b>ICEFronT 2026</b>, to be held on '
         '19–20 December 2026 at MBSTU, Tangail. The programme for both days and our distinguished keynote speakers are given below.</p>') + presenter_box()
assert tpl.count("<p style=\"margin:0px 0px 12px\">//To be completed</p>") == 1
tpl = tpl.replace("<p style=\"margin:0px 0px 12px\">//To be completed</p>", intro)

greet = '<p style="margin:0px 0px 12px;font-weight:bold;color:rgb(153,0,0)">Dear {{Title}} {{Full Name}},</p>'
assert tpl.count(greet) == 1
lbl = f'style="padding:2px 10px 2px 0px;font-weight:bold;color:{M};white-space:nowrap;vertical-align:top"'
val = 'style="padding:2px 0px;vertical-align:top"'
to_block = f'''<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="border-collapse:separate;border:1px solid #e8cfcd;border-left:4px solid {GOLD};border-radius:6px;background-color:#faf4f3;margin:0px 0px 16px">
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
if not KEYNOTE:  # keynote email keeps the template's "Dear {{Title}} {{Full Name}}," with no paper block
    tpl = tpl.replace(greet, to_block + greet.replace("{{Title}} {{Full Name}}", "{{Fname}} {{Lname}}"))

# insert schedule + keynotes after the greeting/intro row, before the sign-off row
anchor = '    <p style="margin:18px 0px 2px">Sincerely yours,'
assert tpl.count(anchor) == 1
inserted = (section_bar("PROGRAMME AT A GLANCE")
            + schedule("Day 1 – Saturday, 19 December 2026 (Inaugural Day)", day1, "Venue (Academic Building 3)")
            + schedule("Day 2 – Sunday, 20 December 2026", day2, "Venue")
            + schedule_download()
            + section_bar("KEYNOTE SPEAKERS")
            + keynote_grid()
            + directions()
            + checkin()
            + '\n  <tr>\n  <td style="padding: 10px 24px 10px; line-height: 1.6;">\n')
tpl = tpl.replace(anchor, "  </td>\n  </tr>\n" + inserted + anchor)
open(out_path, "w", encoding="utf-8").write('<meta charset="utf-8">\n' + tpl)
print("ok", len(tpl))
