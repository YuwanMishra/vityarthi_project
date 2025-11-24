# Project Statement: Loan Eligibility Calculator

## Problem Statement

Financial institutions need an automated system to assess loan eligibility and provide preliminary loan estimates to potential borrowers. Manual assessment is time-consuming and inconsistent.

## Solution

A comprehensive loan eligibility calculator that evaluates multiple financial factors to determine:
- Maximum eligible loan amount
- Monthly EMI calculations
- Approval probability
- Risk assessment recommendations

## Key Algorithms

### Loan Amount Calculation
- Base multiplier: 6x annual income
- Credit score adjustments (4x to 10x multiplier)
- Employment stability bonus
- Asset backing consideration

### Risk Assessment
- Debt-to-Income (DTI) ratio analysis
- Credit score categorization (Poor/Fair/Good/Excellent)
- Employment history weighting
- Net income adequacy check

### Approval Probability Model
Factors considered:
- Credit score (±30 points)
- DTI ratio (±30 points)  
- Employment years (±15 points)
- Net income level (±25 points)

## Business Impact

- Streamlines loan pre-qualification process
- Provides transparent eligibility criteria
- Reduces manual assessment time
- Improves customer experience with instant feedback
- Enables data-driven lending decisions

## Technical Implementation

- Pure Python implementation
- Interactive command-line interface
- Modular function design
- Comprehensive input validation
- Clear output formatting with recommendations