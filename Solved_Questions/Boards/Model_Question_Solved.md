# SAD Model Question - Solved

**Full Marks: 60 | Pass Marks: 24 | Credit Hrs: 3**

---

## Section A (2 × 10 = 20)

### Question 1: SDLC Definition and Phases (2+8)

#### Definition (2 marks)
**SDLC (System Development Life Cycle)**: A structured framework that describes the phases involved in developing an information system from initial planning through implementation and maintenance.

#### Phases of SDLC (8 marks)

**Phase 1: Planning**
- Identify need for new/improved system
- Conduct feasibility study (technical, economic, operational)
- Define project scope and objectives
- Develop project schedule and budget

**Phase 2: Analysis**
- Gather detailed requirements
- Study current system (if exists)
- Use techniques: interviews, questionnaires, observation, JAD
- Create logical models (DFDs, ERDs)
- Document requirements specification

**Phase 3: Design**
- Logical Design: What the system should do
- Physical Design: How it will be implemented
- Design outputs: Database schema, UI layouts, system architecture
- Prepare program specifications

**Phase 4: Implementation**
- Coding: Write actual programs
- Testing: Unit, integration, system, acceptance testing
- Documentation: User manuals, technical docs
- Training: Prepare users for new system

**Phase 5: Installation/Deployment**
- Install the system in production environment
- Approaches: Direct, parallel, phased, pilot
- Data conversion and migration
- Go-live activities

**Phase 6: Maintenance**
- Corrective: Fix bugs
- Adaptive: Changes for new requirements
- Perfective: Improvements and enhancements
- Preventive: Prevent future problems

---

### Question 2: NPV, ROI, and Break-Even Analysis (10 marks)

**Given:**
- Benefits: $85,000/year
- One-time costs: $75,000
- Recurring costs: $35,000/year
- Discount rate: 12%
- Time horizon: 5 years

#### Net Present Value (NPV) Calculation

**Net Cash Flow per year** = $85,000 - $35,000 = $50,000/year

**Present Value factors at 12%:**
- Year 1: 1/(1.12)¹ = 0.893
- Year 2: 1/(1.12)² = 0.797
- Year 3: 1/(1.12)³ = 0.712
- Year 4: 1/(1.12)⁴ = 0.636
- Year 5: 1/(1.12)⁵ = 0.567

**PV of Benefits:**
| Year | Benefit | PV Factor | PV |
|------|---------|-----------|-----|
| 1 | $85,000 | 0.893 | $75,905 |
| 2 | $85,000 | 0.797 | $67,745 |
| 3 | $85,000 | 0.712 | $60,520 |
| 4 | $85,000 | 0.636 | $54,060 |
| 5 | $85,000 | 0.567 | $48,195 |
| **Total PV Benefits** | | | **$306,425** |

**PV of Costs:**
| Year | Cost | PV Factor | PV |
|------|------|-----------|-----|
| 0 | $75,000 | 1.000 | $75,000 |
| 1 | $35,000 | 0.893 | $31,255 |
| 2 | $35,000 | 0.797 | $27,895 |
| 3 | $35,000 | 0.712 | $24,920 |
| 4 | $35,000 | 0.636 | $22,260 |
| 5 | $35,000 | 0.567 | $19,845 |
| **Total PV Costs** | | | **$201,175** |

**NPV = PV Benefits - PV Costs = $306,425 - $201,175 = $105,250**

#### Return on Investment (ROI)

**Total Benefits (5 years)** = $85,000 × 5 = $425,000
**Total Costs** = $75,000 + ($35,000 × 5) = $250,000
**Net Benefit** = $425,000 - $250,000 = $175,000

**ROI = (Net Benefit / Total Costs) × 100**
**ROI = ($175,000 / $250,000) × 100 = 70%**

#### Break-Even Analysis

**Annual Net Benefit** = $85,000 - $35,000 = $50,000
**Initial Investment** = $75,000

**Break-Even Point = Initial Investment / Annual Net Benefit**
**Break-Even = $75,000 / $50,000 = 1.5 years**

**Conclusion**: Break-even occurs at **1.5 years (18 months)**

---

### Question 3: Process Modeling and DFD for Burger Restaurant (2+8)

#### Process Modeling (2 marks)
**Process modeling** is a technique used to represent how data flows through a system, depicting processes, data stores, data flows, and external entities. It uses Data Flow Diagrams (DFDs) for structured analysis.

#### Context Diagram (3 marks)

```
                        +------------------+
      Order Request     |                  |     Order Confirmation
Customer  ─────────────>|    Burger        |<─────────────────────
          <─────────────|   Restaurant     |      Menu Updates
            Receipt     |   Information    |─────────────────────>
                        |     System       |                    Management
      Inventory Request |                  |     Reports
Supplier  <─────────────|                  |<─────────────────────
          ─────────────>|                  |
         Delivery Status+------------------+
```

