# SAD Unit 3: Analysis
>
> **Exam Focus:** This is the most critical unit. Expect a major question on drawing DFDs (Context to Level 2/3) and logic modeling (Decision Tables/Trees).

## 3.1 Determining System Requirements

### 3.1.1 Traditional Methods

* **Interviewing:** Face-to-face or group discussions.
  * *Open-Ended Questions:* "What do you think about the current system?" (Encourages detail).
  * *Closed-Ended Questions:* "Do you use the 'Report' feature daily?" (Yes/No).
* **Questionnaires:** Surveys distributed to many people. Good for quantitative data but low response rates.
* **Direct Observation:** Watching users work. Good for seeing *actual* vs. *described* processes.
* **Document Analysis:** Reviewing forms, reports, and manuals to understanding existing data/rules.

### 3.1.2 Contemporary Methods

* **Joint Application Design (JAD):** (See Unit 1). Intensive workshops.
* **Prototyping:** Iterative building of system versions.
* **Business Process Reengineering (BPR):** Radical redesign of processes to achieve dramatic improvements.

## 3.2 Structuring System Process Requirements

### 3.2.1 Data Flow Diagrams (DFD) - *Major Exam Topic*

Graphic representation of data movement in an organization.

* **Gane-Sarson Notation:**
  * **Process:** Rounded rectangle (Verb + Noun). Transforming data.
  * **Data Store:** Open-ended rectangle (Noun). Data at rest.
  * **Source/Sink (External Entity):** Square/Rectangle (Noun). Origin/Destination of data.
  * **Data Flow:** Arrow (Noun). Data in motion.

### 3.2.2 DFD Levels

1. **Context Diagram (Level 0):**
    * ONE single process (0) representing the entire system.
    * Shows all external entities and data flows in/out of the system.
    * NO data stores unless they are external to the system's control.
2. **Level 0 Diagram:**
    * Decomposes the Context Diagram's single process into major subsystems (1.0, 2.0, 3.0...).
    * Shows major data stores.
    * **Balancing:** Must have same inputs/outputs as Context Diagram.
3. **Level 1 Diagram:**
    * Decomposes ONE specific Level 0 process (e.g., Process 1.0 becomes 1.1, 1.2, 1.3).
    * Shows internal logic/steps of that major process.
4. **Level n Diagrams:** Further decomposition until primitive processes (calculated logic) are reached.

### 3.2.3 DFD Rules

* **No Black Holes:** A process cannot have only inputs.
* **No Miracles:** A process cannot have only outputs.
* **Data Store Rules:** Data cannot move directly from store to store, or entity to store. Must go through a **process**.
* **Data Flow:** Flows must have a label (except basic read/write to store sometimes).

## 3.3 Logic Modeling

### 3.3.1 Decision Tables - *Practical Q*

A matrix representation of logic for decisions that involve conditions and actions.

* **Conditions:** Variables that determine the action (e.g., "Is Customer Premium?", "Is Order > $50?").
* **Actions:** What happens (e.g., "Apply 5% Discount", "Free Shipping").
* **Rules:** Combinations of conditions (Yes/No) leading to specific actions.

**Structure:**

| | Rule 1 | Rule 2 | Rule 3 |
| :--- | :---: | :---: | :---: |
| **Conditions** | | | |
| Discount > $50? | Y | N | Y |
| Member? | Y | Y | N |
| **Actions** | | | |
| Give 10% Off | X | | |
| Give 5% Off | | X | |
| No Discount | | | X |

### 3.3.2 Decision Trees

A graphical representation (tree-like structure) of decision logic.

* **Nodes:** Decision points (Conditions).
* **Branches:** Possible values (Yes/No).
* **Leaves:** Outcomes (Actions).
* *Use when:* Sequence of decisions matters or logic is asymmetric.

## 3.4 Conceptual Data Modeling (ER Diagrams)

* **Entity:** Person, place, object, event (Rectangle).
* **Attribute:** Property of an entity (Oval).
  * *Identifier (Key):* Uniquely identifies an instance (Underlined).
* **Relationship:** Association between entities (Diamond).
* **Cardinality:**
  * **1:1** (One-to-One)
  * **1:N** (One-to-Many)
  * **M:N** (Many-to-Many)
