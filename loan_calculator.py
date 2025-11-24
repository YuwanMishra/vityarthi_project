def calculate_loan_eligibility():
    print("LOAN ELIGIBILITY CALCULATOR \n")
    
    monthly_income = float(input("Monthly Income ($): "))
    other_income = float(input("Other Monthly Income ($): ") or 0)
    total_income = monthly_income + other_income

    monthly_expenses = float(input("Monthly Expenses ($): "))
    existing_loans = float(input("Existing Loan EMIs ($): ") or 0)

    property_value = float(input("Property Value ($): ") or 0)
    savings = float(input("Savings/FD ($): ") or 0)
    investments = float(input("Investments/Stocks ($): ") or 0)
    vehicle_value = float(input("Vehicle Value ($): ") or 0)

    credit_score = int(input("Credit Score (300-850): ") or 650)
    employment_years = float(input("Years of Employment: ") or 1)

    net_income = total_income - monthly_expenses - existing_loans
    total_assets = property_value + savings + investments + vehicle_value

    dti_ratio = (existing_loans / total_income) * 100 if total_income > 0 else 100

    income_multiplier = 6
    if credit_score >= 750: income_multiplier = 10
    elif credit_score >= 700: income_multiplier = 8
    elif credit_score >= 650: income_multiplier = 6
    else: income_multiplier = 4

    if employment_years >= 3: income_multiplier += 1
    elif employment_years < 1: income_multiplier -= 1

    max_loan_income = (total_income * 12) * income_multiplier

    liquid_assets = savings + investments * 0.8
    asset_backing = liquid_assets * 0.7 + property_value * 0.5

    estimated_loan = min(max_loan_income, max_loan_income + asset_backing * 0.3)

    if dti_ratio > 30:
        estimated_loan *= 0.8
    elif dti_ratio > 40:
        estimated_loan *= 0.6

    print(f"\n=== LOAN ASSESSMENT RESULTS ===")
    print(f"Net Monthly Income: ${net_income:,.2f}")
    print(f"Total Assets: ${total_assets:,.2f}")
    print(f"Debt-to-Income Ratio: {dti_ratio:.1f}%")
    print(f"Credit Score Impact: {get_credit_rating(credit_score)}")
    
    print(f"\nESTIMATED LOAN APPROVAL")
    print(f"Maximum Loan Amount: ${estimated_loan:,.2f}")

    monthly_emi = (estimated_loan * 0.07 / 12 * (1 + 0.07/12)**240) / ((1 + 0.07/12)**240 - 1)
    print(f"Estimated Monthly EMI: ${monthly_emi:,.2f}")

    approval_chance = calculate_approval_probability(credit_score, dti_ratio, employment_years, net_income)
    print(f"Approval Probability: {approval_chance}%")
    
    print(f"\nRECOMMENDATIONS")
    if dti_ratio > 40:
        print("Reduce existing debts to improve DTI ratio")
    if credit_score < 700:
        print("Improve credit score for better terms")
    if net_income < 1000:
        print("Increase income or reduce expenses")
    if total_assets < estimated_loan * 0.2:
        print("• Build more assets for better loan security")

def get_credit_rating(score):
    if score >= 750: return "Excellent"
    elif score >= 700: return "Good"
    elif score >= 650: return "Fair"
    else: return "Poor"

def calculate_approval_probability(credit_score, dti_ratio, employment_years, net_income):
    probability = 50

    if credit_score >= 750: probability += 30
    elif credit_score >= 700: probability += 20
    elif credit_score >= 650: probability += 10
    else: probability -= 20

    if dti_ratio <= 30: probability += 20
    elif dti_ratio <= 40: probability += 10
    else: probability -= 30

    if employment_years >= 3: probability += 15
    elif employment_years >= 1: probability += 5
    else: probability -= 15

    if net_income >= 3000: probability += 15
    elif net_income >= 1500: probability += 10
    elif net_income < 500: probability -= 25
    
    return max(5, min(95, probability))

if __name__ == "__main__":
    calculate_loan_eligibility()