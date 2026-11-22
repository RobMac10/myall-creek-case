"""Build index.html (student app) and present.html (conference / presenter view)."""
import html, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from content import *

e = lambda s: html.escape(s, quote=False)
a = lambda s: html.escape(s, quote=True)
IMAG_CSS = (ROOT / "tools/imagined.css.html").read_text()
BADGE = (ROOT / "tools/imagined-badge.html").read_text().strip()

def opener_html():
    out = []
    for k, t in OPENER:
        cls = {"place": "letter-place", "date": "letter-date", "close": "close-line"}.get(k)
        out.append(f'<p class="{cls}">{e(t)}</p>' if cls else f"<p>{e(t)}</p>")
    return "\n      ".join(out)

def witness_html(w):
    qs = "".join(f"<li>{e(q)}</li>" for q in w["quotes"])
    fields = ""
    for n, q in zip(("saw", "could", "why"), Q3):
        fid = f"q-{w['id']}-{n}"
        fields += f'\n        <label class="field" for="{fid}">{e(q)}</label>\n        <textarea id="{fid}" data-key="{fid}" rows="2"></textarea>'
    return f'''
    <article class="witness" id="w-{w['id']}">
      <figure>
        <button type="button" class="portrait-zoom" aria-label="Enlarge. {a(w['alt'])}">
        <img src="{w['img']}" alt="{a(w['alt'])}" width="600" height="800">
        </button>
        <figcaption>{e(w['cap'])}</figcaption>
      </figure>
      <div>
        <h3>{e(w['name'])}</h3>
        <p class="role">{e(w['role'])}</p>
        <p>{e(w['intro'])}</p>
        <p class="src">Source. {e(w['src'])} <a href="{w['link'][0]}" target="_blank" rel="noopener">See the source ↗</a></p>
        <p><strong>What they said.</strong></p>
        <ul class="quotes">{qs}</ul>
        <p><strong>Could they really have seen it?</strong> {e(w['could'])}</p>
        <p><strong>Why might they say it?</strong> {e(w['why'])}</p>{fields}
      </div>
    </article>'''

def radios():
    out = []
    for i, o in enumerate(FINDING_OPTIONS):
        out.append(f'<label class="choice"><input type="radio" name="finding-choice" value="opt{i+1}"> <span>{e(o)}</span></label>')
    return "\n      ".join(out)

PLACE_TIME = '''
    <section class="place-time" data-place-time="myall-creek" aria-label="Place and time">
      <h3>Place and time</h3>
      <p class="pt-lead"></p>
      <div class="pt-mapcard"></div>
      <p class="pt-maplbl" aria-live="polite"></p>
      <div class="pt-ctl">
        <button type="button" class="pt-play">▶ Play</button>
        <input type="range" min="0" max="1" value="0">
      </div>
      <ol class="pt-tl" aria-label="Timeline of places and dates in this file"></ol>
    </section>'''

SOURCES = [
    ("Historical Records of Australia, series I, vol. 11 (Brisbane, 1824)", "https://archive.org/details/historicalrecord00v11aust"),
    ("Historical Records of Australia, series I, vol. 19 (Gipps, 1838)", "https://archive.org/details/historicalrecord00v19aust"),
    ("R. v. Johnston, Clarke and others, 1824 (AustLII)", "https://classic.austlii.edu.au/au/other/NSWSupC/1824/8.html"),
    ("R. v. Kilmeister (No. 1), 15 November 1838 (AustLII)", "https://classic.austlii.edu.au/au/other/NSWSupC/1838/105.html"),
    ("R. v. Kilmeister (No. 2), November–December 1838 (AustLII)", "https://classic.austlii.edu.au/au/other/NSWSupC/1838/110.html"),
    ("Friends of Myall Creek Memorial", "https://myallcreek.org/"),
    ("National Museum of Australia, Defining Moments: Myall Creek massacre", "https://digital-classroom.nma.gov.au/defining-moments/myall-creek-massacre"),
    ("National Museum of Australia, Defining Moments: Founding of Bathurst", "https://digital-classroom.nma.gov.au/defining-moments/founding-bathurst"),
    ("National Heritage List: Myall Creek Massacre and Memorial Site", "https://www.dcceew.gov.au/parks-heritage/heritage/places/national/myall-creek"),
]
TEACHER_ONLY = [
    ("Museums of History NSW, “Myall Creek massacre”", "https://mhnsw.au/stories/convict-sydney/myall-creek-massacre/"),
    ("RAHS, History (December 2023), on the Sydney Morning Herald’s 2023 apology for its 1838 coverage (PDF)", "https://www.rahs.org.au/wp-content/uploads/2023/12/The-Sydney-Morning-Heralds-Apology-for-Myall-Creek-and-the-Culture-War-over-Colonialism.pdf"),
]

