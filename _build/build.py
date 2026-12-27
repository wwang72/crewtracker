"""Builds the site. Run: SUPPORT_EMAIL=... python3 -I _build/build.py
Without SUPPORT_EMAIL the site keeps the contact link it already has."""
import os, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://crew-tracker.com/'
MAIL = os.environ.get('SUPPORT_EMAIL', '').strip()
if MAIL:
    CONTACT = f'<a href="mailto:{MAIL}">{MAIL}</a>'
else:
    CONTACT = re.search(r'<p>An app by CPP Automation Technology</p>(<a .*?</a>)', (ROOT / 'index.html').read_text())[1]

def head(title, desc, up, path=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<script>if(location.protocol==='http:'&&location.hostname.endsWith('crew-tracker.com'))location.replace('https:'+location.href.slice(5))</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}img/share.png"><meta property="og:url" content="{SITE}{path}"><meta property="og:type" content="website">
<link rel="icon" href="{up}img/icon.png">
<link rel="stylesheet" href="{up}style.css">
</head>'''

def bar(up):
    h = up or './'
    return f'''<header><a class="logo" href="{h}"><img src="{up}img/icon.png" alt="" width="36" height="36">CrewTracker</a>
<nav><a href="{h}#how">How it works</a><a href="{h}#privacy">Privacy</a><a href="{h}#help">Help</a></nav></header>'''

def foot(up):
    return f'''<footer class="band"><div class="in">
<div><b>CrewTracker</b><p>An app by CPP Automation Technology</p>{CONTACT}</div>
<nav><a href="{up}privacy/">Privacy policy</a><a href="{up}terms/">Terms of service</a><a href="{up}delete-account/">Delete your account</a></nav>
</div></footer>
</body></html>
'''

PIN = 'M0,0C0,0 -26,-30 -26,-52A26,26 0 1 1 26,-52C26,-30 0,0 0,0ZM0,-62a10,10 0 1 0 .01,0Z'
SCENE = f'''<svg class="scene" viewBox="0 0 1440 340" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<path d="M0 190h90v-50h110v70h80v-90h120v60h140v-40h100v80h130v-60h90v40h140v-70h120v50h150v-80h90v60h80v200H0Z" fill="#0f6c5b"/>
<g stroke="#084a3e" stroke-width="7" fill="none"><path d="M560 300V38M540 300V38M430 60h330M540 38l10-26 10 26M550 12 440 58M550 12 750 58"/><path d="M700 60v66" stroke-width="3"/></g>
<path d="M430 60h36v26h-36z" fill="#084a3e"/><path d="M668 126h64v12h-64z" fill="#ffc24b"/>
<path d="M130 300V130h190v170z" fill="#cde9e1"/><path d="M250 300V130h70v170z" fill="#a4d2c6"/>
<path d="M150 152h30v30h-30zM196 152h30v30h-30zM150 200h30v30h-30zM268 152h34v30h-34zM268 200h34v30h-34z" fill="#0b5d4e"/>
<path d="M200 250h40v50h-40z" fill="#ffc24b"/>
<path d="M392 300V178M462 300V178M532 300V178M602 300V178M388 182h218M388 240h218" stroke="#cde9e1" stroke-width="8" fill="none"/>
<path d="M0 296h1440v44H0z" fill="#07392f"/>
<ellipse cx="225" cy="306" rx="210" ry="22" fill="none" stroke="#ffc24b" stroke-width="4" stroke-dasharray="14 11"/>
<path transform="translate(225 122)" d="{PIN}" fill="#fff" fill-rule="evenodd"/>
</svg>'''

RING = '<ellipse cx="225" cy="178" rx="102" ry="15" fill="none" stroke="#ffc24b" stroke-width="4" stroke-dasharray="11 9"/>'
def step(more):
    return f'''<svg viewBox="0 0 340 220" aria-hidden="true"><rect width="340" height="220" fill="#0b5d4e"/><path d="M0 170h340v50H0z" fill="#07392f"/>
