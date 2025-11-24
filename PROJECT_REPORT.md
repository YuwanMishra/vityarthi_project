# LOAN ELIGIBILITY CALCULATOR - PROJECT REPORT

---

## 1. PROBLEM STATEMENT

Financial institutions and individuals face challenges in quickly assessing loan eligibility. Manual calculations are time-consuming, error-prone, and lack standardization. Borrowers often apply for loans without understanding their eligibility, leading to rejections and wasted time. There is a need for an automated system that can:

- Quickly evaluate loan eligibility based on multiple financial parameters
- Provide transparent calculations for maximum loan amounts
- Assess risk factors like debt-to-income ratio and credit scores
- Offer personalized recommendations for improving loan approval chances
- Estimate monthly EMI obligations before formal application

---

## 2. OBJECTIVES

### Primary Objectives:
1. **Automate Loan Assessment**: Calculate maximum eligible loan amount based on income, assets, and creditworthiness
2. **Risk Evaluation**: Analyze debt-to-income ratio and credit score impact on loan approval
3. **EMI Calculation**: Provide accurate monthly EMI estimates for financial planning
4. **Approval Prediction**: Calculate probability of loan approval based on multiple factors

### Secondary Objectives:
1. Provide actionable recommendations for improving loan eligibility
2. Ensure user-friendly interface for non-technical users
3. Maintain transparency in calculation methodology
4. Support decision-making for both lenders and borrowers

---

## 3. FUNCTIONAL REQUIREMENTS

### FR1: User Input Collection
- Accept monthly income and additional income sources
- Capture monthly expenses and existing loan EMIs
- Record asset values (property, savings, investments, vehicles)
- Input credit score (300-850 range)
- Record employment history in years

### FR2: Financial Calculations
- Calculate net monthly income after expenses
- Compute total asset value from multiple sources
- Determine debt-to-income (DTI) ratio
- Apply income multipliers based on credit score
- Calculate asset-backed loan capacity

### FR3: Loan Eligibility Assessment
- Determine maximum loan amount using income-based formula
- Apply credit score adjustments to loan limits
- Factor in employment stability
- Adjust loan amount based on DTI ratio thresholds

### FR4: EMI Calculation
- Calculate monthly EMI using standard loan formula
- Assume 7% annual interest rate
- Use 20-year (240 months) loan tenure
- Display estimated monthly payment obligation

### FR5: Approval Probability
- Calculate approval percentage (5-95% range)
- Weight factors: credit score, DTI ratio, employment, net income
- Provide realistic probability assessment

### FR6: Recommendations Engine
- Identify areas of improvement (DTI, credit score, income, assets)
- Provide specific, actionable suggestions
- Prioritize recommendations based on impact

---

## 4. NON-FUNCTIONAL REQUIREMENTS

### NFR1: Usability
- Simple command-line interface
- Clear input prompts with units
- Formatted output with proper currency symbols
- Easy-to-understand results presentation

### NFR2: Performance
- Instant calculation results (< 1 second)
- Minimal memory footprint
- No external dependencies required

### NFR3: Reliability
- Handle zero/negative inputs gracefully
- Prevent division by zero errors
- Validate credit score range (300-850)
- Consistent calculation results

### NFR4: Maintainability
- Modular function design
- Clear variable naming conventions
- Separated calculation logic
- Easy to update formulas and thresholds

### NFR5: Portability
- Cross-platform compatibility (Windows, Linux, macOS)
- Python 3.x standard library only
- No database dependencies
- Standalone executable capability

### NFR6: Accuracy
- Industry-standard EMI formula
- Realistic income multipliers
- Standard DTI ratio thresholds (30%, 40%)
- Credit score ranges aligned with FICO standards

---

## 5. SYSTEM ARCHITECTURE DIAGRAM

```
┌─────────────────────────────────────────────────────────────┐
│                    LOAN ELIGIBILITY SYSTEM                  │
└─────────────────────────────────────────────────────────────┘

┌─────────────────┐
│  USER INTERFACE │
│   (CLI Layer)   │
└────────┬────────┘
         │
         │ Input Data
         ▼
┌─────────────────────────────────────────────────────────────┐
│              APPLICATION LAYER                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  calculate_loan_eligibility() - Main Controller      │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
         │
         │ Process
         ▼
┌─────────────────────────────────────────────────────────────┐
│              BUSINESS LOGIC LAYER                           │
│  ┌────────────────────┐  ┌──────────────────────────────┐  │
│  │ Financial          │  │ Assessment Functions         │  │
│  │ Calculations       │  │                              │  │
│  │ - Net Income       │  │ - get_credit_rating()        │  │
│  │ - Total Assets     │  │ - calculate_approval_        │  │
│  │ - DTI Ratio        │  │   probability()              │  │
│  │ - Max Loan         │  │                              │  │
│  │ - EMI Calculation  │  │                              │  │
│  └────────────────────┘  └──────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
         │
         │ Results
         ▼
┌─────────────────┐
│  OUTPUT LAYER   │
│  - Assessment   │
│  - Recommendations │
└─────────────────┘
```