def links(lst):
    return "\n          ".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)} ↗</a></li>' for t, u in lst)

TIMELINE = [
    ("1815", "Bathurst founded on Wiradjuri Country."),
    ("6 August 1824", "Sydney. Five colonists tried for the death of an Aboriginal woman near Bathurst. Not guilty."),
    ("14 August 1824", "Brisbane proclaims martial law west of Mount York."),
    ("3 November 1824", "Brisbane: Aboriginal deaths “can only be gathered from conjecture”."),
    ("11 December 1824", "Martial law ends."),
    ("26 January 1838 (about)", "Waterloo Creek. Mounted police kill Gamilaraay people. No one is charged."),
    ("Sunday 10 June 1838", "Myall Creek. At least 28 Wirrayaraay people killed."),
    ("June–August 1838", "Edward Denny Day investigates; eleven men arrested. John Fleming never caught."),
    ("15 November 1838", "First trial. Not guilty."),
    ("29 November 1838", "Second trial, before Justice Burton. Seven found guilty."),
    ("5 December 1838", "Burton passes sentence."),
    ("18 December 1838", "Seven men hanged in Sydney. The other four are never tried again."),
    ("10 June 2000", "Myall Creek Memorial opened."),
    ("2008", "Site added to the National Heritage List."),
]

def build_index():
    tl = "\n          ".join(f"<li><strong>{e(d)}</strong> — {e(t)}</li>" for d, t in TIMELINE)
    witnesses = "".join(witness_html(w) for w in WITNESSES)
    bath = "\n      ".join(f"<li>{e(x)}</li>" for x in AGREED_BATHURST)
    myall = "\n      ".join(f"<li>{e(x)}</li>" for x in AGREED_MYALL)
    page = f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(TITLE)} · Reopen the Record: Australian Histories</title>
<meta name="description" content="Bathurst, 1824, to Myall Creek, 1838. {a(QUESTION)}">
<meta name="robots" content="noindex, nofollow">
<link rel="stylesheet" href="assets/style.css">
<link rel="stylesheet" href="assets/image-fit.css">
<link rel="stylesheet" href="assets/place-time.css">
<link rel="stylesheet" href="assets/deep-time-tab.css">
<link rel="stylesheet" href="assets/myall.css">
{IMAG_CSS}
</head>
<body>
<a class="skip" href="#main">Skip to the case</a>

<div class="banner" role="note">
  {e(ACK)}
  {e(ADVISORY)}
</div>

<header class="wrap top">
  <div class="envelope">
    <div class="folder-tab">History</div>
    <div class="string" aria-hidden="true"></div>
    <div class="ring" aria-hidden="true"></div>
    <div class="env-inner">
      <p class="env-eyebrow">History Case File · Bathurst, 1824 · Myall Creek, 1838</p>
      <h1>{e(TITLE)}</h1>
      <p class="env-sub">A cold case · Three witnesses</p>
      <p class="env-case"><span>Bathurst to Myall Creek</span> <small>1824–1838</small></p>
    </div>
  </div>
  <p class="open-line"><em>Open the envelope.</em> Read the opening page. Read what is agreed. Ask three witnesses. Then decide. “We can’t know” is an honest answer.</p>
  <p class="present-link"><a class="btn" href="present.html">Presenter view (big screen)</a></p>
  <nav class="tabs" role="tablist" aria-label="Sections">
    <button role="tab" id="tab-notebook" aria-controls="notebook" aria-selected="true" data-tab="notebook">1. The Page</button>
    <button role="tab" id="tab-case" aria-controls="case" aria-selected="false" data-tab="case">2. The Case</button>
    <button role="tab" id="tab-finding" aria-controls="finding" aria-selected="false" data-tab="finding">3. My Finding</button>
    <button role="tab" id="tab-sleuth" aria-controls="sleuth" aria-selected="false" data-tab="sleuth">4. Super Sleuths <small>(optional)</small></button>
    <button role="tab" id="tab-deeptime" aria-controls="deeptime" aria-selected="false" data-tab="deeptime">Deep Time</button>
  </nav>
