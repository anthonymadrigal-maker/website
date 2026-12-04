from PIL import Image
import html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape

def ratio(path):
    with Image.open(os.path.join(ROOT, path)) as im:
        return round(im.size[0] / im.size[1], 3)

def head(title, desc, prefix):
    return f'''<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2316140f'/%3E%3Ctext x='32' y='43' font-family='Arial' font-weight='800' font-size='28' text-anchor='middle' fill='%23f4f1ea'%3EAM%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}css/style.css">
</head>
'''

def header(prefix, current, dark=False):
    def cur(n): return ' aria-current="page"' if n == current else ''
    return f'''<header class="site-header{' on-dark' if dark else ''}">
  <div class="wrap">
    <a class="brand" href="{prefix}index.html">Anthony Madrigal</a>
    <nav class="nav" aria-label="Main">
      <a href="{prefix}index.html#projects"{cur('projects')}>Projects</a>
      <a href="{prefix}index.html#experience">Experience</a>
      <a href="{prefix}index.html#contact">Contact</a>
    </nav>
  </div>
</header>
'''

def contact(prefix):
    return f'''<footer class="contact" id="contact">
  <div class="wrap">
    <p class="mono" style="color:var(--on-dark-2)">Contact</p>
    <h2 class="reveal">Say hello</h2>
    <p class="lede reveal">Questions about a project, internships, or anything else? I'd love to hear from you.</p>
    <div class="links reveal">
      <a class="btn" href="mailto:anthony.madrigal@usc.edu">anthony.madrigal@usc.edu <span class="arrow">→</span></a>
      <a class="btn ghost" href="https://www.linkedin.com/in/madrigalanthony" target="_blank" rel="noopener">LinkedIn ↗</a>
    </div>
    <div class="foot mono">
      <span>© <span id="yr">2026</span> Anthony Madrigal</span>
      <a href="#top" style="text-decoration:none">Back to top ↑</a>
    </div>
  </div>
</footer>
<script>document.getElementById('yr').textContent = new Date().getFullYear();</script>
<script src="{prefix}js/main.js"></script>
</body>
</html>
'''

def gallery(items, prefix, cls=''):
    if len(items) == 1: cls += ' single'
    out = [f'<div class="gallery {cls} reveal">']
    for path, cap in items:
        r = ratio(path)
        out.append(f'  <figure style="--r:{r}"><img src="{prefix}{path}" alt="{E(cap)}" loading="lazy" decoding="async"><figcaption>{E(cap)}</figcaption></figure>')
    out.append('</div>')
    return '\n'.join(out)

# ---------------------------------------------------------------------------
# Projects data
# ---------------------------------------------------------------------------
PROJECTS = [
    dict(slug='dr-pepper-can', title='Automated Dr. Pepper Can', short='43" Self-Opening Soda Can',
         cover='images/can/final.jpg',
         blurb='A 43-inch tall, self-opening Dr. Pepper can that I designed, wired, coded, built and filmed in 20 days for a scholarship application.',
         tags=['SolidWorks', 'Arduino', '3D printing', 'Laser cutting']),
    dict(slug='filament-recycler', title='3D Print Filament Recycler', short='3D Print Recycler',
         cover='images/recycler/shredder-assembled.jpg',
         blurb='The project that started it all. A machine to recycle failed 3D prints, designed from scratch and now carried on by the STEMbassadors makerspace.',
         tags=['SolidWorks', 'Fiber laser', 'Design for manufacturing']),
    dict(slug='nerf-turret', title='Arduino Nerf Turret', short='Arduino Nerf Turret',
         cover='images/turret/turret.jpg',
         blurb='A high school build. A Bluetooth Nerf turret, aimed and fired from a phone app I made in MIT App Inventor.',
         tags=['Arduino', 'Bluetooth', 'MIT App Inventor', 'Prototyping']),
]

# Team projects. Each one says what the team built and what my part was.
GROUP = [
    dict(slug='andromeda', title='Andromeda', short='30 lb Combat Robot',
         cover='images/andromeda/iso-forks.jpg', team='USC ARC', role='Pocketing design and FEA lead',
         blurb='A 30 pound vertical spinner combat robot for USC\'s Advanced Robotic Combat team. I designed the pocketing on its weapon uprights and front rails and set up the FEA studies that tested how much material could safely come out.',
         tags=['SolidWorks Simulation', 'FEA', 'Lightweighting', 'Team project']),
    dict(slug='wisp', title='Wisp', short='Indoor Drone Swarm',
         cover='images/wisp/drone-thumb.jpg', cover_photo=True, team='Terra Labs', role='Mechanical design and system sizing',
         blurb='A swarm of small autonomous indoor drones built to light up an interactive experience. I led the mechanical design and the sizing math behind weight, power, motors and flight time.',
         tags=['Mechanical design', 'Thrust to weight', 'Drones', 'Team project']),
]