---

## 6. PROCESS FLOW / WORKFLOW DIAGRAM

```
START
  │
  ▼
┌─────────────────────┐
│ Display Welcome     │
│ Message             │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Collect User Inputs │
│ - Income Details    │
│ - Expenses          │
│ - Asset Values      │
│ - Credit Score      │
│ - Employment Years  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Calculate Financial │
│ Metrics             │
│ - Net Income        │
│ - Total Assets      │
│ - DTI Ratio         │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Determine Income    │
│ Multiplier          │
│ (Based on Credit    │
│ Score & Employment) │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Calculate Maximum   │
│ Loan Amount         │
│ - Income-based      │
│ - Asset-backed      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Apply DTI           │
│ Adjustments         │
│ (>30% or >40%)      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Calculate Monthly   │
│ EMI                 │
│ (7% rate, 20 years) │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Calculate Approval  │
│ Probability         │
│ (Weighted Factors)  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Display Results     │
│ - Loan Amount       │
│ - EMI               │
│ - Approval %        │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Generate            │
│ Recommendations     │
│ (Based on Weak      │
│ Areas)              │
└──────────┬──────────┘
           │
           ▼
          END
```

---

## 7. UML DIAGRAMS

### 7.1 USE CASE DIAGRAM

```
                    LOAN ELIGIBILITY CALCULATOR SYSTEM

    ┌──────────┐
    │          │
    │  Borrower│
    │  (User)  │
    │          │
    └─────┬────┘
          │
          │
    ┌─────┴────────────────────────────────────────────────┐
    │                                                       │
    │   ┌──────────────────────────────────────────┐      │
    │   │  Enter Financial Information             │      │
    │   └──────────────────────────────────────────┘      │
    │                    │                                 │
    │                    │ <<include>>                     │
    │                    ▼                                 │
    │   ┌──────────────────────────────────────────┐      │
    │   │  Calculate Loan Eligibility              │      │
    │   └──────────────────────────────────────────┘      │
    │                    │                                 │
    │         ┌──────────┼──────────┐                     │
    │         │          │          │                     │
    │         ▼          ▼          ▼                     │
    │   ┌─────────┐ ┌────────┐ ┌──────────┐              │
    │   │Calculate│ │Assess  │ │Calculate │              │
    │   │Max Loan │ │Credit  │ │Approval  │              │
    │   │Amount   │ │Risk    │ │Probability│             │
    │   └─────────┘ └────────┘ └──────────┘              │
    │                    │                                 │
    │                    │ <<include>>                     │
    │                    ▼                                 │
    │   ┌──────────────────────────────────────────┐      │
    │   │  Calculate Monthly EMI                   │      │
    │   └──────────────────────────────────────────┘      │
    │                    │                                 │
    │                    │ <<extend>>                      │
    │                    ▼                                 │
    │   ┌──────────────────────────────────────────┐      │
    │   │  View Recommendations                    │      │
    │   └──────────────────────────────────────────┘      │
    │                                                       │
    └───────────────────────────────────────────────────────┘
```

### 7.2 CLASS DIAGRAM

```
┌─────────────────────────────────────────────────────────┐
│              LoanEligibilityCalculator                  │
├─────────────────────────────────────────────────────────┤
│ - monthly_income: float                                 │
│ - other_income: float                                   │
│ - monthly_expenses: float                               │
│ - existing_loans: float                                 │
│ - property_value: float                                 │
│ - savings: float                                        │
│ - investments: float                                    │
│ - vehicle_value: float                                  │
│ - credit_score: int                                     │
│ - employment_years: float                               │
│ - net_income: float                                     │
│ - total_assets: float                                   │
│ - dti_ratio: float                                      │
│ - estimated_loan: float                                 │
│ - monthly_emi: float                                    │
│ - approval_chance: int                                  │
├─────────────────────────────────────────────────────────┤
│ + calculate_loan_eligibility(): void                    │
│ + get_credit_rating(score: int): string                 │
│ + calculate_approval_probability(                       │
│     credit_score: int,                                  │
│     dti_ratio: float,                                   │
│     employment_years: float,                            │
│     net_income: float): int                             │
│ - calculate_net_income(): float                         │
│ - calculate_total_assets(): float                       │
│ - calculate_dti_ratio(): float                          │
│ - determine_income_multiplier(): float                  │
│ - calculate_max_loan(): float                           │
│ - calculate_emi(loan_amount: float): float              │
│ - generate_recommendations(): list                      │
└─────────────────────────────────────────────────────────┘
```