</header>

<main id="main" class="wrap">

  <section id="notebook" role="tabpanel" aria-labelledby="tab-notebook" class="panel">
    <div class="tools">
      <button type="button" class="btn" data-print="notebook">Print the page</button>
      <label class="easy-toggle" for="easy-read">
        <span class="easy-label">Easy-read</span>
        <input type="checkbox" id="easy-read" role="switch" aria-checked="false">
        <span class="switch" aria-hidden="true"></span>
        <span class="easy-state">Off</span>
      </label>
    </div>
    <p class="lead">Read the notebook through to the last line. The student is invented. The dates, places and quoted words are not.</p>
    {BADGE}
    <article class="notebook student" aria-label="A student’s notebook: the cold case box">
      {opener_html()}
    </article>
    <p class="cold-q"><strong>The cold case.</strong> {e(QUESTION)}</p>
    <p class="next"><button type="button" class="btn big" data-goto="case">Open the case file</button></p>
  </section>

  <section id="case" role="tabpanel" aria-labelledby="tab-case" class="panel">
    <div class="tools">
      <button type="button" class="btn" data-print="case">Print the case</button>
    </div>
    <p class="eyebrow">Read</p>
    <h2>{e(QUESTION)}</h2>
    <p class="warn">This case is about killings on the frontier. It names and counts them. It does not describe them. Teachers should follow the AIATSIS Code of Ethics and the protocols of Wiradjuri and Gamilaraay communities and the Friends of Myall Creek Memorial before adding community voices, oral histories or images.</p>
    <h3>What is agreed: Bathurst, 1824</h3>
    <ul>
      {bath}
    </ul>
    <h3>What is agreed: Myall Creek, 1838</h3>
    <ul>
      {myall}
    </ul>
{PLACE_TIME}

    <p class="eyebrow">Ask</p>
    <h3>Ask three witnesses</h3>
    <p>Each card uses recorded words, from the source named on the card. Ask every witness the same three questions: <strong>What did they say they saw? Could they really have seen it? Why might they say it?</strong> Tap a picture to enlarge it.</p>
{witnesses}

    <p class="next"><button type="button" class="btn big" data-goto="finding">Decide: write my finding</button></p>
  </section>

  <section id="finding" role="tabpanel" aria-labelledby="tab-finding" class="panel">
    <div class="tools">
      <button type="button" class="btn" data-print="finding">Print my finding</button>
      <button type="button" class="btn quiet" id="clear">Clear my answers</button>
    </div>
    <p class="eyebrow">Decide</p>
    <h2>My finding</h2>
    <p class="note">The three witnesses are Sir Thomas Brisbane, George Anderson and Justice William Burton. There is no answer at the back.</p>
    <p><strong>{e(QUESTION)}</strong></p>
    <p>Pick the finding closest to yours, or write your own.</p>
    <fieldset class="choices stacked">
      <legend class="visually-hidden">Choose a finding</legend>
      {radios()}
    </fieldset>
    <label class="field" for="reason">My finding, and why</label>
    <textarea id="reason" data-key="reason" rows="6" placeholder="Use at least one witness. ‘We can’t know’ is an allowed finding if you say what the records leave out."></textarea>
    <label class="field" for="sure">How sure am I? Sure, maybe, or a guess? Why?</label>
    <textarea id="sure" data-key="sure" rows="2"></textarea>

    <h3>Why it still matters</h3>
    <p>{e(WHY_MATTERS)}</p>
    <p><a href="https://myallcreek.org/" target="_blank" rel="noopener">Friends of Myall Creek Memorial ↗</a> · <a href="https://digital-classroom.nma.gov.au/defining-moments/myall-creek-massacre" target="_blank" rel="noopener">National Museum of Australia ↗</a></p>
    <p class="sleuth-jump"><a href="#sleuth">Optional: open Super Sleuths</a></p>
  </section>

  <section id="sleuth" role="tabpanel" aria-labelledby="tab-sleuth" class="panel">
    <div class="tools">
      <button type="button" class="btn" data-print="sleuth">Print Super Sleuths</button>
      <button type="button" class="btn quiet" id="clear-sleuth">Clear my answers</button>
    </div>
    <p class="eyebrow">Optional extension</p>
    <h2>Super Sleuths</h2>
    <p>The simple case, the page, the three witnesses and My finding, stays as it is. This tab is optional.</p>

    <details class="sleuth-sec" open>
      <summary>Timeline</summary>
      <div class="sleuth-body">
        <ul>
          {tl}
        </ul>
        <p class="note">The Waterloo Creek date is approximate; the police report and later accounts differ.</p>
      </div>
    </details>

    <details class="sleuth-sec">
      <summary>Two trials, fourteen years apart</summary>
      <div class="sleuth-body">
        <p><strong>Sydney, 6 August 1824.</strong> Five men were tried for manslaughter over the death of an Aboriginal woman near Bathurst. The Sydney Gazette reported that the Attorney-General, Saxe Bannister, said “that no difference existed between individuals, whether black or white, but that the same laws, now in force, equally extended to each”. The defence relied on Governor Macquarie’s proclamation of 1816. Chief Justice Forbes said “that no Proclamation could furnish any protection to individuals committing outrages upon the natives of the Colony.” The jury found the men not guilty.</p>
        <p class="src">Source. R. v. Johnston, Clarke, Nicholson, Castles and Crear, as reported in the Sydney Gazette, 12 August 1824; AustLII, [1824] NSWSupC 8. <a href="https://classic.austlii.edu.au/au/other/NSWSupC/1824/8.html" target="_blank" rel="noopener">See the source ↗</a></p>
        <p><strong>Sydney, 5 December 1838.</strong> Justice Burton told seven convicted men that “in no case in which the life of a human being was taken, whether black or white, would the judges scruple to carry the law into effect.”</p>
        <p>Both men in charge of the law said the same law covered black and white. What was different about 1838? Think about witnesses, juries, governors, and who was doing the killing.</p>
        <label class="field" for="s-two">What changed between 1824 and 1838?</label>
        <textarea id="s-two" data-key="s-two" rows="3"></textarea>
      </div>
    </details>

    <details class="sleuth-sec">
      <summary>The witness who could not speak</summary>
      <div class="sleuth-body">
        <p>Museums of History NSW says the only eyewitness to the killings at Myall Creek was an Aboriginal man, Davy, who worked at the station. His evidence could not be heard in court, because as a non-Christian he could not swear an oath. In December 1838 the Attorney-General asked for the trial of the last four men to be put off, so Davy could be instructed. When the case came back, Davy could not be found, and the four men were never tried again.</p>
        <p class="src">Sources. Museums of History NSW, “Myall Creek massacre”; the Sydney Herald, 7 December 1838, as quoted in the AustLII notes to R. v. Kilmeister (No. 2).</p>
        <label class="field" for="s-davy">Whose evidence counted in a colonial court? What does that mean for the records of killings around Bathurst?</label>
        <textarea id="s-davy" data-key="s-davy" rows="3"></textarea>
      </div>
    </details>

    <details class="sleuth-sec">
      <summary>The newspaper that said sorry</summary>
      <div class="sleuth-body">
        <p>In 1838 the Sydney Herald printed editorials against the Myall Creek prosecutions and against the hangings. In June 2023, 185 years later, the same newspaper, now the Sydney Morning Herald, published an apology for that coverage. Its 1838 words are racist and are not reprinted here.</p>
        <label class="field" for="s-herald">Why might a newspaper apologise for something written 185 years ago? Does a newspaper show what everyone thought?</label>
        <textarea id="s-herald" data-key="s-herald" rows="3"></textarea>
      </div>
    </details>

    <details class="sleuth-sec">
      <summary>What we still can’t know</summary>
      <div class="sleuth-body">
        <ul>
          <li>How many Wiradjuri people were killed around Bathurst in 1824. Brisbane called it “conjecture”. No count was made.</li>
          <li>Exactly how many people were killed at Myall Creek. The governor wrote “not less than 28”. Other estimates are higher.</li>
          <li>What Davy would have told the court.</li>
          <li>Whether anyone encouraged the Myall Creek killers. Justice Burton hoped not, and said so.</li>
        </ul>
      </div>
    </details>

    <details class="sleuth-sec">
      <summary>Sure / maybe / guess</summary>
      <div class="sleuth-body">
        <p><strong>Sure, from this file.</strong> Martial law west of Mount York from 14 August to 11 December 1824. The 1824 manslaughter trial and its not-guilty verdict. The Myall Creek killings on 10 June 1838. Two trials, seven men hanged on 18 December 1838.</p>
        <p><strong>Maybe.</strong> How many people died in each place. Why the second jury decided differently from the first.</p>
        <p><strong>Guess, do not write these as fact.</strong> That nothing happened around Bathurst because no one was tried. That everyone in the colony agreed with the hangings, or with the Herald.</p>
      </div>
    </details>

    <details class="sleuth-sec">
      <summary>Source pack</summary>
      <div class="sleuth-body">
        <ul>
          {links(SOURCES)}
        </ul>
      </div>
    </details>

    <details class="sleuth-sec" id="teacher-note">
      <summary>Teacher note</summary>
      <div class="sleuth-body">
        <p><strong>Country, and care.</strong> Bathurst is on Wiradjuri Country. Myall Creek is on Gamilaraay (Gamilaroi, Kamilaroi) Country; the people killed were Wirrayaraay. This file acknowledges those peoples, and the Myall Creek Memorial and the committee that cares for it (the Myall Creek Memorial Committee, incorporated as the Friends of Myall Creek Memorial, with a national committee that is half Aboriginal and half non-Aboriginal). This acknowledgement is permanent. Follow the AIATSIS Code of Ethics (2020) and the protocols of Wiradjuri and Gamilaraay communities and the Friends of Myall Creek Memorial before adding community voices, oral histories or images. No photographs of Aboriginal people, ceremony, rock art or cultural stories are used. All three witness pictures are labelled silhouettes, not likenesses. The QR emblem is a drawn set of scales, not a cultural design. The Aboriginal people killed are not named on the student pages. Living descendants are referred to as groups, not by name. Keep the deceased-persons advisory on the student pages.</p>
        <p><strong>Violence.</strong> The killings are named and counted, not described. The full trial reports and some museum pages describe the killings and remains in detail. They are linked here for teachers only. Preview before class: {links(TEACHER_ONLY).replace('<li>', '').replace('</li>', ' ·')}</p>
        <p><strong>The opener.</strong> The notebook is imagined and labelled so. Every date, place and quoted phrase in it is from the records in this file.</p>
        <p><strong>Quotations, checked.</strong> Brisbane’s proclamation (14 August 1824) and his letters of 3 November and 31 December 1824 were checked against the Internet Archive scan of Historical Records of Australia, series I, vol. 11, pp. 409–411 and 431. Gipps’s figure “not less than 28” is in HRA series I, vol. 19. Anderson’s words are from the Sydney Gazette report of the first trial (20 November 1838); Burton’s from The Australian’s report of the sentencing (6 December 1838); Bannister and Forbes from the Sydney Gazette, 12 August 1824; all as transcribed in the Decisions of the Superior Courts of New South Wales, 1788–1899 (AustLII). Newspaper reports are reporters’ versions of what was said. Burton’s words were reported in the third person. Period words such as “blacks” and “Natives” appear only inside attributed quotations.</p>
        <p><strong>Conference and class use.</strong> The presenter view (present.html) runs the same case one step per screen, in big type, with a “Show the source” reveal on each witness. Use the arrow keys or the space bar; press F for full screen. Students can follow on phones from the QR code, or work on paper from the printed case.</p>
        <p><strong>Curriculum (Australian Curriculum v9).</strong> Year 9 History, Making and transforming the Australian nation (1750–1914). Lead code AC9HH9K03 (the causes and effects of European contact and extension of settlement, including their impact on the First Nations Peoples of Australia). Also AC9HH9K01 (different responses to colonisation). Skills: AC9HH9S03 (origin, content, purpose and context of sources), AC9HH9S04 (usefulness and reliability of sources as evidence) and AC9HH9S05 (cause and effect, continuity and change). Codes checked against the v9 Year 9 History content descriptions.</p>
        <p><strong>Answers.</strong> There is no single right finding. Strong answers use more than one witness, notice that Anderson saw the capture but not the killings, notice that Brisbane was not at Bathurst and that martial law set the ordinary law aside, notice that the 1824 trial ended in an acquittal, and say what the records cannot tell us.</p>
      </div>
    </details>
  </section>

  <section id="deeptime" role="tabpanel" aria-labelledby="tab-deeptime" class="panel">
    <div class="dt-open">
      <h2>Deep Time</h2>
      <p>{e(DEEP_TIME_SENTENCE)}</p>
      <a class="dt-open-btn" href="{DEEP_TIME_URL}">Open the Deep Time investigation</a>
      <figure class="dt-open-qr">
        <button type="button" class="artefact-zoom dt-zoom" data-full="assets/deep-time-qr.png" aria-label="Enlarge the QR code with the Deep Time emblem. It opens the Deep Time investigation.">
          <img src="assets/deep-time-qr.png" width="200" height="240" alt="QR code with the Deep Time emblem. It opens the Deep Time investigation.">
        </button>
        <figcaption>Scan to open the Deep Time investigation, or use the button. Tap the code to enlarge it.</figcaption>
      </figure>
    </div>
  </section>
