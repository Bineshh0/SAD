# SAD Solved Mid-Term Questions (2020 & 2021)
>
> **Note:** These solutions cover the "Long Questions" (DFD Case Studies) and the complex "Financial Analysis" question found in the mid-term papers.

---

## 2020 Mid-Term (MyRental Ltd.)

### Question 1: DFD for Book Rental System

**Case Study:** "MyRental Ltd." - A book rental store.

* **External Entities:** Customer, Book Supplier, Counter Staff (or Management).
* **Data Stores:** D1 Members, D2 Books, D3 Loans (Transaction details).

#### (a) Context Diagram (Level 0)

* **Process 0:** MyRental System.
* **Flows:**
  * *Customer:* Request Membership, Request Book, Return Book -> **System** -> Membership Card, Book Issue, Receipt.
  * *Book Supplier:* Invoice, New Books -> **System** -> Payment.
  * *Management:* -> **System** -> Reports.

#### (b) Level 1 DFD

1. **Process 1.0 Register Member:**
    * *Input:* Customer Details.
    * *Output:* Membership Card.
    * *Store:* Writes to **D1 Members**.
2. **Process 2.0 Borrow Book:**
    * *Input:* Member ID, Book ID.
    * *Logic:* Check **D1 Members** (valid?), Check **D2 Books** (available?).
    * *Output:* Book Issue.
    * *Store:* Updates **D2 Books** (status=rented), Writes to **D3 Loans**.
3. **Process 3.0 Process Return/Overdue:**
    * *Input:* Returned Book.
    * *Logic:* Check **D3 Loans** for due date. If late -> Calculate Fine.
    * *Output:* Receipt (with fine if any).
    * *Store:* Updates **D2 Books** (status=available), Updates **D3 Loans** (returned date).
4. **Process 4.0 Procure Books:**
    * *Input:* New Books form Supplier.
    * *Store:* Adds to **D2 Books**.

#### (c) Level 2 DFD (Expanding Process 2.0: Borrow Book)

1. **2.1 Check Availability:**
    * *Input:* Book Request.
    * *Read:* **D2 Books**.
    * *Output:* Available/Not Available.
2. **2.2 Validate Member:**
    * *Input:* Member ID.
    * *Read:* **D1 Members**.
    * *Output:* Valid/Invalid.
3. **2.3 Create Loan Record:**
    * *Input:* Validated Request.
    * *Write:* **D3 Loans**.
    * *Update:* **D2 Books**.

---

### Question 2: Financial Analysis (Q5 in Paper)

**Scenario:**

* **Monetary Benefits:** $85,000 / year
* **One-Time Costs:** $75,000 (Year 0 only)
* **Recurring Costs:** $35,000 / year
* **Discount Rate (i):** 12% ($0.12$)
* **Time Horizon:** 5 Years

#### Step 1: Net Economic Benefit (Cash Flow) per Year

* $Benefit - Recurring Cost = \$85,000 - \$35,000 = \$50,000$ (Net Calculation per year)

#### Step 2: Net Present Value (NPV)

Formula: $PV = \frac{\text{Cash Flow}}{(1 + i)^n}$

| Year | Net Cash Flow | PV Factor $(1/(1.12)^n)$ | Present Value (PV) |
| :--- | :--- | :--- | :--- |
| **0** | **($75,000)** *(Initial)* | 1.0000 | **($75,000.00)** |
| **1** | $50,000 | 0.8929 | $44,642.86 |
| **2** | $50,000 | 0.7972 | $39,859.69 |
| **3** | $50,000 | 0.7118 | $35,589.01 |
| **4** | $50,000 | 0.6355 | $31,775.90 |
| **5** | $50,000 | 0.5674 | $28,371.34 |
| **Total** | | | **$105,238.80** |

**Answer:** The **NPV is $105,238.80**. Since it is positive, the project is financially feasible.

#### Step 3: Overall Return on Investment (ROI)

* **Total Benefits (PV 1-5):** $44,643 + 39,860 + 35,589 + 31,776 + 28,371 = \$180,239$
* **Total Costs (PV 0):** $75,000$
* **ROI Formula:** $\frac{\text{Total Benefits} - \text{Total Costs}}{\text{Total Costs}}$
* **Calc:** $(180,239 - 75,000) / 75,000 = 105,239 / 75,000 = 1.403$

**Answer:** The **ROI is 140.3%**.

#### Step 4: Break-Even Analysis

* **Year 0:** Balance = ($75,000)
* **Year 1:** Balance = -75,000 + 44,643 = ($30,357)
* **Year 2:** Balance = -30,357 + 39,860 = **$9,503** (Positive!)

**Answer:** Break-even occurs **during Year 2** (specifically between Year 1 and Year 2).

---

## 2021 Mid-Term (QuickRentals Inc.)

### Question 1: DFD for Car Rental System

**Case Study:** "QuickRentals Inc."

* **Entities:** Customer, Car Dealer.
* **Stores:** D1 Cars (Inventory), D2 Rentals (Agreements).

#### (a) Context Diagram

* **Process 0:** QuickRentals System.
* **Flows:**
  * *Customer:* Search Criteria -> **System** -> Car Results.
  * *Customer:* Booking Request -> **System** -> Confirmation.
  * *Car Dealer:* Car Details -> **System** -> Inventory Update.

#### (b) Level 1 DFD

1. **Process 1.0 Search Car:** (Customer -> Criteria -> Read **D1 Cars** -> Output Results).
2. **Process 2.0 Rent Car:** (Customer -> Booking -> Write **D2 Rentals** -> Update **D1 Cars** status).
3. **Process 3.0 Manage Return:** (Customer -> Return Car -> Read **D2 Rentals** -> Calc Fee -> Update **D1 Cars**).
4. **Process 4.0 Manage Inventory:** (Dealer -> New Car -> Write **D1 Cars**).