### 7.3 SEQUENCE DIAGRAM

```
User          Main           Calculator        CreditRating    ApprovalCalc
 │              │                 │                  │              │
 │──Input Data──>│                │                  │              │
 │              │                 │                  │              │
 │              │──Calculate──────>│                 │              │
 │              │  Eligibility    │                  │              │
 │              │                 │                  │              │
 │              │                 │──Calculate Net───│              │
 │              │                 │  Income          │              │
 │              │                 │<─────────────────│              │
 │              │                 │                  │              │
 │              │                 │──Calculate Total─│              │
 │              │                 │  Assets          │              │
 │              │                 │<─────────────────│              │
 │              │                 │                  │              │
 │              │                 │──Calculate DTI───│              │
 │              │                 │  Ratio           │              │
 │              │                 │<─────────────────│              │
 │              │                 │                  │              │
 │              │                 │──Get Credit──────>│             │
 │              │                 │  Rating          │              │
 │              │                 │<─────────────────│              │
 │              │                 │                  │              │
 │              │                 │──Calculate Max───│              │
 │              │                 │  Loan Amount     │              │
 │              │                 │<─────────────────│              │
 │              │                 │                  │              │
 │              │                 │──Calculate EMI───│              │
 │              │                 │<─────────────────│              │
 │              │                 │                  │              │
 │              │                 │──Calculate───────────────────>  │
 │              │                 │  Approval        │              │
 │              │                 │  Probability     │              │
 │              │                 │<─────────────────────────────── │
 │              │                 │                  │              │
 │              │<────Results─────│                  │              │
 │              │                 │                  │              │
 │<──Display────│                 │                  │              │
 │  Results     │                 │                  │              │
 │              │                 │                  │              │
 │              │──Generate───────>│                 │              │
 │              │  Recommendations│                  │              │
 │              │<────────────────│                  │              │
 │              │                 │                  │              │
 │<──Display────│                 │                  │              │
 │  Recommendations                │                  │              │
```

---

## 8. DATABASE/STORAGE DESIGN

### 8.1 ER DIAGRAM

```
Note: Current implementation is stateless (no persistent storage).
Below is the conceptual ER diagram for future database integration.


┌─────────────────────────┐
│      BORROWER           │
├─────────────────────────┤
│ PK borrower_id          │
│    name                 │
│    email                │
│    phone                │
│    created_date         │
└───────────┬─────────────┘
            │
            │ 1
            │
            │ has
            │
            │ *
            ▼
┌─────────────────────────┐         ┌─────────────────────────┐
│   LOAN_APPLICATION      │         │    FINANCIAL_PROFILE    │
├─────────────────────────┤         ├─────────────────────────┤
│ PK application_id       │    1    │ PK profile_id           │
│ FK borrower_id          │◄────────┤ FK application_id       │
│    application_date     │   has   │    monthly_income       │
│    status               │         │    other_income         │
│    estimated_loan       │         │    monthly_expenses     │
│    monthly_emi          │         │    existing_loans       │
│    approval_probability │         │    property_value       │
└───────────┬─────────────┘         │    savings              │
            │                       │    investments          │
            │ 1                     │    vehicle_value        │
            │                       │    credit_score         │
            │ has                   │    employment_years     │
            │                       └─────────────────────────┘
            │ *
            ▼
┌─────────────────────────┐
│    RECOMMENDATION       │
├─────────────────────────┤
│ PK recommendation_id    │
│ FK application_id       │
│    recommendation_text  │
│    priority             │
│    category             │
└─────────────────────────┘


┌─────────────────────────┐
│   CALCULATION_PARAMS    │
├─────────────────────────┤
│ PK param_id             │
│    interest_rate        │
│    loan_tenure_months   │
│    dti_threshold_1      │
│    dti_threshold_2      │
│    min_credit_score     │
│    max_credit_score     │
│    last_updated         │
└─────────────────────────┘
```

### 8.2 SCHEMA DESIGN

