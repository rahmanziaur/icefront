import sys, html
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


tpl = open(sys.argv[2], encoding="utf-8").read()
intro = ('<p style="margin:0px 0px 12px">We are delighted to share the brief schedule of <b>ICEFronT 2026</b>, to be held on '
         '19–20 December 2026 at MBSTU, Tangail. The programme for both days and our distinguished keynote speakers are given below.</p>')
assert tpl.count("<p style=\"margin:0px 0px 12px\">//To be completed</p>") == 1
tpl = tpl.replace("<p style=\"margin:0px 0px 12px\">//To be completed</p>", intro)

# insert schedule + keynotes after the greeting/intro row, before the sign-off row
anchor = '    <p style="margin:18px 0px 2px">Sincerely yours,'
assert tpl.count(anchor) == 1
inserted = (section_bar("PROGRAMME AT A GLANCE")
            + schedule("Day 1 – Saturday, 19 December 2026 (Inaugural Day)", day1, "Venue (Academic Building 3)")
            + schedule("Day 2 – Sunday, 20 December 2026", day2, "Venue")
            + '<tr><td style="padding:6px 16px 16px;font-size:10px;color:#777777">Highlighted rows are plenary and keynote sessions.</td></tr>'
            + section_bar("KEYNOTE SPEAKERS")
            + keynote_grid()
            + '\n  <tr>\n  <td style="padding: 10px 24px 10px; line-height: 1.6;">\n')
tpl = tpl.replace(anchor, "  </td>\n  </tr>\n" + inserted + anchor)
open(out_path, "w", encoding="utf-8").write('<meta charset="utf-8">\n' + tpl)
print("ok", len(tpl))