<path d="M190 170V84h90v86z" fill="#cde9e1"/><path d="M246 170V84h34v86z" fill="#a4d2c6"/><path d="M204 100h16v16h-16zM204 126h16v16h-16zM256 100h14v16h-14zM256 126h14v16h-14z" fill="#0b5d4e"/>
{RING}{more}</svg>'''
def man(x):
    return f'<g transform="translate({x} 184)"><path d="M-13 0v-34a13 13 0 0 1 26 0V0z" fill="#fff"/><circle cy="-58" r="11" fill="#f0b48a"/><path d="M-14-60a14 14 0 0 1 28 0z" fill="#ffc24b"/></g>'
def clock(t):
    return f'<rect x="24" y="24" width="112" height="44" rx="22" fill="#fff"/><text x="80" y="53" text-anchor="middle" font-family="Archivo,Arial" font-weight="700" font-size="20" fill="#0b5d4e">{t}</text>'

HOME = head('CrewTracker: work hours that log themselves', 'Employee time tracking for small crews. CrewTracker logs work hours when people arrive at and leave your job sites.', '') + f'''
<body>
<div class="hero">{bar('')}
<div class="in"><div class="words"><h1>Work hours that log themselves</h1>
<p>CrewTracker starts the clock when your crew arrives at a job site and stops it when they leave. No paper timesheets to chase.</p>
<a class="btn" href="#how">See how it works</a><span class="soon">Coming soon to Google Play</span></div>
<div class="phone"><img src="img/time.png" width="1080" height="2400" alt="The boss's screen in CrewTracker, showing a worker's hours for the week, grouped by location"></div></div>
{SCENE}</div>
<main>
<section class="band" id="how"><div class="in"><h2>Set up your job sites once</h2>
<ol class="steps">
<li>{step(f'<path transform="translate(225 80) scale(.8)" d="{PIN}" fill="#fff" fill-rule="evenodd"/>')}<h3>Add your job sites</h3><p>The boss adds each work location and shares a team code with the crew.</p></li>
<li>{step(man(150) + clock('8:02 AM'))}<h3>Arrive, and time starts</h3><p>When a worker comes within about 100 metres, their time starts, even with the app closed.</p></li>
<li>{step(man(70) + clock('4:31 PM'))}<h3>Leave, and it stops</h3><p>The visit is saved under the right person, day and location.</p></li>
</ol></div></section>
<section class="band mint"><div class="in">
<div class="duo"><div><h2>For bosses: the week at a glance</h2><ul class="list">
<li><b>Hours by person and location</b>See who worked where, and for how long.</li>
<li><b>Export to Excel</b>Take a week's hours with you for payroll.</li>
<li><b>Corrections on record</b>Fix a wrong time and keep a history of what changed.</li>
<li><b>Admins to help you</b>Let someone you trust check the team's hours too.</li></ul></div>
<div class="phone"><img loading="lazy" src="img/people.png" width="1080" height="2400" alt="The People screen, with the team code and three workers"></div></div>
<div class="duo"><div class="phone"><img loading="lazy" src="img/worker.png" width="1080" height="2400" alt="A worker's screen, clocked in, with their own hours for the week"></div>
<div><h2>For workers: your own hours, always there</h2><ul class="list">
<li><b>See your own time</b>Every visit is there, with its start and end.</li>
<li><b>Clock in and out yourself</b>Or add time later if you forgot.</li>
<li><b>Note what you worked on</b>A short line for each visit is enough.</li>
<li><b>Get a reminder</b>If you clocked in by hand and forget to clock out, the app tells you.</li></ul></div></div>
</div></section>
<section class="band deep" id="privacy"><div class="in"><h2>Clear about what the boss can see</h2>
<div class="sees"><div class="yes"><h3>The boss sees</h3><ul><li>When you arrive at and leave the team's locations</li><li>Time you add yourself, your notes and your corrections</li><li>Your name and email address</li></ul></div>
<div class="no"><h3>The boss doesn't see</h3><ul><li>Where you are at other times</li><li>The route you take</li><li>Time you logged on your own, outside the team</li></ul></div></div>
<p>To do this, the app uses location even when it's closed. Workers choose to join a team and to allow location, a notification shows while time logging is on in a team, and they can sign out or leave the team at any time. <a href="privacy/">Read the privacy policy</a></p></div></section>
<section class="band" id="help"><div class="in faq"><div><h2>Questions</h2><p class="soft" style="margin-top:14px">Need something else? {CONTACT}</p></div><div>
<details open><summary>How do workers join my team?</summary><p>They install the app, create an account and confirm their email. Then they enter your team code and are in your team right away.</p></details>
<details><summary>Can I use it without a team?</summary><p>Yes. Everyone starts on their own, with private locations and hours. You can join or create a team later.</p></details>
<details><summary>Time isn't starting by itself. What can I do?</summary><p>In your phone's settings, set location for CrewTracker to "Allow all the time" and keep precise location on. Also turn on Google Location Accuracy. The app shows a red card when something is missing.</p></details>
<details><summary>Does it work on iPhone?</summary><p>No, CrewTracker is for Android phones only.</p></details>
<details><summary>How do I delete my account?</summary><p>In the app, tap the three dots at the top right and choose "Delete account". You can also ask by email. <a href="delete-account/">See what is deleted</a></p></details>
</div></div></section>
</main>
''' + foot('')
(ROOT / 'index.html').write_text(HOME)

for slug, title, desc in (('terms', 'CrewTracker terms of service', 'The rules for using CrewTracker, for bosses and workers.'),
                          ('privacy', 'CrewTracker privacy policy', 'What CrewTracker collects, who can see it and how to have it deleted.'),
                          ('delete-account', 'Delete your CrewTracker account', 'How to delete your CrewTracker account, and what is deleted.')):
    (ROOT / slug).mkdir(exist_ok=True)
    body = (ROOT / '_build' / f'{slug}.html').read_text().replace('{{CONTACT}}', CONTACT)
    (ROOT / slug / 'index.html').write_text(head(title, desc, '../', slug + '/') + f'\n<body class="doc"><div class="top">{bar("../")}</div><div class="page"><main>{body}</main></div>' + foot('../'))
print('Built. Contact address:', 'new' if MAIL else 'kept')