# ---------------------------------------------------------------------------
# Home page
# ---------------------------------------------------------------------------
def build_home():
    p = ''
    can, rec, tur = PROJECTS
    rows = []
    for i, pr in enumerate(PROJECTS[1:], start=2):
        chips = ''.join(f'<span class="chip">{E(t)}</span>' for t in pr['tags'])
        rows.append(f'''      <a class="project-row reveal" href="projects/{pr['slug']}.html">
        <span class="num mono">0{i}</span>
        <div>
          <h3>{E(pr['title'])}</h3>
          <p>{E(pr['blurb'])}</p>
          <div class="chip-list">{chips}</div>
        </div>
        <div class="thumb"><img src="{pr['cover']}" alt="{E(pr['title'])}" loading="lazy"></div>
      </a>''')
    group_rows = []
    for i, pr in enumerate(GROUP, start=1):
        chips = ''.join(f'<span class="chip">{E(t)}</span>' for t in pr['tags'])
        group_rows.append(f'''      <a class="project-row reveal" href="projects/{pr['slug']}.html">
        <span class="num mono">0{i}</span>
        <div>
          <p class="role mono">{E(pr['team'])} · My role · {E(pr['role'])}</p>
          <h3>{E(pr['title'])}</h3>
          <p>{E(pr['blurb'])}</p>
          <div class="chip-list">{chips}</div>
        </div>
        <div class="thumb{'' if pr.get('cover_photo') else ' cad'}"><img src="{pr['cover']}" alt="{E(pr['title'])}" loading="lazy"></div>
      </a>''')
    # (logo file, name, website). Logos with a website open it in a new tab.
    logos = [('deepshard', 'Deepshard Inc.', 'https://x.com/itsalltruffles'),
             ('idea-center', 'IDEA Center', 'https://www.ideacentervta.com/'),
             ('evolvent-design', 'Evolvent Design', 'https://evolventdesign.com'),
             ('navfac-exwc', 'NAVFAC EXWC', 'https://exwc.navfac.navy.mil'),
             ('usc-arc', 'USC ARC', 'https://www.usc-arc.com/'),
             ('terra-labs', 'Terra Labs', 'https://www.uscterralabs.com/'),
             ('usc', 'USC', 'https://www.usc.edu'),
             ('oxnard-college', 'Oxnard College', 'https://www.oxnardcollege.edu'),
             ('namru-sa', 'NAMRU San Antonio', 'https://www.med.navy.mil/Navy-Medicine-Research-and-Development-Command/R-D-Commands/Naval-Medical-Research-Unit-San-Antonio/')]
    def logo_item(f, n, url):
        # Linked logos get empty alt text because the link's aria-label already names them
        alt = '' if url else f'{E(n)} logo'
        mark = (f'<img src="images/logos/{f}.png" alt="{alt}" loading="lazy">' if f
                else f'<span class="wordmark">{E(n.replace(" Inc.", ""))}</span>')
        if url:
            return (f'        <a class="logo-link" href="{E(url)}" target="_blank" rel="noopener" aria-label="{E(n)} website (opens in a new tab)">'
                    f'<figure>{mark}<figcaption class="mono">{E(n)} <span class="ext" aria-hidden="true">↗</span></figcaption></figure></a>')
        return f'        <figure>{mark}<figcaption class="mono">{E(n)}</figcaption></figure>'
    logo_html = '\n'.join(logo_item(*l) for l in logos)

    page = head('Anthony Madrigal | Engineering Portfolio',
                'Engineering student at USC. Projects in mechanical design, electronics and rapid prototyping.', p)
    page += '<body id="top">\n' + header(p, 'home') + f'''
<main>
  <section class="home-hero">
    <div class="wrap">
      <div>
        <p class="kicker mono reveal">Engineering student · USC</p>
        <h1 class="reveal">Anthony<span>Madrigal</span></h1>
        <p class="lede reveal">I design, build and code physical things, from CAD to the final bolt. Each project here is told as a story, starting with the idea and following it through the build to what came out the other side.</p>
        <div class="actions reveal">
          <a class="btn" href="#projects">See the projects <span class="arrow">↓</span></a>
          <a class="btn ghost" href="#contact">Get in touch</a>
        </div>
      </div>
      <div class="hero-stack reveal">
        <a class="a" href="projects/dr-pepper-can.html"><figure><img src="images/can/scale.jpg" alt="Anthony with the finished 43-inch Dr. Pepper can"><span class="tag mono">43" Dr. Pepper can</span></figure></a>
        <a class="b" href="projects/dr-pepper-can.html"><figure><img src="images/can/cad-frame.jpg" alt="SolidWorks model of the Dr. Pepper can's frame"><span class="tag mono">SolidWorks frame</span></figure></a>
      </div>
    </div>
    <div class="scroll-cue mono">Scroll</div>
  </section>

  <section class="section" id="projects" style="padding-top:2rem">
    <div class="wrap">
      <div class="section-head reveal">
        <h2>Projects</h2>
        <span class="mono">{len(PROJECTS)} builds · newest first</span>
      </div>

      <a class="featured reveal" href="projects/{can['slug']}.html">
        <div class="media"><img src="images/can/hero.jpg" alt="The finished Dr. Pepper can in the makerspace"></div>
        <div class="body">
          <div>
            <p class="label mono">01 · Featured build</p>
            <h3>{E(can['title'])}</h3>
            <p>{E(can['blurb'])}</p>
          </div>
          <div>
            <div class="stats">
              <div><b>43"</b><span>tall</span></div>
              <div><b>20</b><span>days, start to finish</span></div>
              <div><b>5</b><span>step automated cycle</span></div>
            </div>
            <p class="go" style="margin:2rem 0 0;color:var(--on-dark)">Read the story <span class="arrow">→</span></p>
          </div>
        </div>
      </a>

      <div style="margin-top:2rem">
{chr(10).join(rows)}
      </div>
    </div>
  </section>

  <section class="section" id="group" style="padding-top:0">
    <div class="wrap">
      <div class="section-head reveal">
        <h2>Group projects</h2>
        <span class="mono">Team builds · my role in each</span>
      </div>
{chr(10).join(group_rows)}
    </div>
  </section>

  <section class="band" aria-label="Workbench">
    <img src="images/home/workbench.jpg" alt="" loading="lazy">
    <div class="wrap"><blockquote class="reveal">Years in a makerspace taught me that the fastest way to learn something is to build it.</blockquote></div>
  </section>

  <section class="section" id="experience">
    <div class="wrap">
      <div class="section-head reveal">
        <h2>Where I've learned &amp; worked</h2>
        <span class="mono">Schools · labs · teams</span>
      </div>
      <div class="logos reveal">
{logo_html}
      </div>
    </div>
  </section>
</main>
''' + contact(p)
    open(f'{ROOT}/index.html', 'w').write(page)

# ---------------------------------------------------------------------------
# Project page template
# ---------------------------------------------------------------------------
def build_project(pr, hero_img, lede, stats, chapters, finale, nxt, team=None, hero_cad=False):
    p = '../'
    rail = '\n'.join(f'        <li><a href="#{c["id"]}"><small>{i:02d}</small>{E(c["nav"])}</a></li>' for i, c in enumerate(chapters, 1))
    team_html = ''
    if team:
        team_html = '\n        <div class="team reveal">' + ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in team) + '</div>'
    stat_html = ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in stats)
    body = '\n'.join(c['html'] for c in chapters)
    fin = ''
    if finale:
        fin = f'''
      <section class="finale reveal" aria-label="Final result">
        <img src="{p}{finale['img']}" alt="{E(finale['alt'])}" loading="lazy">
        <div class="body">
          <p class="mono" style="color:var(--accent-2)">The result</p>
          <h2>{E(finale['title'])}</h2>
          <p>{finale['text']}</p>
        </div>
      </section>'''
    page = head(f"{pr['title']} | Anthony Madrigal", pr['blurb'], p)
    page += '<body id="top" class="project">\n<div class="read-progress" aria-hidden="true"></div>\n' + header(p, 'projects', dark=True) + f'''
<main>
  <section class="p-hero">
    <div class="wrap">
      <div>
        <p class="crumbs mono reveal"><a href="{p}index.html#{'group' if team else 'projects'}">← All projects</a></p>
        <h1 class="reveal">{E(pr['title'])}</h1>
        <p class="lede reveal">{lede}</p>
        <div class="stats reveal">{stat_html}</div>{team_html}
      </div>
      <div class="media reveal{' cad' if hero_cad else ''}"><img src="{p}{hero_img}" alt="{E(pr['title'])}"></div>
    </div>
    <a class="story-cue" href="#{chapters[0]['id']}"><span>Scroll to read the full story</span><span class="chev" aria-hidden="true">↓</span></a>
  </section>

  <div class="wrap">
    <div class="story">
      <aside class="rail" aria-label="Chapters">
        <ol>
          <span class="progress" aria-hidden="true"></span>
{rail}
        </ol>
      </aside>
      <div>
{body}
{fin}
      </div>
    </div>

    <a class="next" href="{nxt['slug']}.html">
      <div><p class="mono">Next project</p><h3>{E(nxt['title'])}</h3></div>
      <span class="circle" aria-hidden="true">→</span>
    </a>
  </div>
</main>
''' + contact(p)
    os.makedirs(f'{ROOT}/projects', exist_ok=True)
    open(f'{ROOT}/projects/{pr["slug"]}.html', 'w').write(page)

def chapter(id, nav, eyebrow, title, inner):
    return dict(id=id, nav=nav, html=f'''        <section class="chapter" id="{id}">
          <p class="eyebrow mono reveal">{eyebrow}</p>
          <h2 class="reveal">{title}</h2>
{inner}
        </section>''')

P = '../'

