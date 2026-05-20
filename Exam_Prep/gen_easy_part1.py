import os
CSS = """@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter',sans-serif;background:#0a0a1a;color:#c8cad0;line-height:1.8;padding:24px}
.wrap{max-width:920px;margin:auto}
.hero{text-align:center;padding:36px 20px;background:linear-gradient(135deg,#8b5cf6,#ec4899,#f59e0b);border-radius:20px;margin-bottom:36px}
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
def vs(left_title, left, right_title, right):
    return f'<div class="vs"><div class="vs-box"><h4>{left_title}</h4><p>{left}</p></div><div class="vs-box"><h4>{right_title}</h4><p>{right}</p></div></div>'
def diagram(text):
    return f'<div class="diagram">{text}</div>'

units = []

# UNIT 1
u1 = '<div class="unit"><div class="unit-title">Unit 1: Foundations for Systems Development</div>'
u1 += topic("What is a System & Why Study SAD?",
    analogy("Think of a hospital. Doctors, nurses, labs, pharmacy — all PARTS working TOGETHER to heal patients. That's a system. SAD teaches you how to BUILD the information systems that keep such complex organizations running.") +
    "<p><b>A system</b> is a set of interrelated components working together for a common goal. It has inputs, processes, outputs, a boundary, and feedback.</p>" +
    "<p><b>Information System (IS)</b> = People + Procedures + Software + Hardware + Data, all organized to process information for an organization.</p>")
u1 += topic("The SDLC — The Master Blueprint",
    analogy("Building a house: you don't start laying bricks randomly. You PLAN (budget, permits), ANALYZE (what rooms do you need?), DESIGN (blueprints), BUILD (construction), and MAINTAIN (fix leaks, repaint). SDLC is the same for software.") +
    "<p><b>5 Phases — remember PADIM:</b></p><ol>" +
    "<li><b>Planning:</b> Is this project worth doing? Feasibility study, project charter, baseline plan.</li>" +
    "<li><b>Analysis:</b> WHAT should the system do? Gather requirements using interviews, JAD, DFDs, ERDs.</li>" +
    "<li><b>Design:</b> HOW will it work? Database design, UI design, interface design.</li>" +
    "<li><b>Implementation:</b> BUILD it. Code, test (unit→integration→system→acceptance), install, train users.</li>" +
    "<li><b>Maintenance:</b> KEEP it alive. Fix bugs, add features. <em>Longest and most expensive phase (60-80% of budget).</em></li></ol>")
u1 += topic("Waterfall vs Agile — The Big Debate",
    analogy("Waterfall = building a bridge. You plan everything perfectly upfront because you can't change the foundation once concrete is poured. Agile = writing a novel. You write chapter by chapter, get reader feedback, and can change the plot as you go.") +
    vs("Waterfall", "Sequential phases. Heavy documentation. One final delivery. Best for stable, well-known requirements (government, defense).",
       "Agile", "Iterative sprints (1-4 weeks). Working software over docs. Continuous user feedback. Best for evolving requirements (startups, apps).") +
    "<p><b>Agile Manifesto values:</b> Individuals over processes, Working software over documentation, Customer collaboration over contract negotiation, Responding to change over following a plan.</p>")
u1 += topic("Other Methodologies: Prototyping, RAD, Spiral",
    "<ul><li><b>Prototyping:</b> Build a quick rough version → show user → get feedback → refine or discard. " +
    analogy("Like a fashion designer making a sample dress before mass production.") + "</li>" +
    "<li><b>RAD (Rapid Application Development):</b> Speed-focused. Uses CASE tools, visual programming, and reusable components to deliver fast. Best for small projects.</li>" +
    "<li><b>Spiral:</b> Each loop = Planning → Risk Analysis → Engineering → Evaluation. Unique feature: <em>explicit risk analysis at every iteration</em>. Best for large, high-risk projects.</li></ul>")
u1 += topic("Project Management — IPEC",
    "<p><b>4 Phases:</b> <em>Initiation</em> (scope, Project Charter) → <em>Planning</em> (WBS, Gantt chart, schedule) → <em>Execution</em> (do the work, monitor progress) → <em>Closedown</em> (deliver product, release team).</p>" +
    vs("Gantt Chart", "Horizontal bars against calendar. Great for seeing duration. Poor for showing dependencies between tasks.",
       "Network Diagram (PERT/CPM)", "Boxes and arrows. Great for task dependencies and identifying the Critical Path (longest sequence, zero slack — any delay = project delay)."))
u1 += topic("CASE Tools — The Analyst's Toolkit",
    analogy("CASE tools are to a systems analyst what AutoCAD is to an architect — they automate the tedious drawing and checking work.") +
    "<p><b>Components (DR. CAP):</b></p><ul>" +
    "<li><b>D</b>iagramming tools — draw DFDs, ERDs, UML</li>" +
    "<li><b>R</b>epository — central database of ALL project info (the HEART)</li>" +
    "<li><b>C</b>ode generators — auto-generate SQL/code from models</li>" +
    "<li><b>A</b>nalysis tools — check diagrams for errors (black holes, miracles)</li>" +
    "<li><b>P</b>resentation — generate reports and screen mockups</li></ul>")
u1 += '</div>'
units.append(u1)

# UNIT 2
u2 = '<div class="unit"><div class="unit-title">Unit 2: Planning</div>'
u2 += topic("Feasibility Study — TELOS",
    analogy("Before opening a restaurant, you ask: Can I cook? (Technical) Will I make profit? (Economic) Do I need a license? (Legal) Will people come? (Operational) Can I open by Dashain? (Schedule). That's TELOS!") +
    "<ul><li><b>T</b>echnical — Do we have the hardware, software, and skills?</li>" +
    "<li><b>E</b>conomic — Does the money saved/earned justify the cost? (NPV, ROI, Break-even)</li>" +
    "<li><b>L</b>egal — Does it comply with laws (privacy, copyright, GDPR)?</li>" +
    "<li><b>O</b>perational — Will users actually USE it? (Most projects fail here!)</li>" +
    "<li><b>S</b>chedule — Can we deliver on time?</li></ul>")
u2 += topic("The Money Math — NPV, ROI, Break-Even",
    analogy("Rs 1,000 today is worth MORE than Rs 1,000 next year (because you could invest today's money). NPV accounts for this 'time value of money' by discounting future cash flows.") +
    "<p><b>Formulas:</b></p><ul>" +
    "<li><b>PV Factor:</b> 1/(1+r)^t — where r = discount rate, t = year</li>" +
    "<li><b>NPV:</b> Sum of (Net Cash Flow × PV Factor for each year) − Initial Cost. <em>Positive = go ahead!</em></li>" +
    "<li><b>ROI:</b> (Total PV Benefits − Total PV Costs) / Total PV Costs</li>" +
    "<li><b>Break-Even:</b> Year when cumulative PV of benefits = cumulative PV of costs</li></ul>" +
    "<p><b>Tangible</b> benefits = measurable in money (reduced labor). <b>Intangible</b> = can't easily measure (better morale).</p>" +
    "<p><b>One-time</b> costs = buying server. <b>Recurring</b> = monthly hosting fees.</p>")
u2 += topic("Project Selection & The Baseline Project Plan",
    "<p><b>Project identification process:</b> Identify → Classify & Rank → Select</p>" +
    vs("Top-Down Planning", "From CEO/steering committee. Strategic, broad scope, high budget. Example: 'Migrate entire company to cloud.'",
       "Bottom-Up Planning", "From end-users/department managers. Solve immediate problems, narrow scope. Example: 'Fix the broken payroll form.'") +
    "<p><b>Baseline Project Plan (BPP) — IS-FM:</b></p><ul>" +
    "<li><b>I</b>ntroduction — project scope & recommendation</li>" +
    "<li><b>S</b>ystem Description — alternatives considered</li>" +
    "<li><b>F</b>easibility Assessment — TELOS details + NPV calculations</li>" +
    "<li><b>M</b>anagement Issues — team, Gantt charts, schedules</li></ul>" +
    "<p>BPP goes through a <b>Structured Walkthrough</b> (peer review by steering committee). If approved → project enters Analysis phase.</p>")
u2 += '</div>'
units.append(u2)

# UNIT 3
u3 = '<div class="unit"><div class="unit-title">Unit 3: Analysis</div>'
u3 += topic("Gathering Requirements — Traditional vs Modern",
    analogy("Traditional = a detective visiting witnesses one by one. JAD = getting all witnesses in one room and solving the case together in 3 days.") +
    "<p><b>Traditional (IQ-OD):</b></p><ul>" +
    "<li><b>I</b>nterviews — one-on-one or group, structured or unstructured</li>" +
    "<li><b>Q</b>uestionnaires — surveys for large user bases</li>" +
    "<li><b>O</b>bservation — watching users work. Beware <em>Hawthorne Effect</em> (people change behavior when watched!)</li>" +
    "<li><b>D</b>ocument Analysis — reading existing forms, manuals, reports</li></ul>" +
    "<p><b>Contemporary — JAD (Joint Application Design):</b> All stakeholders in one room, trained session leader, scribe documents everything. Replaces months of interviews with days of intense meetings. Benefits: speed, consensus, user ownership.</p>" +
    "<p><b>Radical — BPR:</b> Don't improve the old system — completely redesign from scratch.</p>")
u3 += topic("DFDs — Data Flow Diagrams",
    analogy("A DFD is like a plumbing diagram for data. It shows where data comes from (faucets), where it flows (pipes), where it gets processed (water treatment), and where it's stored (tanks). It does NOT show timing or sequence!") +
    "<p><b>4 Components:</b></p><ul>" +
    "<li><b>Process</b> (circle) — transforms data</li>" +
    "<li><b>Data Flow</b> (arrow) — data in motion</li>" +
    "<li><b>Data Store</b> (open rectangle) — data at rest</li>" +
    "<li><b>External Entity</b> (rectangle) — source/sink outside system</li></ul>" +
    "<p><b>Levels:</b> Context Diagram (whole system = 1 process, NO data stores) → Level-0 DFD (explodes into sub-processes + data stores) → Level-1 DFD (further decomposition)</p>" +
    "<p><b>🚨 Fatal DFD Errors:</b></p><ul>" +
    "<li>Entity → Entity (FORBIDDEN — must go through process)</li>" +
    "<li>Entity → Data Store (FORBIDDEN)</li>" +
    "<li>Data Store → Data Store (FORBIDDEN)</li>" +
    "<li>Black Hole = process with input but no output</li>" +
    "<li>Miracle = process with output but no input</li></ul>" +
    "<p><b>Balancing Rule:</b> When you decompose a process, inputs/outputs must match between parent and child DFDs.</p>")
u3 += topic("ERDs — Entity Relationship Diagrams",
    analogy("If DFDs show data MOVING (verbs — 'Order flows to Kitchen'), ERDs show data SITTING (nouns — 'Customer HAS a Name and Address'). DFDs = plumbing. ERDs = the storage tanks' internal structure.") +
    "<p><b>3 Components:</b></p><ul>" +
    "<li><b>Entity</b> (Rectangle) — a noun: STUDENT, COURSE, ORDER</li>" +
    "<li><b>Attribute</b> (Oval) — properties: Name, ID (primary key is <u>underlined</u>)</li>" +
    "<li><b>Relationship</b> (Diamond) — verb connecting entities: ENROLLS, PLACES</li></ul>" +
    "<p><b>Cardinalities:</b></p><ul>" +
    "<li><b>1:1</b> — One Manager manages One Department (rare)</li>" +
    "<li><b>1:N</b> — One Customer places Many Orders (most common)</li>" +
    "<li><b>M:N</b> — Many Students enroll in Many Courses (must be resolved with Associative Entity!)</li></ul>" +
    "<p><b>Logic Modeling:</b> Decision Tables (matrix of conditions→actions) and Decision Trees (graphical sequential choices) model complex business rules.</p>")
u3 += '</div>'
units.append(u3)

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SAD Made Easy -- Part 1 (Units 1-3)</title><style>{CSS}</style></head>
<body><div class="wrap">
<div class="hero"><h1>SAD Made Easy -- Part 1</h1><p>Units 1-3 | Foundations, Planning & Analysis</p></div>
{''.join(units)}
<div class="nav"><a href="sad_easy_guide_part2.html">Part 2: Units 4-6 --></a></div>
</div></body></html>"""

out = os.path.join(os.path.dirname(__file__), "sad_easy_guide_part1.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Generated: {out}")