**External Entities:**
- Customer: Places orders, receives receipt
- Kitchen: Receives orders, updates status
- Management: Receives reports
- Supplier: Provides inventory

#### Level-0 DFD (5 marks)

```
+----------+                                    +----------+
| Customer |                                    | Kitchen  |
+----+-----+                                    +----+-----+
     |                                               ^
     | Order                                         | Order Details
     v                                               |
+----+------------+    Order Details    +------------+----+
|   1.0           |─────────────────────>   2.0          |
| Process Order   |                     | Prepare Order  |
+--------+--------+                     +--------+-------+
         |                                       |
         | Order Record                          | Update Status
         v                                       v
    +----+----+                             +----+----+
    | Orders  |                             | Orders  |
    |   D1    |                             |   D1    |
    +---------+                             +---------+

         +---------------+
         |    3.0        |    Inventory Data
         | Monitor       |<─────────────────────────┐
         | Inventory     |                          |
         +-------+-------+                     +----+----+
                 |                             |Inventory|
                 | Low Stock Alert             |   D2    |
                 v                             +---------+
         +-------+-------+
         |    4.0        |     Reports
         | Generate      |──────────────────>+----------+
         | Reports       |                   |Management|
         +---------------+                   +----------+
```

**Processes:**
1. Process Order: Take customer orders, create records
2. Prepare Order: Kitchen prepares food
3. Monitor Inventory: Track goods sold, check stock levels
4. Generate Reports: Management reports on sales, inventory

**Data Stores:**
- D1: Orders
- D2: Inventory
- D3: Menu Items

---

## Section B (8 × 5 = 40)

### Question 4: CASE Tool and Components (1+4)

**CASE (Computer-Aided Software Engineering)**: Software tools that provide automated support for software development activities throughout the SDLC.

**Components:**

1. **Central Repository**
   - Stores all project information
   - Data dictionary, diagrams, documentation
   - Version control

2. **Diagramming Tools**
   - Create DFDs, ERDs, UML diagrams
   - Automatic notation checking
   - Layout optimization

3. **Screen/Form Designers**
   - Design user interfaces
   - Prototyping capabilities
   - Preview functionality

4. **Code Generators**
   - Generate code from designs
   - Database schema creation
   - Application code templates

5. **Documentation Generators**
   - Auto-generate system documentation
   - Report generation
   - Cross-reference tools

---

### Question 5: Software Project Management Phases (1+4)

**Software Project Management**: The discipline of planning, organizing, and controlling resources to achieve specific software development goals within constraints.

**Phases:**

1. **Project Initiation**
   - Define project objectives
   - Identify stakeholders
   - Initial feasibility analysis
   - Create project charter

2. **Project Planning**
   - Define scope and deliverables
   - Create WBS (Work Breakdown Structure)
   - Estimate time and resources
   - Develop schedule (Gantt charts, PERT)

3. **Project Execution**
   - Coordinate team and resources
   - Implement project plan
   - Manage communication
   - Quality assurance activities

4. **Project Monitoring & Control**
   - Track progress against plan
   - Manage changes
   - Risk management
   - Performance reporting

5. **Project Closure**
   - Formal acceptance
   - Document lessons learned
   - Release resources
   - Archive project materials

---

### Question 6: Identifying and Selecting IS Development Projects (5 marks)

**Process:**

1. **Identification Sources:**
   - Top management requests
   - User department requests
   - Steering committee recommendations
   - System problems and complaints
   - External factors (regulations, competition)

2. **Classification:**
   - Mandatory projects (legal requirements)
   - Improvement projects
   - New capability projects

3. **Selection Criteria:**
   - Strategic alignment
   - Cost-benefit analysis
   - Technical feasibility
   - Resource availability
   - Risk assessment

4. **Prioritization Techniques:**
   - Weighted scoring models
   - Financial analysis (NPV, ROI, payback)
   - Portfolio management approach

5. **Approval Process:**
   - Present to steering committee
   - Management authorization
   - Resource allocation
   - Project initiation

---

### Question 7: JAD Method and Benefits (3+2)

**JAD (Joint Application Development):**
A facilitated workshop technique that brings together users, management, and IT professionals to define system requirements collaboratively.

**Process:**
1. **Preparation**: Define scope, select participants
2. **Sessions**: Structured meetings with facilitator
3. **Wrap-up**: Document decisions, resolve issues

**Key Roles:**
- Facilitator: Leads discussions
- Scribe: Documents proceedings
- Users: Provide requirements
- Analysts: Technical perspective

