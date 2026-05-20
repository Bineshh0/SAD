import os
CSS = """@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter',sans-serif;background:#0a0a1a;color:#c8cad0;line-height:1.8;padding:24px}
.wrap{max-width:920px;margin:auto}
.hero{text-align:center;padding:36px 20px;background:linear-gradient(135deg,#6366f1,#0ea5e9,#10b981);border-radius:20px;margin-bottom:36px}
.hero h1{font-size:2em;color:#fff;font-weight:700} .hero p{color:rgba(255,255,255,0.85);margin-top:6px}
.unit{background:linear-gradient(135deg,#1e1b4b,#172554);border:1px solid #312e81;border-radius:18px;padding:28px;margin:28px 0}
.unit-title{font-size:1.4em;font-weight:700;color:#a78bfa;margin-bottom:18px;padding-bottom:10px;border-bottom:2px solid #312e81}
.topic{background:rgba(15,15,35,0.7);border:1px solid rgba(100,100,180,0.15);border-radius:14px;padding:18px 22px;margin:14px 0;transition:all .3s}
.topic:hover{border-color:rgba(139,92,246,0.4);transform:translateY(-1px)}
.topic-title{color:#fbbf24;font-weight:700;font-size:1.05em;margin-bottom:8px}
.analogy{background:rgba(16,185,129,0.1);border-left:3px solid #10b981;padding:10px 14px;border-radius:0 10px 10px 0;margin:10px 0;color:#6ee7b7;font-size:0.92em}
b{color:#34d399} em{color:#f472b6;font-style:normal}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0}
.vs-box{background:rgba(30,30,60,0.6);padding:12px;border-radius:10px;border:1px solid #2d2d4a}
.vs-box h4{color:#a78bfa;margin-bottom:6px;font-size:0.95em}
ul,ol{margin:8px 0 8px 20px} li{margin:4px 0}
.diagram{background:#12122a;border:2px dashed #6366f1;border-radius:12px;padding:16px;text-align:center;font-family:monospace;white-space:pre;margin:10px 0;color:#c4b5fd;font-size:0.9em}
.nav{text-align:center;margin-top:32px;padding:16px;background:rgba(20,20,40,0.6);border-radius:12px}
.nav a{color:#a78bfa;text-decoration:none;margin:0 12px;font-weight:600}"""

def topic(title, content):
    return f'<div class="topic"><div class="topic-title">{title}</div>{content}</div>'
def analogy(text):
    return f'<div class="analogy">{text}</div>'
def vs(lt, l, rt, r):
    return f'<div class="vs"><div class="vs-box"><h4>{lt}</h4><p>{l}</p></div><div class="vs-box"><h4>{rt}</h4><p>{r}</p></div></div>'
def diagram(text):
    return f'<div class="diagram">{text}</div>'

units = []

# UNIT 4
u4 = '<div class="unit"><div class="unit-title">Unit 4: Design</div>'
u4 += topic("Database Normalization — The KEY Mantra",
    analogy("Imagine a spreadsheet where one cell has 'Math, Science, English' crammed in. That's a MESS. Normalization is like giving each subject its own row so you can sort, search, and update without breaking things.") +
    "<p><b>Why normalize?</b> To prevent 3 anomalies:</p><ul>" +
    "<li><b>Insertion Anomaly:</b> Can't add a new course unless a student enrolls in it</li>" +
    "<li><b>Deletion Anomaly:</b> Deleting last student in a course loses the course info</li>" +
    "<li><b>Update Anomaly:</b> Changing a professor's name requires updating 500 rows</li></ul>" +
    '<p><b>"The KEY, the Whole KEY, and Nothing But the KEY"</b></p><ul>' +
    "<li><b>1NF:</b> Atomic values only. No repeating groups. Every row has a KEY.</li>" +
    "<li><b>2NF:</b> No partial dependency — every column depends on the WHOLE KEY (matters only with composite keys).</li>" +
    "<li><b>3NF:</b> No transitive dependency — columns depend on NOTHING BUT THE KEY (non-key can't depend on another non-key).</li></ul>")
u4 += topic("ERD to Tables — The Mapping Rules",
    analogy("Converting ERD to tables is like translating a map into driving directions. The map shows relationships; the tables are the actual database structure.") +
    "<p><b>Rule for 1:N:</b> Put the foreign key on the MANY side. One Customer → Many Orders? Put CustomerID in the Orders table.</p>" +
    "<p><b>Rule for M:N:</b> Create a 3rd junction table with a composite primary key from both sides. Students ↔ Courses → Enrollment[StudentID, CourseID].</p>" +
    "<p><b>Rule for 1:1:</b> Put FK on either side (usually the one with mandatory participation).</p>" +
    "<p><b>Merging Relations:</b> After conversion, merge tables with the same primary key. Watch for synonyms (same data, different names) and homonyms (same name, different data).</p>")