</main>

<footer class="wrap">
  <p>Reopen the Record: Australian Histories · Bathurst to Myall Creek</p>
  <p class="note">Real recorded words are used, from the sources named. Silhouettes are drawn for this app and are not likenesses. Map outline simplified. Search engines are asked not to index this app. No author’s name is printed on the student pages. If something here should be corrected, please tell the teacher who shared this investigation.</p>
</footer>

<div id="portrait-lightbox" class="lightbox" hidden role="dialog" aria-modal="true" aria-labelledby="portrait-lightbox-title">
  <p id="portrait-lightbox-title" class="visually-hidden">Magnified image</p>
  <button type="button" class="lightbox-close" aria-label="Close the magnified image">&times;</button>
  <div class="lightbox-stage">
    <img src="" alt="">
  </div>
  <p class="lightbox-hint">Pinch or scroll to zoom. Tap outside, or press Escape, to close.</p>
</div>

<script src="assets/app.js"></script>
<script src="assets/place-time.js"></script>
</body>
</html>
'''
    (ROOT / "index.html").write_text(page)

def build_present():
    slides = []
    def slide(kind, inner, label):
        slides.append(f'<section class="slide slide-{kind}" aria-label="{a(label)}">{inner}</section>')
    slide("title", f'''<p class="kicker">Reopen the Record · a cold case</p>
      <h1>Bathurst, 1824 → Myall Creek, 1838</h1>
      <p class="big-q">{e(QUESTION)}</p>
      <p class="hint">Press → or space to begin. F for full screen.</p>''', "Title")
    slide("ack", f'''<p class="kicker">Before we begin</p>
      <p class="ack-text">{e(ACK.split(" It uses")[0])}</p>
      <p class="small">{e(ADVISORY)}</p>''', "Acknowledgement")
    nb = "".join(f"<p>{e(t)}</p>" for k, t in OPENER if k in ("p", "close"))
    slide("opener", f'''<p class="kicker">The opening page <span class="tag-imag">Imagined: written for this case, based on real records</span></p>
      <div class="nb">{nb}</div>''', "Opener")
    slide("read", f'''<p class="kicker">Read · what is agreed</p><h2>Bathurst, 1824</h2>
      <ul class="pts">
        <li>Wiradjuri Country. Fighting as colonists spread west of the mountains.</li>
        <li>6 August: five colonists tried for the death of an Aboriginal woman. Not guilty.</li>
        <li>14 August: martial law west of Mount York. Ordinary courts set aside.</li>
        <li>Aboriginal deaths: “can only be gathered from conjecture”.</li>
      </ul>''', "Read: Bathurst")
    slide("read", f'''<p class="kicker">Read · what is agreed</p><h2>Myall Creek, 1838</h2>
      <ul class="pts">
        <li>Gamilaraay Country. Sunday 10 June: at least 28 Wirrayaraay people killed by stockmen.</li>
        <li>A convict hutkeeper did not go with them, and later gave evidence. A magistrate investigated. Eleven arrested.</li>
        <li>First trial: not guilty. Second trial: seven guilty.</li>
        <li>18 December 1838: seven men hanged.</li>
      </ul>''', "Read: Myall Creek")
    slide("map", f'''<p class="kicker">Place and time</p>{PLACE_TIME.replace('<h3>Place and time</h3>', '')}''', "Place and time")
    slide("ask", f'''<p class="kicker">Ask · the same three questions, every witness</p>
      <ol class="three"><li>{e(Q3[0])}</li><li>{e(Q3[1])}</li><li>{e(Q3[2])}</li></ol>''', "The three questions")
    for i, w in enumerate(WITNESSES, 1):
        qs = "".join(f"<li>{e(q)}</li>" for q in w["quotes"])
        slide("witness", f'''<p class="kicker">Witness {i} of 3</p>
      <div class="wit"><img src="{w['img']}" alt="{a(w['alt'])}"><div><h2>{e(w['name'])}</h2><p class="role">{e(w['role'])}</p></div></div>
      <blockquote>{e(w['short_quote'])}</blockquote>
      <button type="button" class="reveal-btn" aria-expanded="false">Show the source</button>
      <div class="reveal" hidden>
        <ul class="allq">{qs}</ul>
        <p class="srcline">{e(w['src'])} <a href="{w['link'][0]}" target="_blank" rel="noopener">{e(w['link'][1])} ↗</a></p>
      </div>
      <p class="qs3">{e(Q3[0])} · {e(Q3[1])} · {e(Q3[2])}</p>''', f"Witness {i}: {w['name']}")
    opts = "".join(f"<li>{e(o)}</li>" for o in FINDING_OPTIONS)
    slide("decide", f'''<p class="kicker">Decide</p><h2>{e(QUESTION)}</h2>
      <ol class="opts">{opts}</ol>
      <p class="hint">Vote with your hands, then say why. “We can’t know” is an honest answer.</p>''', "Decide")
    slide("matters", f'''<p class="kicker">Why it still matters</p>
      <p class="ack-text">{e(WHY_MATTERS)}</p>
      <p class="small">Friends of Myall Creek Memorial: myallcreek.org · National Museum of Australia: Defining Moments</p>''', "Why it matters")
    slide("qr", f'''<p class="kicker">Try it on your phone</p>
      <div class="qrrow"><img class="qr" src="assets/myall-creek-app-qr-scales.png" alt="QR code for {APP_LABEL}"><div>
      <p class="url">{APP_LABEL}</p><p>No login. No download. Read, Ask, Decide.</p>
      <p class="small">Deep Time: robmac10.github.io/65000-years</p></div></div>''', "QR code")
    n = len(slides)
    page = f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Presenter view · {e(TITLE)} · Reopen the Record</title>
<meta name="robots" content="noindex, nofollow">
<link rel="stylesheet" href="assets/image-fit.css">
<link rel="stylesheet" href="assets/place-time.css">
<link rel="stylesheet" href="assets/present.css">
</head>
<body class="present">
<header class="pbar">
  <a href="index.html" class="back">← Student app</a>
  <span class="pcount" aria-live="polite"><span id="pnum">1</span> / {n}</span>
  <button type="button" id="fs" class="pbtn">Full screen</button>
</header>
<main id="deck">
{chr(10).join(slides)}
</main>
<nav class="pnav" aria-label="Slide controls">
  <button type="button" id="prev" class="pbtn big">← Back</button>
  <button type="button" id="next" class="pbtn big">Next →</button>
</nav>
<div id="portrait-lightbox" class="lightbox" hidden></div>
<script src="assets/present.js"></script>
<script src="assets/place-time.js"></script>
</body>
</html>
'''
    (ROOT / "present.html").write_text(page)

build_index(); build_present(); print("built")