# --- Dr Pepper can ---------------------------------------------------------
can_chapters = [
    chapter('why', 'The challenge', 'Chapter 01 · Why', 'A scholarship, a soda can, and 20 days.', f'''          <p class="text big reveal">As part of a scholarship application I made a 43-inch tall, self-opening Dr. Pepper can.</p>
          <div class="split" style="margin-top:2.5rem">
            <div class="text reveal">
              <p>Thanks to years I dedicated at a makerspace independently learning, rapidly prototyping and helping others start projects from scratch, I completed the project ideation, CAD, coding, wiring, fabrication, sourcing of materials and components, assembly and cosmetics all within <strong>20 days</strong>.</p>
              <p>My initial idea was a fully refrigerated custom unit, but with 20 days on the line I had to make sure I had an MVP for my video, especially since you can't tell temperature from a video.</p>
            </div>
{gallery([('images/can/scale.jpg', 'For scale')], P)}
          </div>'''),
    chapter('how', 'How it works', 'Chapter 02 · How it works', 'Press the tab. The can does the rest.', f'''          <div class="split">
            <ol class="steps reveal">
              <li><div><b>Press the pull tab</b>Pressing the tab down clicks a limit switch, placed where a pushed-down tab would normally touch the lid.</div></li>
              <li><div><b>The servo opens the can</b>A servo mounted under the lid, with two arms linked to the opening tab, slowly pulls it open.</div></li>
              <li><div><b>The tab follows along</b>An elastic connector joins the pull tab to the opening tab, and the pull tab is hinged at the opening's edge, so it moves with it just like a real can opening itself.</div></li>
              <li><div><b>The elevator rises</b>Once the servo reaches a set angle, an internal rack-and-pinion elevator driven by a DC motor lifts a can up and out of the opening.</div></li>
              <li><div><b>Reset</b>After a few seconds it lowers until it hits a second limit switch. Only then does the servo return to its starting position.</div></li>
            </ol>
            <div class="sticky">
{gallery([('images/can/inside.jpg', 'Looking down into the mechanism')], P)}
            </div>
          </div>'''),
    chapter('video', 'The video', 'Chapter 03 · Video submission', 'See it in action.', f'''          <div class="video reveal">
            <button type="button" data-yt="c0I0LvTEppc" aria-label="Play the Dr. Pepper can video submission">
              <img src="{P}images/can/video-poster.jpg" alt="" loading="lazy">
              <span class="play" aria-hidden="true"></span>
            </button>
          </div>
          <p class="mono reveal" style="margin-top:1rem;color:var(--ink-3)"><a href="https://youtu.be/c0I0LvTEppc" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>'''),
    chapter('planning', 'Planning & CAD', 'Chapter 04 · Planning', 'Measuring a real can, then modeling every part.', f'''          <div class="text reveal"><p>The first step was to take measurements from a real can and begin to model each part in SolidWorks, including the lid and its mechanism, the shoulders, the laser-cut frame, and the brackets holding the motors.</p></div>
{gallery([('images/can/modeling.jpg', 'Modeling in SolidWorks'), ('images/can/cad-assembly.jpg', 'Frame assembly')], P)}
          <p class="gallery-label mono reveal">The lid</p>
{gallery([('images/can/cad-lid.jpg', 'Lid'), ('images/can/cad-lid-top.jpg', 'Lid, top'), ('images/can/cad-lid-opening.jpg', 'Lid opening'), ('images/can/cad-lid-underside.jpg', 'Lid underside mounts')], P, 'cad')}
          <p class="gallery-label mono reveal">Frame &amp; mechanism</p>
{gallery([('images/can/cad-frame.jpg', 'Frame'), ('images/can/cad-shoulder.jpg', 'Shoulder section'), ('images/can/cad-ring.jpg', 'Interlocking ring'), ('images/can/cad-rib.jpg', 'Rib'), ('images/can/cad-rod.jpg', 'Rod'), ('images/can/cad-servo-arm.jpg', 'Servo arm'), ('images/can/cad-bracket.jpg', 'Motor bracket')], P, 'cad')}'''),
    chapter('manufacturing', 'Manufacturing', 'Chapter 05 · Manufacturing', 'Print, putty, sand, paint. Repeat.', f'''          <div class="text reveal">
            <p>The complex geometry was 3D printed, namely the lid, shoulders and the bottom. To get rid of layer lines, red automotive putty was applied to the seams formed by gluing the printed parts together. The putty was then sanded down and sprayed with silver reflective spray paint.</p>
            <p>The frame of the can was made out of ¼" plywood that I cut on a CO₂ laser, with rings and ribs designed to interlock with each other.</p>
          </div>
          <p class="gallery-label mono reveal">The lid</p>
{gallery([('images/can/printed-parts.jpg', 'Printed parts'), ('images/can/putty.jpg', 'Automotive putty on the seams'), ('images/can/printed-lid.jpg', 'Printed lid'), ('images/can/painted-lid.jpg', 'Sanded and painted'), ('images/can/pull-tab.jpg', 'Pull tab'), ('images/can/lid-internals.jpg', 'Lid internals')], P)}
          <p class="gallery-label mono reveal">Finishing</p>
{gallery([('images/can/sanding-station.jpg', 'Outdoor sanding and painting station'), ('images/can/respirator.jpg', 'Suited up for spray paint')], P)}
          <p class="gallery-label mono reveal">The frame</p>
{gallery([('images/can/laser-ring.jpg', 'Laser-cut ring'), ('images/can/frame.jpg', 'Interlocking plywood frame'), ('images/can/frame-lid.jpg', 'Frame with lid'), ('images/can/frame-inside.jpg', 'Inside the frame'), ('images/can/wrapping-body.jpg', 'Fitting the sheet-metal body'), ('images/can/wrapped.jpg', 'Wrapping the body')], P)}'''),
    chapter('electronics', 'Electronics & code', 'Chapter 06 · Electronics, code & video', 'Built to survive a power cut.', f'''          <div class="split">
            <div class="text reveal">
              <p>The code was written so the entire system could be powered off at any point and it resets itself as soon as the Arduino receives power again.</p>
              <p>The outline of the video was written on a whiteboard the day of the shoot. The whole video was shot in one full day, and thanks to my friend Leo, editing took just one more.</p>
            </div>
            <div class="bom reveal" style="margin:0">
              <div><b>Arduino Uno</b><span>Controller</span></div>
              <div><b>L298N</b><span>Motor driver</span></div>
              <div><b>Buck converter</b><span>Power</span></div>
              <div><b>DC motor</b><span>Elevator</span></div>
              <div><b>Servo</b><span>Lid opener</span></div>
              <div><b>2× limit switch</b><span>Tab + home</span></div>
            </div>
          </div>
          <p class="mono reveal" style="color:var(--ink-3);margin-top:1rem">All powered from a single 9 V, 2.5 A supply.</p>
{gallery([('images/can/electronics.jpg', 'Electronics on the bench'), ('images/can/electronics-inside.jpg', 'Electronics mounted inside the can'), ('images/can/code.jpg', 'Arduino code'), ('images/can/whiteboard.jpg', 'Video outline on the whiteboard'), ('images/can/video-shoot.jpg', 'Shooting the video')], P)}'''),
]
build_project(PROJECTS[0], 'images/can/hero.jpg',
    'A 43-inch tall, self-opening soda can, taken from idea to finished video in 20 days.',
    [('43"', 'tall'), ('20', 'days'), ('5', 'step automated cycle')], can_chapters,
    dict(img='images/can/final.jpg', alt='The finished Dr. Pepper can', title='Done in 20 days.',
         text='Ideation, CAD, coding, wiring, fabrication, sourcing, assembly and cosmetics. One person, one deadline, one very large can.'),
    PROJECTS[1])