u4 += topic("Designing Forms & Reports",
    vs("Form (INPUT)", "User enters data INTO it. Active. Example: registration form, order entry screen.",
       "Report (OUTPUT)", "User reads data FROM it. Passive. Example: monthly sales summary, inventory report.") +
    "<p><b>Usability — SAS:</b></p><ul>" +
    "<li><b>S</b>peed — How fast can the user complete the task?</li>" +
    "<li><b>A</b>ccuracy — Does the UI prevent errors? (dropdowns > free text)</li>" +
    "<li><b>S</b>atisfaction — Is it pleasant to use?</li></ul>" +
    "<p><b>Formatting rules:</b> Text = left-aligned, Numbers = right-aligned. Meaningful titles with timestamps. Highlight selectively (overuse = clutter).</p>")
u4 += topic("Interfaces & Dialogues",
    analogy("An interface is a single room in a building (buttons, fields, menus). A dialogue is the hallway connecting rooms (the sequence: Login → Dashboard → Settings → Logout).") +
    "<p><b>Interface</b> = single screen providing controls for interaction.</p>" +
    "<p><b>Dialogue</b> = sequence of screens to complete a task.</p>" +
    "<p><b>Key principles:</b></p><ul>" +
    "<li><b>Feedback:</b> System must ALWAYS tell user it's working. Blank screen = panic.</li>" +
    "<li><b>Error messages:</b> Never use jargon or blame. 'Please enter digits only' NOT 'FATAL ERROR 0x82'.</li>" +
    "<li><b>Reversibility:</b> Always provide a 'Back' or 'Undo' button. Never trap the user.</li></ul>")
u4 += '</div>'
units.append(u4)

# UNIT 5
u5 = '<div class="unit"><div class="unit-title">Unit 5: Implementation & Maintenance</div>'
u5 += topic("4 Installation Approaches — D-P-P-P",
    analogy("Moving to a new house: Direct = move everything in one day, burn the old house. Parallel = live in BOTH houses for a month. Pilot = move just the kitchen first, test it. Phased = move one room per week.") +
    "<ul><li><b>Direct (Do or Die):</b> Instant switch. Highest risk, lowest cost. No fallback if it fails.</li>" +
    "<li><b>Parallel (Play Safe):</b> Run old + new simultaneously. Lowest risk, highest cost. Old system is safety net.</li>" +
    "<li><b>Pilot (Probe First):</b> Deploy at one location, test, then expand. Moderate risk.</li>" +
    "<li><b>Phased (Piece by Piece):</b> Replace one module at a time. Gradual transition.</li></ul>")
u5 += topic("Testing Hierarchy — U-I-S-A",
    analogy("Building a car: Unit test = test each bolt. Integration = test if engine connects to transmission. System = test the whole car on a track. Acceptance = customer test drives and says 'I'll buy it!'") +
    "<ol><li><b>Unit Testing:</b> Individual modules tested in isolation.</li>" +
    "<li><b>Integration Testing:</b> Modules combined and tested together.</li>" +
    "<li><b>System Testing:</b> Entire system tested as a whole.</li>" +
    "<li><b>Acceptance Testing:</b> End-user validates. <em>Alpha</em> = at developer's site. <em>Beta</em> = at user's real site.</li></ol>" +
    "<p>Also know: <b>Desk Checking</b> (read code manually), <b>Walkthrough</b> (peer review), <b>Inspection</b> (formal review with checklist).</p>")
u5 += topic("4 Types of Maintenance — CAPP",
    analogy("Your car after purchase: Corrective = fixing a flat tire (bug). Adaptive = switching to winter tires (new environment). Perfective = adding a turbo engine (new feature). Preventive = changing oil before it breaks (future-proofing).") +
    "<ul><li><b>C</b>orrective (~20%): Fix existing bugs and defects.</li>" +
    "<li><b>A</b>daptive (~25%): Adjust to new environments — OS upgrade, new database version.</li>" +
    "<li><b>P</b>erfective (~50%): Add new features, improve performance. <em>LARGEST share!</em></li>" +
    "<li><b>P</b>reventive (~5%): Restructure code, add documentation to prevent future problems.</li></ul>" +
    "<p><b>Critical facts:</b> Maintenance = <em>60-80% of total IS budget</em>. MTBF (Mean Time Between Failures) should increase over time — if flat, deep problems exist.</p>")
u5 += topic("Documentation & Support",
    vs("System Documentation", "For maintenance programmers. Covers internal design, architecture, code specs, data dictionaries.",
       "User Documentation", "For end-users. Covers how-to guides, tutorials, FAQs, online help.") +
    "<p><b>Training:</b> Must happen BEFORE or DURING installation, not after! Best approach: train power users first (train-the-trainer).</p>" +
    "<p><b>Reverse Engineering</b> = Code → Design (understand old system). <b>Reengineering</b> = Code → Better Code (improve without changing behavior).</p>")
u5 += '</div>'
units.append(u5)