```sql
-- BORROWER TABLE
CREATE TABLE borrower (
    borrower_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(15),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- LOAN APPLICATION TABLE
CREATE TABLE loan_application (
    application_id INT PRIMARY KEY AUTO_INCREMENT,
    borrower_id INT NOT NULL,
    application_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status ENUM('Pending', 'Approved', 'Rejected', 'Under Review') DEFAULT 'Pending',
    estimated_loan DECIMAL(12, 2),
    monthly_emi DECIMAL(10, 2),
    approval_probability INT,
    FOREIGN KEY (borrower_id) REFERENCES borrower(borrower_id)
);

-- FINANCIAL PROFILE TABLE
CREATE TABLE financial_profile (
    profile_id INT PRIMARY KEY AUTO_INCREMENT,
    application_id INT NOT NULL,
    monthly_income DECIMAL(10, 2) NOT NULL,
    other_income DECIMAL(10, 2) DEFAULT 0,
    monthly_expenses DECIMAL(10, 2) NOT NULL,
    existing_loans DECIMAL(10, 2) DEFAULT 0,
    property_value DECIMAL(12, 2) DEFAULT 0,
    savings DECIMAL(10, 2) DEFAULT 0,
    investments DECIMAL(10, 2) DEFAULT 0,
    vehicle_value DECIMAL(10, 2) DEFAULT 0,
    credit_score INT CHECK (credit_score BETWEEN 300 AND 850),
    employment_years DECIMAL(4, 1),
    net_income DECIMAL(10, 2),
    total_assets DECIMAL(12, 2),
    dti_ratio DECIMAL(5, 2),
    FOREIGN KEY (application_id) REFERENCES loan_application(application_id)
);

-- RECOMMENDATION TABLE
CREATE TABLE recommendation (
    recommendation_id INT PRIMARY KEY AUTO_INCREMENT,
    application_id INT NOT NULL,
    recommendation_text VARCHAR(255) NOT NULL,
    priority INT DEFAULT 1,
    category ENUM('DTI', 'Credit Score', 'Income', 'Assets') NOT NULL,
    FOREIGN KEY (application_id) REFERENCES loan_application(application_id)
);

-- CALCULATION PARAMETERS TABLE
CREATE TABLE calculation_params (
    param_id INT PRIMARY KEY AUTO_INCREMENT,
    interest_rate DECIMAL(5, 4) DEFAULT 0.0700,
    loan_tenure_months INT DEFAULT 240,
    dti_threshold_1 DECIMAL(5, 2) DEFAULT 30.00,
    dti_threshold_2 DECIMAL(5, 2) DEFAULT 40.00,
    min_credit_score INT DEFAULT 300,
    max_credit_score INT DEFAULT 850,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- INDEXES FOR PERFORMANCE
CREATE INDEX idx_borrower_email ON borrower(email);
CREATE INDEX idx_application_status ON loan_application(status);
CREATE INDEX idx_application_date ON loan_application(application_date);
CREATE INDEX idx_credit_score ON financial_profile(credit_score);
```

---

## 9. TECHNICAL SPECIFICATIONS

### 9.1 Technology Stack
- **Language**: Python 3.x
- **Interface**: Command Line Interface (CLI)
- **Dependencies**: None (Standard Library Only)

### 9.2 Key Algorithms

**EMI Calculation Formula:**
```
EMI = [P × r × (1 + r)^n] / [(1 + r)^n - 1]

Where:
P = Principal loan amount
r = Monthly interest rate (annual rate / 12)
n = Loan tenure in months
```

**Income Multiplier Logic:**
```
Base Multiplier = 6
+ Credit Score >= 750: +4 (total 10)
+ Credit Score >= 700: +2 (total 8)
+ Employment >= 3 years: +1
- Employment < 1 year: -1
```

**Approval Probability Weights:**
- Credit Score: 30% weight
- DTI Ratio: 20% weight
- Employment: 15% weight
- Net Income: 15% weight
- Base: 50%

---

## 10. FUTURE ENHANCEMENTS

1. **Database Integration**: Persistent storage for loan applications
2. **Web Interface**: GUI using Flask/Django
3. **Multiple Loan Types**: Home, Auto, Personal, Business loans
4. **Comparison Feature**: Compare multiple loan scenarios
5. **Document Upload**: Support for income/asset verification
6. **Credit Report Integration**: Real-time credit score fetching
7. **Loan Amortization Schedule**: Detailed payment breakdown
8. **Multi-user Support**: User authentication and history tracking
9. **Export Reports**: PDF/Excel report generation
10. **Email Notifications**: Application status updates

---

## 11. CONCLUSION

The Loan Eligibility Calculator successfully addresses the problem of quick and transparent loan assessment. It provides borrowers with instant feedback on their eligibility while offering actionable recommendations for improvement. The modular design ensures easy maintenance and future scalability.

**Key Achievements:**
- ✓ Automated loan eligibility calculation
- ✓ Multi-factor risk assessment
- ✓ Transparent calculation methodology
- ✓ User-friendly interface
- ✓ Actionable recommendations

**Project Status**: Completed and Functional

---

*Document Version: 1.0*  
*Last Updated: 2024*  
*Project Type: Financial Calculator Application*