# --- Recycler ----------------------------------------------------------------
rec_chapters = [
    chapter('why', 'The spark', 'Chapter 01 · The spark', '“Why not recycle it?”', f'''          <p class="text reveal">I was set on getting involved in every STEM opportunity I could find. I joined the clubs and went to the workshops, but none of them felt very impactful, so I decided to start a project of my own.</p>
          <p class="text big reveal" style="margin-top:1.5rem">Then one day I was 3D printing the frame for a DC motor I was designing. The print failed, and the people running the workshop threw it straight in the trash.</p>
          <div class="text reveal" style="margin-top:2rem">
            <p>That's when the lightbulb went off. After some digging, I found out you can't just put failed prints in the recycling bin. So that became my project. I would build a machine that recycles failed 3D prints. It would build my skills and help the environment at the same time.</p>
            <p>The catch was that I was starting with <strong>zero practical engineering experience</strong>, so it was a big thing to take on.</p>
          </div>'''),
    chapter('concept', 'The makerspace', 'Chapter 02 · Finding the makerspace', 'I knew what I wanted to build. I didn\'t know how.', f'''          <div class="text reveal">
            <p>My original plan was to start a non-profit for recycling. I knew what I wanted to do, but I didn't have a fully fleshed out plan or any of the skills to make it happen. That included CAD.</p>
            <p>So while the project was still just an idea, I went looking for a place that could give me advice. That search led me to the makerspace (STEMbassadors / IDEA Center), where I got heavily involved and learned the skills I needed for this project and every one after it.</p>
            <p>Once I learned CAD there, I modeled my first concept part by part, with blades, spacers, walls and a base plate.</p>
          </div>''' + '\n' +
        '          <p class="gallery-label mono reveal">First concept</p>\n' +
        gallery([('images/recycler/early-iso.jpg', 'Isometric view'), ('images/recycler/early-front.jpg', 'Front view'), ('images/recycler/early-top.jpg', 'Top view'), ('images/recycler/early-right.jpg', 'Right view')], P, 'cad') + '\n' +
        '          <p class="gallery-label mono reveal">Parts</p>\n' +
        gallery([('images/recycler/early-blade.jpg', 'Blade'), ('images/recycler/early-spacer.jpg', 'Spacer'), ('images/recycler/early-wall-quarter.jpg', '1/4" wall'), ('images/recycler/early-wall-five-eighths.jpg', '5/8" wall'), ('images/recycler/early-baseplate.jpg', 'Base plate')], P, 'cad')),
    chapter('design', 'Final design', 'Chapter 03 · Final design', 'Every part, designed by me.', f'''          <div class="split">
            <div class="text reveal">
              <p>I did all of the design work myself in SolidWorks. The full recycler is planned as three stages that take failed prints and support material all the way back to usable filament. The dual shaft shredder is the first stage, and it is the one I built.</p>
            </div>
            <ol class="steps reveal">
              <li><div><b>Shred</b>A dual shaft shredder with hooked blades tears large failed prints into small fragments.</div></li>
              <li><div><b>Granulate</b>Rotating knives cut against stationary bed knives over a curved perforated screen, bringing particles down to 5 mm or smaller.</div></li>
              <li><div><b>Extrude</b>The granulated PLA is melted and pulled into new filament.</div></li>
            </ol>
          </div>''' + '\n' +
        gallery([('images/recycler/cad-full-assembly.jpg', 'Full final assembly with motor, chain drive and shredder')], P, 'cad') + '\n' +
        '''          <p class="gallery-label mono reveal">Shredder specs</p>
          <div class="bom reveal" style="grid-template-columns:repeat(4,1fr);margin-top:1.25rem">
            <div><b>AR500 steel</b><span>Hooked cutting blades</span></div>
            <div><b>3.65 in</b><span>Blade outer diameter</span></div>
            <div><b>2.10 in</b><span>Spacer outer diameter</span></div>
            <div><b>3.00 in</b><span>Shaft center to center</span></div>
            <div><b>1 in keyed</b><span>Shafts</span></div>
            <div><b>UCFL205-16</b><span>Flange bearings</span></div>
            <div><b>About 1 HP</b><span>Repurposed hoist motor, 120 VAC, 8 A</span></div>
            <div><b>15T to 60T</b><span>Chain and sprocket drive</span></div>
          </div>
          <p class="gallery-label mono reveal">Trading speed for torque</p>
          <div class="split" style="margin-top:1.25rem">
            <div class="text reveal">
              <p>Shredding plastic takes high torque at low speed, not raw speed. Instead of buying an expensive industrial gearmotor, I repurposed the motor from an electric cable hoist (Pittsburgh Automotive 62854). Its built in gearbox puts out an estimated 60 to 70 RPM and 35 to 40 ft·lbf.</p>
              <p>A chain drive with a 15 tooth driving sprocket and a 60 tooth driven sprocket adds a <strong>4 to 1 reduction</strong>. That cuts the shaft speed to about 16 RPM and multiplies the torque by four. With an assumed 95% chain efficiency, the cutter shafts see about <strong>140 ft·lbf</strong>.</p>
              <p>The motor doesn't gain any horsepower. The sprockets trade rotational speed for torque through mechanical advantage, which puts more cutting force at every blade tooth, makes the motor less likely to stall, and lets the shredder take on thicker pieces.</p>
            </div>
            <div class="bom reveal" style="grid-template-columns:1fr;margin:0">
              <div><b>65 RPM · 37.5 ft·lbf</b><span>Hoist gearbox output (estimated)</span></div>
              <div><b>60 ÷ 15 = 4</b><span>Sprocket reduction</span></div>
              <div><b>16 RPM · 142 ft·lbf</b><span>At the cutter shafts, 95% chain efficiency</span></div>
            </div>
          </div>
          <div class="text reveal" style="margin-top:2rem">
            <p>Getting the blades to cut cleanly meant working through blade thickness, axial and radial clearances, manufacturing tolerances, shims, thrust bearings and shaft collars. The design is meant to be checked for shaft torsion, keyway shear and blade tooth bending, along with FEA, and the hoist's 20% duty cycle (2 minutes on, 8 off) sets how long it can run before it needs to cool.</p>
          </div>''' + '\n' +
        '          <p class="gallery-label mono reveal">Along the way</p>\n' +
        gallery([('images/recycler/cad-final.jpg', 'Shredder assembly'), ('images/recycler/cad-shredder.jpg', 'Shredder with motor')], P, 'cad')),
    chapter('build', 'Making it', 'Chapter 04 · Making it', 'Make what you can. Outsource what you can\'t.', f'''          <div class="split">
            <div class="text reveal">
              <p>Most of the metalwork was outsourced, including cutting the sheet metal and welding the parts together, since I don't have metalworking equipment.</p>
              <p>The shims I cut myself on a <strong>fiber laser</strong>.</p>
            </div>
            <div class="bom reveal" style="margin:0;grid-template-columns:1fr 1fr">
              <div><b>Design</b><span>All me, in SolidWorks</span></div>
              <div><b>Shims</b><span>Fiber laser, by me</span></div>
              <div><b>Sheet metal</b><span>Outsourced cutting</span></div>
              <div><b>Welding</b><span>Outsourced</span></div>
            </div>
          </div>''' + '\n' +
        '          <p class="gallery-label mono reveal">Parts</p>\n' +
        gallery([('images/recycler/parts-blades.jpg', 'Shredder blades'), ('images/recycler/parts-gears.jpg', 'Gears and hardware'), ('images/recycler/parts-bearings.jpg', 'Bearings')], P) + '\n' +
        '          <p class="gallery-label mono reveal">Cutting shims</p>\n' +
        gallery([('images/recycler/laser-cut.jpg', 'Cutting on the fiber laser'), ('images/recycler/spacer.jpg', 'Laser-cut shim'), ('images/recycler/keyed-part.jpg', 'Keyed shim'), ('images/recycler/cut-parts.jpg', 'Cut parts')], P) + '\n' +
        '          <p class="gallery-label mono reveal">Welding &amp; assembly</p>\n' +
        gallery([('images/recycler/welding.jpg', 'Welding'), ('images/recycler/plywood-base.jpg', 'Plywood base'), ('images/recycler/assembly-plate.jpg', 'Assembling the blade housing'), ('images/recycler/shredder-assembled.jpg', 'Shredder assembled'), ('images/recycler/shredder-built.jpg', 'Shredder with drive')], P)),
    chapter('now', 'Where it is now', 'Chapter 05 · Where it is now', 'From one person to an organization.', f'''          <div class="split">
            <div class="text reveal">
              <p>The recycler has mostly lived on the back burner, worked on in bursts whenever I had time. But it did something bigger than shred plastic. It led me to the makerspace and pushed me to grow the skills that made every other project possible.</p>
              <p>Now that I'm at USC, I've handed the project off to <strong>STEMbassadors</strong>, the non-profit makerspace, so their space can become a beacon of recycling for the community. What started as just me is now part of an organization.</p>
            </div>
{gallery([('images/recycler/extruder.jpg', 'The extrusion stage')], P)}
          </div>'''),
]
build_project(PROJECTS[1], 'images/recycler/shredder-built.jpg',
    'The project that started it all. A machine to recycle failed 3D prints, now carried on by the STEMbassadors makerspace.',
    [('0', 'experience at the start'), ('100%', 'designed by me'), ('140', 'ft·lbf of designed shaft torque')], rec_chapters,
    None, PROJECTS[2])

