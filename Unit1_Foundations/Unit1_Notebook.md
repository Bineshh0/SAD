# SAD Unit 1: Foundations for Systems Development
>
> **Exam Focus:** This unit often has long questions on SDLC phases, Agile vs. Traditional models, and Project Management calculations (CPM/PERT).

## 1.1 The Systems Development Environment

### 1.1.1 Introduction to Information Systems (IS)

An **Information System (IS)** is an interrelated set of components (hardware, software, data, people, processes) that collect, process, store, and distribute information to support decision-making.

**Key Components:**

* **Input:** Raw data capture.
* **Processing:** Converting data into meaningful information.
* **Output:** Transferring processed info to users.
* **Storage:** Saving data for future use.
* **Control:** Ensuring system operates according to procedures.

### 1.1.2 Types of Information Systems

| System Type | Level | Purpose | Example |
| :--- | :--- | :--- | :--- |
| **TPS** (Transaction Processing System) | Operational | Records daily routine transactions. Essential for business survival. | Payroll, Order Processing, ATM. |
| **MIS** (Management Information System) | Management | Provides reports on current performance based on TPS data. | Sales analysis, Inventory report. |
| **DSS** (Decision Support System) | Management | Supports semi-structured decisions using data models and "what-if" analysis. | Financial planning, Loan approval. |
| **EIS** (Executive Information System) | Strategic | Supports long-term strategic decisions. Highly visual (dashboards). | Market trend analysis, 5-year forecasting. |

### 1.1.3 Systems Development Life Cycle (SDLC) - *High Exam Probability*

The traditional methodology used to develop, maintain, and replace information systems.

**Phases:**

1. **Planning:**
    * Identify the problem/need.
    * Feasibility Study (Can we build it?).
    * Project Plan creation.
2. **Analysis:**
    * Understand *what* the system should do.
    * Gather requirements (Interviews, JAD).
    * Process Modeling (DFD) and Logic Modeling.
3. **Design:**
    * **Logical Design:** Business aspects (Forms, Reports, Databases) independent of technology.
    * **Physical Design:** Technical specifications (Hardware, Programming language, OS).
4. **Implementation:**
    * Coding and Testing (Unit, System, Acceptance).
    * Installation (Direct, Parallel, Phased, Pilot).
    * Training users.
5. **Maintenance:**
    * Fixing bugs (Corrective).
    * Adapting to new environments (Adaptive).
    * Adding new features (Perfective).

### 1.1.4 CASE Tools (Computer-Aided Software Engineering)

Software tools that provide automated support for some portion of the systems development process.

* **Upper CASE:** Supports Planning, Analysis, and Design.
* **Lower CASE:** Supports Implementation (Code generation) and Maintenance.
* **Benefits:** Improves quality, speed, and consistency of development.

---

## 1.2 Other Approaches to Systems Development

### 1.2.1 Prototyping

Building a scaled-down working version of the system to demonstrate features and get user feedback.

* **Pros:** Users see functionality early; requirements are clarified.
* **Cons:** Solution may be "quick and dirty"; rigorous testing might be skipped.

### 1.2.2 Joint Application Design (JAD) - *Short Note Topic*

Structured meetings where users, managers, and analysts work together for several days to define requirements.

* **Key Roles:** Facilitator (runs meeting), Scribe (notes), Users (experts), Sponsor (funds project).
* **Benefit:** Reduces conflict and time spent on requirements gathering.

### 1.2.3 Rapid Application Development (RAD)

Methodology to decrease design/implementation time by using prototyping, JAD, and CASE tools. Focus is on *speed*.

### 1.2.4 Agile Methodologies

Focuses on iterative development, quick delivery, and adaptability over rigid processes (like Waterfall).

* **Manifesto Principles:**
  * Individuals and interactions > Processes and tools.
  * Working software > Comprehensive documentation.
  * Customer collaboration > Contract negotiation.
  * Responding to change > Following a plan.
* **eXtreme Programming (XP):** Short cycles, pair programming, code reviews, simple design.
* **Scrum:** Sprints (2-4 weeks), Daily Standups, Product Backlog.

---

## 1.3 Managing the Information Systems Project

### 1.3.1 Project Fundamentals

* **Project:** A temporary endeavor with a start and end date to create a unique product.
* **Project Manager:** Responsible for initiation, planning, execution, and closing.
* **Deliverable:** A tangible output (e.g., Report, Code, Plan).

### 1.3.2 Gantt Charts vs. Network Diagrams

* **Gantt Chart:** Bar chart showing **start/end dates** and task durations. Good for tracking "when".
* **Network Diagram (PERT/CPM):** Shows task **dependencies** and critical paths. Good for tracking "logic" and "order".

### 1.3.3 Estimating Time (PERT) - *Important Formula*

When task durations are uncertain, use this formula to find **Expected Time (ET)**:

$$ ET = \frac{o + 4r + p}{6} $$

Where:

* $o$ = Optimistic time (best case)
* $r$ = Realistic time (most likely)
* $p$ = Pessimistic time (worst case)

**Example:**

* Best case: 2 days, Likely: 5 days, Worst: 14 days.
* $ET = (2 + 4(5) + 14) / 6 = (2 + 20 + 14) / 6 = 36 / 6 = 6$ days.

### 1.3.4 Critical Path Method (CPM)

The **Critical Path** is the sequence of tasks with **zero slack** time. It determines the **shortest possible time** to complete the project.

* If a critical task is delayed, the *entire project* is delayed.