# UNIT 6
u6 = '<div class="unit"><div class="unit-title">Unit 6: Object-Oriented Development</div>'
u6 += topic("OO Characteristics — ME-I-PAI",
    analogy("Think of a TV remote: you press 'Volume Up' (abstraction — you don't care HOW it works internally). The internals are hidden (encapsulation). A smart remote inherits all features of a basic remote (inheritance). The same 'Play' button works differently for TV vs DVD (polymorphism).") +
    "<ul><li><b>M</b>odularity — break system into small manageable pieces</li>" +
    "<li><b>E</b>ncapsulation — hide internals, expose only what's needed (data hiding)</li>" +
    "<li><b>I</b>nheritance — child class gets parent's attributes/methods for free</li>" +
    "<li><b>P</b>olymorphism — same method name, different behavior (draw() for Circle vs Square)</li>" +
    "<li><b>A</b>bstraction — show essential features, hide complexity</li>" +
    "<li><b>I</b>dentity — every object is unique (like your citizenship ID)</li></ul>")
u6 += topic("Class Diagrams — AAC-ID Relationships",
    "<p>Each class box: <b>Name</b> (top) | <b>Attributes</b> (middle, with types) | <b>Methods</b> (bottom). Visibility: + public, - private, # protected.</p>" +
    "<p><b>5 Relationships:</b></p><ul>" +
    "<li><b>A</b>ssociation (solid line) — 'knows about' (Student enrolls in Course)</li>" +
    "<li><b>A</b>ggregation (hollow diamond ◇) — weak 'has-a' (Department has Professors — professors survive alone)</li>" +
    "<li><b>C</b>omposition (filled diamond ◆) — strong 'has-a' (House has Rooms — destroy house = destroy rooms)</li>" +
    "<li><b>I</b>nheritance (hollow triangle △) — 'is-a' (Dog IS-A Animal)</li>" +
    "<li><b>D</b>ependency (dashed arrow) — 'uses temporarily' (Order uses PaymentGateway)</li></ul>")
u6 += topic("Use Case Diagrams — Include vs Extend",
    analogy("Ordering food: 'Place Order' INCLUDES 'Verify Payment' (you MUST pay — mandatory). 'Place Order' is EXTENDED BY 'Apply Coupon' (optional — order is complete without it).") +
    "<p><b>Components:</b> Actor (stick figure, named by noun), Use Case (oval, named by verb+noun), System Boundary (rectangle).</p>" +
    "<p><b>Include = Inseparable (mandatory):</b> Base UC is INCOMPLETE without it. Arrow → included UC.</p>" +
    "<p><b>Extend = Extra (optional):</b> Base UC is COMPLETE alone. Arrow → base UC.</p>" +
    "<p><b>Generalization:</b> Hollow triangle arrow for parent-child between actors (Admin generalizes User) or use cases.</p>" +
    "<p><em>Actors can be systems too!</em> PayPal API, Email Server, Scheduler are all valid actors.</p>")
u6 += topic("Sequence & Activity Diagrams",
    vs("Sequence Diagram", "Shows object INTERACTIONS over TIME. Objects at top, dashed lifelines going down, messages (arrows) between them. Synchronous = solid arrow (caller waits). Asynchronous = open arrow (caller continues). Return = dashed arrow.",
       "Activity Diagram", "Shows WORKFLOW — step-by-step actions. Decision diamonds, fork/join bars for parallel paths, swimlanes for responsibilities. Like a flowchart on steroids.") +
    "<p><b>State Diagram (SET):</b> Shows lifecycle of ONE object. States (rounded rectangles) connected by Transitions (arrows) triggered by Events. Start = filled circle ●. End = bull's-eye ⊙.</p>")
u6 += topic("UML Diagram Categories",
    vs("4 Structural (COCD)", "<b>C</b>lass — blueprint of objects<br><b>O</b>bject — snapshot with real values<br><b>C</b>omponent — software modules & dependencies<br><b>D</b>eployment — software on physical hardware",
       "4 Behavioral (UASS)", "<b>U</b>se Case — who does what<br><b>A</b>ctivity — workflow with decisions<br><b>S</b>equence — object interactions over time<br><b>S</b>tate — object lifecycle changes") +
    "<p><em>Key insight:</em> Structured approach (DFD+ERD) separates data and processes. OO approach (UML) combines them into objects — data + behavior together. That's why industry moved to OO.</p>")
u6 += '</div>'
units.append(u6)

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SAD Made Easy -- Part 2 (Units 4-6)</title><style>{CSS}</style></head>
<body><div class="wrap">
<div class="hero"><h1>SAD Made Easy -- Part 2</h1><p>Units 4-6 | Design, Implementation & Object-Oriented</p></div>
{''.join(units)}
<div class="nav"><a href="sad_easy_guide_part1.html"><-- Part 1: Units 1-3</a></div>
</div></body></html>"""

out = os.path.join(os.path.dirname(__file__), "sad_easy_guide_part2.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Generated: {out}")