# --- Turret ----------------------------------------------------------------
tur_chapters = [
    chapter('why', 'The idea', 'Chapter 01 · Coming up with the idea', 'The guide gave me a parts list. Nothing else.', f'''          <p class="text big reveal">I started from an online Nerf turret guide, but it was outdated, covered the bare minimum, and had no information on how to program it.</p>
          <div class="text reveal" style="margin-top:2rem"><p>All it really provided was a materials list. The mechanism, the wiring, the code and the app were all things I had to research and work out myself.</p></div>'''),
    chapter('design', 'Design', 'Chapter 02 · Creation', 'Planned on paper, built in cardboard.', f'''          <div class="split">
            <div class="text reveal">
              <p>Before building anything, I drew every part <strong>to scale</strong> so everything was planned out ahead of time, including the base mount, the magazine, and the mounts for the DC motors, the continuous 360° servo and the 180° servo.</p>
              <p>The prototype was built from cardboard, which kept it fast and cheap to iterate on, even if cardboard doesn't always come out as intended.</p>
            </div>
            <ol class="steps reveal">
              <li><div><b>Spin up</b>Two DC motors spin in opposite directions to act as flywheels.</div></li>
              <li><div><b>Feed</b>A servo pushes a dart from the magazine into the spinning motors.</div></li>
              <li><div><b>Launch</b>The flywheels grip the dart and fire it out.</div></li>
            </ol>
          </div>
          <p class="gallery-label mono reveal">Plans &amp; first parts</p>
{gallery([('images/turret/creation.jpg', 'To-scale drawings and the planned model'), ('images/turret/base.jpg', 'Base'), ('images/turret/mount.jpg', 'Mount'), ('images/turret/magazine.jpg', 'Magazine (before DC motors)'), ('images/turret/flywheels.jpg', 'Servo feeding a dart into the flywheels')], P)}'''),
    chapter('problems', 'Problems & fixes', 'Chapter 03 · Problems', 'The first version didn\'t work.', f'''          <div class="split">
            <div class="reveal">
              <p class="mono" style="color:var(--accent-2);margin-bottom:1rem">What went wrong</p>
              <ol class="steps">
                <li><div><b>Both servos on the same side</b>The layout put both servo motors next to each other.</div></li>
                <li><div><b>Blocked pusher</b>The motor that pushes out the darts was physically blocked.</div></li>
                <li><div><b>Weight &amp; stability</b>Poor weight distribution made the whole turret unstable.</div></li>
              </ol>
            </div>
            <div class="reveal">
              <p class="mono" style="color:var(--accent);margin-bottom:1rem">The fix</p>
              <ol class="steps">
                <li><div><b>Follow the arc</b>I redesigned the mount so it follows the arc of the magazine.</div></li>
                <li><div><b>Supported</b>The new layout successfully supports the mechanism and clears the pusher.</div></li>
              </ol>
            </div>
          </div>
{gallery([('images/turret/problem-2.jpg', 'The blocked pusher'), ('images/turret/solution-1.jpg', 'New piece cut to the magazine arc'), ('images/turret/solution-2.jpg', 'Redesigned mount')], P)}'''),
    chapter('wiring', 'Wiring', 'Chapter 04 · Put together', 'Wiring it up.', f'''          <div class="bom reveal">
              <div><b>Servo motor</b><span>3 wires, two for the circuit and one for communication</span></div>
              <div><b>DC motors</b><span>Power, speed and direction lines</span></div>
              <div><b>Bluetooth module</b><span>5 wires, two for communication and two for the circuit</span></div>
          </div>
{gallery([('images/turret/wiring-diagram.jpg', 'Wiring diagram'), ('images/turret/wiring.jpg', 'Breadboard wiring'), ('images/turret/put-together.jpg', 'Put together'), ('images/turret/turret.jpg', 'Electronics mounted')], P)}'''),
    chapter('app', 'The app', 'Chapter 05 · Programming the app', 'A phone app, built with blocks.', f'''          <div class="split">
            <div class="text reveal">
              <p>I built the controller app in <strong>MIT App Inventor</strong> using block code. It was easy to use, though getting the alignment and sizing right was a little difficult.</p>
            </div>
            <ol class="steps reveal">
              <li><div><b>Connect</b>Lists available Bluetooth devices and connects to the turret.</div></li>
              <li><div><b>Status</b>Updates on a timer and shows whether Bluetooth is connected.</div></li>
              <li><div><b>Control</b>Sends strings that are converted to ASCII characters on button pushed, released and clicked.</div></li>
            </ol>
          </div>
{gallery([('images/turret/app-designer.jpg', 'The app in MIT App Inventor'), ('images/turret/app-blocks.jpg', 'Bluetooth block code')], P)}'''),
    chapter('code', 'Arduino code', 'Chapter 06 · Programming the Arduino', 'Every movement at once.', f'''          <div class="text reveal">
            <p>The Arduino side uses <strong>Servo.h</strong> for servo commands and <strong>SoftwareSerial.h</strong> to send bytes back and forth with the app. Pins and motor speeds are all set in variables at the top, so the whole program can be tuned from one place.</p>
            <p>On startup it sets up every pin, opens serial communication and moves all the motors to their starting positions. In the loop, <code>Serial.available</code> checks for a link and <code>Serial.read</code> takes in commands. Each command flips a set of booleans, and because everything runs through independent <code>if</code> statements, the turret can make multiple movements simultaneously, stepping in 1° increments with microsecond delays.</p>
          </div>'''),
    chapter('demo', 'Demonstration', 'Chapter 07 · Demonstration', 'See it in action.', f'''          <div class="video reveal">
            <video controls playsinline preload="none" poster="{P}images/turret/demo-poster.jpg">
              <source src="{P}video/turret-demo.mp4" type="video/mp4">
            </video>
          </div>'''),
    chapter('learned', 'What I learned', 'Chapter 08 · Final thoughts', 'Difficulty 7/10. Fun 9/10.', f'''          <div class="split">
            <div class="text reveal">
              <p>The hardest part was the design because there are so many factors to keep in mind, all while working in cardboard. The research was tedious, and sometimes there was no answer to find, so I had to use my best judgement.</p>
              <p>The whole process was fun, especially the small wins like getting a motor to work, finishing each part, and figuring out fixes within my limitations. The best part is when everything finally comes together, which is also the worst part, because then there's nothing left to work on.</p>
            </div>
            <ol class="steps reveal">
              <li><div><b>Circuits</b>Building circuits and working with DC and servo motors.</div></li>
              <li><div><b>Power</b>Keeping components from being overloaded, and reading power resistors.</div></li>
              <li><div><b>3D design &amp; apps</b>Designing parts virtually, and what it takes to make an app.</div></li>
              <li><div><b>Research</b>Greatly improved research skills.</div></li>
            </ol>
          </div>'''),
]
build_project(PROJECTS[2], 'images/turret/turret.jpg',
    'A Bluetooth Nerf turret controlled from a phone app. Designed in cardboard, wired on an Arduino, and programmed from scratch.',
    [('7/10', 'difficulty'), ('9/10', 'fun'), ('BT', 'phone control')], tur_chapters,
    None, GROUP[0])

