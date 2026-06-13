import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import random

# ======================
# 1. Financial Statements
# ======================
class FinancialStatement:
    def __init__(self, statement_type: str, period: str, period_end_date: str):
        self.statement_type = statement_type  # Balance Sheet, Income Statement, Cash Flow
        self.period = period  # Monthly, Quarterly, Annual
        self.period_end_date = period_end_date
        self.insights: List[str] = []
        self.data: Dict = {}

    def add_insight(self, insight: str):
        self.insights.append(insight)

    def generate_statement(self) -> Dict:
        if self.statement_type == "Balance Sheet":
            self.data = {
                "assets": random.uniform(100000, 500000),
                "liabilities": random.uniform(50000, 200000),
                "equity": self.data.get("assets", 0) - self.data.get("liabilities", 0)
            }
        elif self.statement_type == "Income Statement":
            self.data = {
                "revenue": random.uniform(50000, 200000),
                "expenses": random.uniform(30000, 150000),
                "net_income": self.data.get("revenue", 0) - self.data.get("expenses", 0)
            }
        elif self.statement_type == "Cash Flow":
            self.data = {
                "operating_cash_flow": random.uniform(20000, 100000),
                "investing_cash_flow": random.uniform(-50000, 50000),
                "financing_cash_flow": random.uniform(-30000, 30000),
                "net_cash_flow": sum(self.data.values())
            }
        return {
            "statement_type": self.statement_type,
            "period": self.period,
            "period_end_date": self.period_end_date,
            "data": self.data,
            "insights": self.insights
        }

# ======================
# 2. Accounts Payable and Receivable
# ======================
class AccountsPayableReceivable:
    def __init__(self):
        self.payables: List[Dict] = []
        self.receivables: List[Dict] = []
        self.cash_flow_improvement: float = 0.0

    def add_payable(self, vendor: str, amount: float, due_date: str, status: str = "Pending"):
        self.payables.append({
            "vendor": vendor,
            "amount": amount,
            "due_date": due_date,
            "status": status
        })

    def add_receivable(self, customer: str, amount: float, due_date: str, status: str = "Pending"):
        self.receivables.append({
            "customer": customer,
            "amount": amount,
            "due_date": due_date,
            "status": status
        })

    def optimize_cash_flow(self):
        # Simulate optimization by reducing overdue payables and receivables
        overdue_payables = [p for p in self.payables if p["due_date"] < datetime.now().strftime("%Y-%m-%d") and p["status"] == "Pending"]
        overdue_receivables = [r for r in self.receivables if r["due_date"] < datetime.now().strftime("%Y-%m-%d") and r["status"] == "Pending"]

        for payable in overdue_payables:
            payable["status"] = "Paid"
            self.cash_flow_improvement += payable["amount"] * 0.1  # 10% improvement

        for receivable in overdue_receivables:
            receivable["status"] = "Collected"
            self.cash_flow_improvement += receivable["amount"] * 0.1  # 10% improvement

        return {
            "overdue_payables_cleared": len(overdue_payables),
            "overdue_receivables_collected": len(overdue_receivables),
            "cash_flow_improvement": self.cash_flow_improvement
        }

# ======================
# 3. Month-End Closing
# ======================
class MonthEndClosing:
    def __init__(self, month: str, year: int):
        self.month = month
        self.year = year
        self.journal_entries: List[Dict] = []
        self.reconciliations: List[Dict] = []
        self.accruals: List[Dict] = []
        self.status = "In Progress"  # In Progress, Completed

    def add_journal_entry(self, entry: Dict):
        self.journal_entries.append(entry)

    def add_reconciliation(self, account: str, balance: float):
        self.reconciliations.append({
            "account": account,
            "balance": balance,
            "date": datetime.now().strftime("%Y-%m-%d")
        })

    def add_accrual(self, description: str, amount: float):
        self.accruals.append({
            "description": description,
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d")
        })

    def complete_closing(self):
        self.status = "Completed"
        return {
            "month": self.month,
            "year": self.year,
            "journal_entries": self.journal_entries,
            "reconciliations": self.reconciliations,
            "accruals": self.accruals,
            "status": self.status
        }

# ======================
# 4. General Ledger Reconciliations
# ======================
class GeneralLedgerReconciliation:
    def __init__(self, account: str):
        self.account = account
        self.transactions: List[Dict] = []
        self.discrepancies: List[Dict] = []
        self.corrections: List[Dict] = []

    def add_transaction(self, transaction: Dict):
        self.transactions.append(transaction)

    def identify_discrepancies(self, expected_balance: float):
        actual_balance = sum(t["amount"] for t in self.transactions)
        if abs(actual_balance - expected_balance) > 0.01:
            self.discrepancies.append({
                "account": self.account,
                "expected_balance": expected_balance,
                "actual_balance": actual_balance,
                "discrepancy_amount": actual_balance - expected_balance
            })
        return self.discrepancies

    def correct_discrepancy(self, discrepancy: Dict, correction: Dict):
        self.corrections.append({
            "discrepancy": discrepancy,
            "correction": correction,
            "date": datetime.now().strftime("%Y-%m-%d")
        })
        return self.corrections