**Benefits:**
1. **Faster Development**: Reduces time by 20-50%
2. **Higher Quality**: Better requirement accuracy
3. **User Buy-in**: Increased ownership and acceptance
4. **Reduced Errors**: Issues resolved during sessions
5. **Improved Communication**: Direct interaction between stakeholders

---

### Question 8: Data Modeling vs Process Modeling (1+2+2)

**Data Modeling**: Technique to define and analyze data requirements to support business processes, represented through ERDs.

**Differences:**

| Data Modeling | Process Modeling |
|---------------|------------------|
| Focuses on data structures | Focuses on data transformations |
| Uses ERD | Uses DFD |
| Static view | Dynamic view |
| Shows entities and relationships | Shows processes and data flows |
| What data exists | How data flows |

**Using ER Model:**

1. **Identify Entities**: Nouns in requirements (Customer, Order)
2. **Define Attributes**: Properties of entities (Name, Date)
3. **Determine Keys**: Primary, foreign keys
4. **Establish Relationships**: 
   - Cardinality (1:1, 1:M, M:N)
   - Participation (mandatory/optional)
5. **Draw ERD**: Connect entities with relationship lines

---

### Question 9: Formatting Forms and Reports (2+3)

**Formatting Importance:**
- Improves readability and usability
- Reduces errors
- Enhances user satisfaction
- Ensures consistency

**General Guidelines:**

1. **Meaningful Titles**: Clear headers identifying purpose

2. **Logical Grouping**: Related items together, white space for separation

3. **Consistent Alignment**: 
   - Left-align text
   - Right-align numbers
   - Decimal alignment for currency

4. **Highlighting Techniques:**
   - Bold for emphasis
   - Color coding (sparingly)
   - Boxing important information
   - Size variation for hierarchy

5. **Data Entry Fields:**
   - Clear labels
   - Appropriate field sizes
   - Default values where applicable
   - Input masks for formatting

6. **Paper vs Electronic:**
   - Paper: Consider print area, page breaks
   - Electronic: Navigation, scrolling, interactivity

---

### Question 10: Installation and Approaches (1+4)

**Installation**: The process of deploying a new system and making it operational, replacing or supplementing an existing system.

**Installation Approaches:**

1. **Direct (Abrupt) Cutover**
   - Old system stopped, new system started immediately
   - Highest risk, lowest cost
   - Use when: Systems incompatible, urgency

2. **Parallel Operation**
   - Both systems run simultaneously
   - Lowest risk, highest cost
   - Results compared before old system retired
   - Use when: Critical systems, high reliability needed

3. **Phased Installation**
   - New system introduced in stages
   - Moderate risk
   - By function, location, or user group
   - Use when: Large systems, manageable segments

4. **Pilot Installation**
   - Full system tested at one location
   - Learn before full rollout
   - Moderate risk
   - Use when: Multiple sites, testing needed

---

### Question 11: Class Diagram with Example (2+3)

**Class Diagram**: UML structural diagram showing system's classes, their attributes, methods, and relationships between classes.

**Components:**
- Class name, attributes, methods
- Relationships: Association, aggregation, composition, inheritance

**Example: Library System**

```
+------------------+          +------------------+
|     Library      |          |      Book        |
+------------------+          +------------------+
| - name: String   |1      * | - ISBN: String   |
| - address: String|◇─────────| - title: String  |
+------------------+          | - author: String |
| + addBook()      |          | - available: bool|
| + removeBook()   |          +------------------+
+------------------+          | + checkOut()     |
                              | + return()       |
        △                     +------------------+
        |                              △
        |                              |
+-------+--------+            +--------+-------+
|    Member      |            |   Reference    |
+----------------+            +----------------+
| - memberId: int|            | - location:str |
| - name: String |            +----------------+
+----------------+            | + viewOnly()   |
| + borrow()     |            +----------------+
| + returnBook() |
+----------------+
```

**Relationships shown:**
- Aggregation: Library contains Books
- Inheritance: Reference extends Book

---

### Question 12: Short Notes (2 × 2.5 = 5)

**a) Agile Development**
- Iterative, incremental approach to software development
- Values: Individuals over processes, working software over documentation
- Characteristics:
  - Short iterations (sprints)
  - Customer collaboration
  - Responding to change
  - Continuous delivery
- Methods: Scrum, XP, Kanban
- Benefits: Flexibility, faster delivery, customer satisfaction

**b) Maintenance Cost**
- Largest portion of total software lifecycle cost (60-80%)
- Types of costs:
  - Corrective: Bug fixes
  - Adaptive: Environment changes
  - Perfective: Enhancements
  - Preventive: Future-proofing
- Factors affecting cost:
  - Code quality and documentation
  - System complexity
  - Developer expertise
  - Tool support
- Reducing costs: Good design, code reviews, documentation