# --- Andromeda (USC ARC, group project) -------------------------------------
A = 'images/andromeda/'
and_chapters = [
    chapter('robot', 'The robot', 'Chapter 01 · The robot', 'A 30 pound vertical spinner.', f'''          <div class="split">
            <div class="text reveal">
              <p>Andromeda is a 30 pound combat robot designed by USC's Advanced Robotic Combat team (ARC). It's a vertical spinner. A single tooth AR500 blade, 10.25 in across, spins up in under two and a half seconds to a tip speed of 243 mph and stores more than 5 kJ of energy.</p>
              <p>When that blade lands a hit, a lot of the energy comes straight back into the robot, through the weapon shaft and into the parts that hold it.</p>
            </div>
            <div class="bom reveal" style="margin:0;grid-template-columns:1fr 1fr">
              <div><b>243 mph</b><span>Blade tip speed</span></div>
              <div><b>5.56 kJ</b><span>Stored blade energy</span></div>
              <div><b>2.44 s</b><span>Weapon spin up</span></div>
              <div><b>15.6 mph</b><span>Top drive speed</span></div>
              <div><b>28.2 lb</b><span>With forks (29.6 lb with plow)</span></div>
              <div><b>2 × 6S</b><span>Battery packs</span></div>
            </div>
          </div>
{gallery([(A+'iso-forks.jpg', 'Andromeda with forks'), (A+'iso-plow.jpg', 'Andromeda with the front plow'), (A+'side-forks.jpg', 'Side view with forks'), (A+'side-plow.jpg', 'Side view with plow')], P, 'cad')}'''),
    chapter('role', 'My role', 'Chapter 02 · My role', 'Every gram counts.', f'''          <div class="text reveal">
            <p>With a hard 30 pound limit, every bit of weight saved can go into armor or the weapon instead. Pocketing, cutting away material a part doesn't need, is one of the main ways to find it. But every pocket also removes material that might be carrying load.</p>
            <p>My part of the project was finding that balance on the chassis parts that take the weapon's hits, the left and right weapon uprights and the front rails. I designed the pocket geometry, deciding where material came out and how much. Then I set up the FEA studies to test it, choosing the fixtures, the load cases and the angle sweep.</p>
            <p>I work on a Mac, which can't run SolidWorks Simulation, so teammates ran the studies on their machines while I guided them through the setup, meshing and troubleshooting. I then read the stress plots, worked out the factors of safety and flagged where the design fell short. The chassis is 6061-T6 aluminum, with a yield strength of 275 MPa.</p>
          </div>
{gallery([(A+'chassis-top.jpg', 'Chassis with the two weapon uprights'), (A+'chassis-rear.jpg', 'Chassis from the rear')], P, 'cad')}'''),
    chapter('pocketing', 'Pocketing', 'Chapter 03 · Pocketing', 'Taking material out.', f'''          <div class="text reveal">
            <p>The uprights are ½ in aluminum plates that hold the weapon shaft. The left one reaches down toward the ground to absorb weapon recoil and has a cutout for wiring. The right one carries the weapon motor and the belt tensioner slot.</p>
          </div>
          <div class="bom reveal">
            <div><b>1.33 → 0.90 lb</b><span>Left upright, 32% lighter</span></div>
            <div><b>1.30 → 1.07 lb</b><span>Right upright, 18% lighter</span></div>
            <div><b>0.66 lb</b><span>Saved across both uprights</span></div>
          </div>
          <p class="gallery-label mono reveal">Left upright, before and after</p>
{gallery([(A+'left-upright-solid.jpg', 'Left upright without pocketing'), (A+'left-upright-pocketed.jpg', 'Left upright with pocketing')], P, 'cad')}
          <p class="gallery-label mono reveal">Right upright, before and after</p>
{gallery([(A+'right-upright-solid.jpg', 'Right upright without pocketing'), (A+'right-upright-pocketed.jpg', 'Right upright with pocketing')], P, 'cad')}'''),
    chapter('static', 'Static FEA', 'Chapter 04 · Static FEA', 'Checking the pockets under load.', f'''          <div class="split">
            <div class="text reveal">
              <p>The first check put a 1,000 N distributed load on each part and compared the peak von Mises stress before and after pocketing.</p>
              <p>Pocketing roughly doubled the peak stress on the left upright and raised it about 2.5 times on the front rails, because the load now flows through thinner webs. On the right upright, the pockets rerouted the load and the peak actually dropped slightly.</p>
              <p>Even in the worst case, the pocketed parts stay under 7% of yield, a factor of safety above 14. Under this load, the weight savings came at no real risk.</p>
            </div>
            <div class="bom reveal" style="margin:0;grid-template-columns:1fr">
              <div><b>9.76 → 18.7 MPa</b><span>Left upright, peak stress before and after pocketing</span></div>
              <div><b>10.6 → 10.0 MPa</b><span>Right upright</span></div>
              <div><b>3.29 → 8.36 MPa</b><span>Front rails</span></div>
              <div><b>275 MPa</b><span>Yield strength, 6061-T6</span></div>
            </div>
          </div>
          <p class="gallery-label mono reveal">Left upright</p>
{gallery([(A+'left-fea-solid.jpg', 'Left upright without pocketing'), (A+'left-fea-pocketed.jpg', 'Left upright with pocketing')], P, 'cad')}
          <p class="gallery-label mono reveal">Right upright</p>
{gallery([(A+'right-fea-solid.jpg', 'Right upright without pocketing'), (A+'right-fea-pocketed.jpg', 'Right upright with pocketing')], P, 'cad')}
          <p class="gallery-label mono reveal">Front rails</p>
{gallery([(A+'front-rail-fea-solid.jpg', 'Front rail without pocketing'), (A+'front-rail-fea-pocketed.jpg', 'Front rail with pocketing')], P, 'cad')}'''),
    chapter('impact', 'Impact', 'Chapter 05 · Impact', 'What happens when the blade hits.', f'''          <div class="split">
            <div class="text reveal">
              <p>The real test is a hit. The impact study applies a 13,100 N force from the weapon shaft to the pocketed uprights. At the baseline loading direction, peak stress came out at 126 MPa and 142 MPa. That's a factor of safety of 2.19 and 1.93 against yield, but I flagged that both fell short of the team's target, which shows up as negative margins of safety.</p>
              <p>A hit can come from any direction, so I added a sweep of the force direction from 0° to 90°. The stress changes a lot with angle. The worst cases reached 385 MPa on the left upright at 90° and 408 MPa on the right at 0°, above the 275 MPa yield of the aluminum.</p>
              <p>At the design review, the team's next steps for the uprights were feet that reach toward the ground to help support the chassis, and a small plate between the two uprights to keep them from failing against horizontal hits.</p>
            </div>
            <div class="bom reveal" style="margin:0;grid-template-columns:1fr">
              <div><b>13,100 N</b><span>Impact load from the weapon shaft</span></div>
              <div><b>2.19 and 1.93</b><span>Factor of safety at the baseline angle</span></div>
              <div><b>−0.37 and −0.45</b><span>Margin of safety against the team target</span></div>
              <div><b>408 MPa</b><span>Worst case peak stress across the angle sweep</span></div>
            </div>
          </div>
          <p class="gallery-label mono reveal">Impact simulations</p>
{gallery([(A+'left-impact-a.jpg', 'Left upright under impact'), (A+'left-impact-b.jpg', 'Left upright under impact, second case'), (A+'right-impact-a.jpg', 'Right upright under impact'), (A+'right-impact-b.jpg', 'Right upright under impact, second case')], P, 'cad')}
          <p class="gallery-label mono reveal">Peak stress vs. load angle</p>
{gallery([(A+'left-impact-angle.png', 'Left upright, peak stress vs. load angle'), (A+'right-impact-angle.png', 'Right upright, peak stress vs. load angle')], P, 'cad')}'''),
]
build_project(GROUP[0], A + 'iso-forks.jpg',
    'A 30 pound vertical spinner combat robot built by USC\'s Advanced Robotic Combat team. I designed the chassis pocketing and led the FEA that decided how much material could safely come out.',
    [('0.66 lb', 'cut from the weapon uprights'), ('13.1 kN', 'impact load simulated'), ('243 mph', 'weapon tip speed')], and_chapters,
    None, GROUP[1],
    team=[('USC ARC', 'Team'), ('Pocketing and FEA lead', 'My role')], hero_cad=True)

