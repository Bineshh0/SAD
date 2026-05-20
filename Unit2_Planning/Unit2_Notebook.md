# SAD Unit 2: Planning
>
> **Exam Focus:** This unit often has short questions on Feasibility and practical questions on Cost-Benefit Analysis (NPV, ROI).

## 2.1 Identifying and Selecting Systems Development Projects

### 2.1.1 Project Identification

Projects come from two main sources:

* **Top-Down Source:** Management or steering committee.
  * *Examples:* Strategic goals, compliance requirements.
  * *Pros:* Broader perspective, better resource allocation.
* **Bottom-Up Source:** Users or IT development groups.
  * *Examples:* Operational inefficiencies, bug fixes.
  * *Pros:* Addresses immediate needs, high user buy-in.

### 2.1.2 Classifying and Ranking Projects

Evaluation criteria:

* **Value Chain Analysis:** Assesses how the project adds value to the organization's core activities.
* **Strategic Alignment:** Does it fit the long-term goals?
* **Potential Benefits:** Financial and non-financial.
* **Resource Availability:** Do we have the people/money?
* **Project Size/Duration:** Is it manageable?

---

## 2.2 Initiating and Planning Systems Development Projects

### 2.2.1 Feasibility Assessment - *Common Short Q*

The process of determining if a project is worth doing.

* **Economic:** Financial benefits vs. costs. (Cost-Benefit Analysis)
* **Technical:** Can we build it? (Hardware, software, expertise).
* **Operational:** Will users accept it? Does it solve the problem?
* **Schedule:** Can we build it on time?
* **Legal and Contractual:** Are there legal issues?
* **Political:** How do key stakeholders view the project?

### 2.2.2 Economic Feasibility: Cost-Benefit Analysis - *Practical Q*

#### A. Costs and Benefits

* **Tangible Benefits:** Can be measured in dollars (e.g., reduced staff cost, increased sales).
* **Intangible Benefits:** Hard to quantify (e.g., improved morale, better customer service).
* **Tangible Costs:** Hardware, labor, software licenses.
* **Intangible Costs:** Loss of customer goodwill, employee inefficiency during learning curve.
* **One-Time Costs:** Development, hardware purchase.
* **Recurring Costs:** Maintenance, salaries, utilities.

#### B. Financial Analysis Techniques

**1. Net Present Value (NPV)**
Calculates the present value of future cash flows.

* **Formula:** $PV_n = Y \times \frac{1}{(1 + i)^n}$
  * $Y$ = Future value
  * $i$ = Interest rate (discount rate)
  * $n$ = Number of years
* **Calculated NPV:** Sum of PVs of all benefits minus sum of PVs of all costs.
* **Decision:** Positive NPV = Good project.

**2. Return on Investment (ROI)**
Ratio of net benefits to total costs.

* **Formula:** $ROI = \frac{\text{Total Benefits} - \text{Total Costs}}{\text{Total Costs}}$
* **Result:** Usually expressed as a percentage. Higher is better.

**3. Break-Even Analysis (BEA)**
Determines when cumulative benefits equal cumulative costs (Payback Period).

* **Formula:** $BEA = \frac{\text{Yearly NPV Cash Flow} - \text{Overall NPV Cash Flow}}{\text{Yearly NPV Cash Flow}}$

### 2.2.3 Baseline Project Plan (BPP)

The major outcome of the planning phase. It contains:

1. **Introduction:** Problem statement, project scope.
2. **System Description:** Alternatives considered.
3. **Feasibility Assessment:** Economic, technical, operational, etc.
4. **Management Issues:** Team structure, communication plan.

### 2.2.4 Structured Walkthrough

A peer-group review of any product created during the systems development process (e.g., code, design, requirements).

* **Goal:** Find errors early.
* **Roles:** Coordinator, Presenter, User, Secretary, Standards Bearer, Maintenance Oracle.