# ======================
# 5. Tax Returns
# ======================
class TaxReturn:
    def __init__(self, tax_type: str, period: str, period_end_date: str):
        self.tax_type = tax_type  # e.g., Income Tax, VAT, Payroll Tax
        self.period = period
        self.period_end_date = period_end_date
        self.transactions: List[Dict] = []
        self.taxable_amount: float = 0.0
        self.tax_rate: float = 0.0
        self.tax_due: float = 0.0
        self.compliance_status = "Pending"  # Pending, Compliant, Non-Compliant

    def add_transaction(self, transaction: Dict):
        self.transactions.append(transaction)
        self.taxable_amount += transaction["amount"]

    def calculate_tax(self, tax_rate: float):
        self.tax_rate = tax_rate
        self.tax_due = self.taxable_amount * tax_rate
        self.compliance_status = "Compliant" if self.tax_due > 0 else "Non-Compliant"
        return {
            "tax_type": self.tax_type,
            "period": self.period,
            "taxable_amount": self.taxable_amount,
            "tax_rate": self.tax_rate,
            "tax_due": self.tax_due,
            "compliance_status": self.compliance_status
        }

    def file_return(self):
        self.compliance_status = "Filed"
        return {
            "status": "Filed",
            "tax_type": self.tax_type,
            "period": self.period,
            "tax_due": self.tax_due
        }

# ======================
# 6. Audit Coordination
# ======================
class AuditCoordination:
    def __init__(self, audit_type: str, start_date: str, end_date: str):
        self.audit_type = audit_type  # e.g., Financial Audit, Internal Audit
        self.start_date = start_date
        self.end_date = end_date
        self.inquiries: List[Dict] = []
        self.responses: List[Dict] = []
        self.timeline_improvement: float = 0.0  # Days saved

    def add_inquiry(self, inquiry: Dict):
        self.inquiries.append(inquiry)

    def add_response(self, inquiry_id: str, response: str):
        self.responses.append({
            "inquiry_id": inquiry_id,
            "response": response,
            "date": datetime.now().strftime("%Y-%m-%d")
        })
        # Simulate timeline improvement
        self.timeline_improvement += 1.0  # 1 day saved per response

    def generate_audit_report(self) -> Dict:
        return {
            "audit_type": self.audit_type,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "inquiries": self.inquiries,
            "responses": self.responses,
            "timeline_improvement": self.timeline_improvement,
            "efficiency": "Improved" if self.timeline_improvement > 0 else "No Improvement"
        }

# ======================
# Example Usage
# ======================
if __name__ == "__main__":
    # --- Financial Statements ---
    balance_sheet = FinancialStatement("Balance Sheet", "Monthly", "2024-06-30")
    balance_sheet.add_insight("High liquidity ratio indicates strong cash position.")
    balance_sheet.add_insight("Low debt-to-equity ratio suggests conservative leverage.")

    income_statement = FinancialStatement("Income Statement", "Monthly", "2024-06-30")
    income_statement.add_insight("Revenue grew by 15% compared to last month.")
    income_statement.add_insight("Expenses reduced by 10% due to cost-cutting measures.")

    print("\n--- Financial Statements ---")
    print(balance_sheet.generate_statement())
    print(income_statement.generate_statement())

    # --- Accounts Payable and Receivable ---
    ap_ar = AccountsPayableReceivable()
    ap_ar.add_payable("Vendor A", 5000.0, "2024-06-15", "Pending")
    ap_ar.add_payable("Vendor B", 3000.0, "2024-06-20", "Paid")
    ap_ar.add_receivable("Customer X", 7000.0, "2024-06-10", "Pending")
    ap_ar.add_receivable("Customer Y", 4000.0, "2024-06-25", "Collected")

    optimization_result = ap_ar.optimize_cash_flow()
    print("\n--- Accounts Payable/Receivable Optimization ---")
    print(optimization_result)

    # --- Month-End Closing ---
    month_end = MonthEndClosing("June", 2024)
    month_end.add_journal_entry({"entry_id": "JE001", "description": "Record Revenue", "amount": 10000.0})
    month_end.add_reconciliation("Cash", 50000.0)
    month_end.add_accrual("Salaries Accrual", 15000.0)
    month_end_result = month_end.complete_closing()
    print("\n--- Month-End Closing Result ---")
    print(month_end_result)

    # --- General Ledger Reconciliations ---
    gl_reconciliation = GeneralLedgerReconciliation("Cash")
    gl_reconciliation.add_transaction({"transaction_id": "T001", "amount": 5000.0, "description": "Client Payment"})
    gl_reconciliation.add_transaction({"transaction_id": "T002", "amount": -2000.0, "description": "Vendor Payment"})
    discrepancies = gl_reconciliation.identify_discrepancies(expected_balance=3500.0)
    print("\n--- General Ledger Reconciliation Discrepancies ---")
    print(discrepancies)

    if discrepancies:
        correction = {"type": "Adjustment", "amount": -500.0, "description": "Corrected misclassified transaction"}
        corrections = gl_reconciliation.correct_discrepancy(discrepancies[0], correction)
        print("\n--- Corrections Applied ---")
        print(corrections)

    # --- Tax Returns ---
    income_tax_return = TaxReturn("Income Tax", "Monthly", "2024-06-30")
    income_tax_return.add_transaction({"transaction_id": "T003", "amount": 50000.0, "description": "Revenue"})
    income_tax_return.add_transaction({"transaction_id": "T004", "amount": -20000.0, "description": "Expenses"})
    tax_result = income_tax_return.calculate_tax(tax_rate=0.25)
    print("\n--- Income Tax Return ---")
    print(tax_result)

    filing_result = income_tax_return.file_return()
    print("\n--- Tax Filing Result ---")
    print(filing_result)

    # --- Audit Coordination ---
    audit = AuditCoordination("Financial Audit", "2024-06-01", "2024-06-30")
    audit.add_inquiry({"inquiry_id": "I001", "question": "Explain the discrepancy in Cash account."})
    audit.add_inquiry({"inquiry_id": "I002", "question": "Provide supporting documents for Revenue."})
    audit.add_response("I001", "Discrepancy corrected via journal entry adjustment.")
    audit.add_response("I002", "Supporting documents attached.")
    audit_report = audit.generate_audit_report()
    print("\n--- Audit Coordination Report ---")
    print(audit_report)