# --- Wisp (Terra Labs, group project) ---------------------------------------
Wi = 'images/wisp/'
wisp_chapters = [
    chapter('picture', 'The bigger picture', 'Chapter 01 · The bigger picture', 'Drones as part of a world.', f'''          <div class="split">
            <div class="text reveal">
              <p>Wisp is a swarm of small autonomous indoor drones built for light shows. They weren't a standalone demo. They were one piece of a full interactive experience that Terra Labs built from scratch, with a sculpted tree, projections, stage lighting and a room people could walk through.</p>
              <p>In the concept art for the experience, the glowing lights drifting through the canopy of the tree are the Wisp drones. Our job was to turn those floating lights into real hardware.</p>
              <p>A team of 9 engineers took Wisp from idea to show night in less than a semester. Flying a swarm indoors, close to a crowd, shaped almost every decision. The drones had to be small, light, safe to be near and able to hold a light up long enough to matter.</p>
            </div>
{gallery([(Wi+'scenery.jpg', 'Building the experience the drones flew in')], P)}
          </div>
          <p class="gallery-label mono reveal">The vision</p>
{gallery([(Wi+'concept-art.jpg', 'Concept art for the experience. The glowing lights in the tree are the Wisp drones.')], P)}'''),
    chapter('how', 'How it works', 'Chapter 02 · How Wisp works', 'The whole system, start to finish.', f'''          <div class="split">
            <ol class="steps reveal">
              <li><div><b>Positioning</b>GPS doesn't work indoors, so the room is ringed with fixed ultra wideband (UWB) anchors at known points. Each drone measures its distance to the anchors and works out its position in three dimensions by trilateration.</div></li>
              <li><div><b>The show</b>The light show is planned as paths through the room with light cues along the way. Because every drone knows where it is, it can fly its part of the show on its own instead of being piloted by hand.</div></li>
              <li><div><b>Flight</b>Each drone carries a flight controller that keeps it stable and steers it toward its next point, driving four brushless motors.</div></li>
              <li><div><b>The daughter board</b>The flight controllers we used don't have UWB built in, so the team designed a custom Wisp daughter board that carries the UWB radio and drives the LED lighting. The same board also works as a fixed anchor. It just has to be configured as an anchor instead of as a drone.</div></li>
              <li><div><b>The airframe</b>Everything rides on a small, caged, 3D printed frame that keeps the propellers away from people and keeps the drone light enough to fly for about 8 minutes on one battery.</div></li>
            </ol>
            <div class="reveal">
              <p class="mono" style="color:var(--accent);margin:0 0 1rem">My part</p>
              <div class="bom" style="margin:0;grid-template-columns:1fr">
                <div><b>Mechanical design</b><span>The frame, protective cage, motor mounts and where every component sits</span></div>
                <div><b>System sizing</b><span>Weight budget, power draw, thrust to weight and projected flight time</span></div>
                <div><b>Motors and propellers</b><span>Choosing the motor, propeller and battery combination, including the quiet 4 blade propellers</span></div>
                <div><b>Materials and manufacturing</b><span>Choosing PPA-CF and designing parts that a fleet could be printed and repaired from</span></div>
              </div>
              <p class="text" style="margin-top:1.25rem;font-size:1rem">The rest of the team handled the positioning system, flight software, electronics and show programming. The chapters below follow my side of the build.</p>
            </div>
          </div>
          <p class="gallery-label mono reveal">The daughter board and anchors</p>
{gallery([(Wi+'daughter-board-pcb.jpg', 'The Wisp daughter board design'), (Wi+'anchor-stand.jpg', 'A daughter board set up as an anchor'), (Wi+'boards-and-proto.jpg', 'Daughter boards next to a prototype drone')], P)}
          <p class="gallery-label mono reveal">Testing the positioning</p>
{gallery([(Wi+'uwb-visualizer.jpg', 'The Wisp UWB visualizer tracking a position in 3D')], P)}
          <div class="video reveal" style="max-width:26rem;aspect-ratio:9/16;margin-left:auto;margin-right:auto">
            <video controls playsinline preload="none" poster="{P}images/wisp/uwb-test-poster.jpg">
              <source src="{P}video/wisp-uwb-test.mp4" type="video/mp4">
            </video>
          </div>
          <p class="mono reveal" style="text-align:center;color:var(--ink-3);margin-top:.75rem">A UWB ranging test. The visualizer follows the tag as it moves around the room.</p>'''),
    chapter('design', 'Designing it', 'Chapter 03 · Designing a tiny drone', 'Change one thing, change everything.', f'''          <div class="text reveal">
            <p>On a drone this small, nothing can be decided on its own. A slightly heavier frame needs more thrust, more thrust needs bigger motors or propellers, those draw more current, more current needs a bigger battery, and a bigger battery adds weight again. Every choice pushes on every other one.</p>
            <p>My job was to find a set of choices that closed that loop. That meant the frame and the protective cage, where the electronics sit, which motors and propellers to use, what to print the parts in and how to make them so a whole fleet could be built quickly and repaired between flights.</p>
          </div>
{gallery([(Wi+'cad-side.jpg', 'The Wisp assembly, side view, with staggered propellers')], P, 'cad')}
          <p class="gallery-label mono reveal">Staggered, overlapping propellers</p>
          <div class="split" style="margin-top:1.25rem">
            <div class="text reveal">
              <p>To shrink the drone, I let neighboring propellers overlap and mounted them at different heights so their blades can never touch. Pulling the motors closer together shortens the frame, which makes the drone's footprint smaller and cuts a little more mass out of the frame and cage.</p>
              <p>I limited the overlap to 10% of the propeller diameter. Because the overlap only covers a thin sliver at the tips, that works out to just 3.7% of each propeller's swept area. The air leaving the upper propeller also narrows as it accelerates downward, so the height stagger means part of that sliver is already clear of its wake by the time it reaches the lower propeller. The thrust lost to the overlap is small, and the smaller, lighter frame was worth it.</p>
            </div>
            <div class="bom reveal" style="margin:0;grid-template-columns:1fr">
              <div><b>10% of diameter</b><span>Designed propeller overlap</span></div>
              <div><b>3.7% of disk area</b><span>Swept area inside the overlap</span></div>
              <div><b>Staggered heights</b><span>Blades can never collide</span></div>
            </div>
          </div>
          <p class="gallery-label mono reveal">Material</p>
          <div class="text reveal" style="margin-top:1.25rem">
            <p>The frame and cage are printed in PPA-CF, a carbon fiber reinforced polyphthalamide. It's a high temperature engineering filament that prints at around 300 °C, and it is far stiffer than everyday plastics for its weight while holding its shape near warm motors and electronics. Stiffness matters on a drone this light, because a frame that flexes makes the flight controller fight vibration.</p>
          </div>
          <p class="gallery-label mono reveal">The first prototype</p>
          <div class="text reveal" style="margin-top:1.25rem">
            <p>The first Wisp was a smaller open frame, built to prove the drone could fly and carry the daughter board before anything else. What changed the design most was the battery. On the prototypes, the battery was simply held on with a velcro strap. Moving to the final battery meant a different pack shape, and the frame had to be rebuilt around it, with the battery properly seated in the structure instead of strapped underneath.</p>
            <p>That one decision rippled through the rest of the layout. The battery's geometry set where it could sit, which moved the UWB antenna and the daughter board, and that changed how long the wires between components needed to be. The final, larger frame was designed around those constraints, a clear example of how one change on a drone this small reshapes everything else.</p>
          </div>
{gallery([(Wi+'proto-cad.jpg', 'The first prototype in CAD'), (Wi+'proto-in-hand.jpg', 'The first prototype, small enough to hold in one hand'), (Wi+'proto-top.jpg', 'Top view with 4 blade propellers')], P)}
{gallery([(Wi+'proto-hover.jpg', 'The prototype hovering'), (Wi+'proto-lamp-hover.jpg', 'Holding a steady hover'), (Wi+'proto-room-test.jpg', 'Flight testing with the team')], P)}
          <p class="gallery-label mono reveal">From parts to frame</p>
{gallery([(Wi+'boards.jpg', 'Wisp daughter boards, each with UWB and LED control'), (Wi+'early-frame.jpg', 'An early printed frame'), (Wi+'frame-closeup.jpg', 'The final lattice frame')], P)}'''),
    chapter('numbers', 'The numbers', 'Chapter 04 · The numbers', 'Sizing it to fly.', f'''          <div class="split">
            <div class="text reveal">
              <p>To choose motors, propellers and batteries, I built the calculations that tie them together. Everything starts with weight. I tracked the mass of every component, then matched it against the thrust each motor and propeller pair could make.</p>
              <p>The thrust to weight ratio tells you whether the drone can hover with enough margin to maneuver. The battery's capacity and the current the motors draw at hover give the projected flight time. Each candidate setup was checked against both before anything was ordered.</p>
              <p>The propellers were a deliberate tradeoff. These drones fly a few feet from an audience, so I chose 2 inch, 4 blade propellers. More blades let a propeller make the same thrust at a lower RPM, and lower tip speed is quieter. The cost is efficiency, since each blade runs through air the blade ahead of it just disturbed. The final setup still reached a flight time of about 8 minutes on a 2S 850 mAh battery.</p>
            </div>
            <div class="bom reveal" style="margin:0;grid-template-columns:1fr">
              <div><b>T/W = 4 × T_motor ÷ m·g</b><span>Thrust to weight ratio</span></div>
              <div><b>t ≈ 0.8 × C ÷ I_hover</b><span>Projected flight time, using 80% of the 850 mAh capacity (680 mAh usable)</span></div>
              <div><b>103 g</b><span>Measured weight of a built Wisp</span></div>
              <div><b>1103, 11,000 KV</b><span>BetaFPV brushless motors</span></div>
              <div><b>2S, 850 mAh</b><span>Battery, 7.4 V nominal, about 6.3 Wh</span></div>
              <div><b>2 in, 4 blade</b><span>Propellers, chosen for low noise over peak efficiency</span></div>
              <div><b>About 8 min</b><span>Final flight time</span></div>
            </div>
          </div>
{gallery([(Wi+'weigh-in.jpg', 'Weighing a finished drone, 103 g'), (Wi+'motor-closeup.jpg', 'BetaFPV 1103 motors inside the cage')], P)}'''),
    chapter('build', 'Building the fleet', 'Chapter 05 · Building the fleet', 'One drone, then many.', f'''          <div class="text reveal">
            <p>A swarm means building the same drone many times. The frames were designed to stack, which made them easy to store, carry and work on, and every battery had to be charged and ready before each test.</p>
          </div>
{gallery([(Wi+'team-bench.jpg', 'Building at the bench'), (Wi+'fleet-stacks.jpg', 'The fleet, stacked'), (Wi+'charging.jpg', 'Charging the batteries')], P)}
          <p class="gallery-label mono reveal">Flight tests</p>
{gallery([(Wi+'hover-test.jpg', 'A hover test'), (Wi+'night-flight.jpg', 'Testing the lights in the dark')], P)}'''),
    chapter('show', 'Show night', 'Chapter 06 · Show night', 'Three drones in the air.', f'''          <div class="text reveal">
            <p>On show night, three Wisp drones flew as part of the experience. Getting from a single test hover to a working swarm in front of a crowd in under a semester was the goal, and the parts of the fleet that didn't make it into the air showed us exactly where the next version needs to improve.</p>
          </div>
          <div class="video reveal">
            <video controls playsinline preload="none" poster="{P}images/wisp/show-poster.jpg">
              <source src="{P}video/wisp-show.mp4" type="video/mp4">
            </video>
          </div>
{gallery([(Wi+'show-night.jpg', 'With a Wisp on show night'), (Wi+'team.jpg', 'The Wisp team'), (Wi+'poster.jpg', 'The Wisp board at the showcase')], P)}'''),
]
build_project(GROUP[1], Wi + 'weigh-in.jpg',
    'A swarm of small autonomous indoor drones, positioned by UWB, built to light up an interactive experience. I led the mechanical design and the math that sized it to fly.',
    [('103 g', 'per drone, measured'), ('8 min', 'flight time'), ('3', 'drones flew on show night')], wisp_chapters,
    None, PROJECTS[0],
    team=[('Terra Labs', 'Team'), ('Mechanical design', 'My role'), ('9 engineers', 'Under one semester')])

build_home()
print('built')
