from pathlib import Path

handbook_path = Path("workspace/rules/hr/employee_handbook.md")
handbook_path.parent.mkdir(parents=True, exist_ok=True)

content = """# Comprehensive Employee Handbook
Summary: Detailed company-wide policies covering benefits, parental leave, equity, performance reviews, learning budgets, and workplace conduct.

## Health Insurance & Wellness
1. All full-time employees and their immediate dependents (spouse, up to 2 children, and parents) are covered under our ₹10,00,000 Group Medical Cover from Day 1.
2. Employees receive a ₹3,000/month wellness allowance for gym memberships, yoga, therapy, or fitness apps.
3. Annual preventive health checkups are 100% reimbursed up to ₹8,000 per employee.
4. Mental health counseling sessions (up to 12 per year) are provided free and confidentially via our EAP partner.

## Parental Leave
1. Primary caregivers receive 26 weeks of fully paid parental leave, which can begin up to 4 weeks before the expected due date.
2. Secondary caregivers receive 6 weeks of fully paid parental leave, usable within 12 months of the child's birth or adoption.
3. Returning parents may opt for a 4-week gradual ramp-back schedule (4 days/week at 100% pay).
4. Submit parental leave requests to HR at least 60 days in advance so team coverage can be planned.

## Learning & Development Budget
1. Every full-time employee receives an annual ₹75,000 Learning & Development (L&D) budget for books, courses, certifications, and conferences.
2. Expenses under ₹15,000 are auto-approved; anything above ₹15,000 requires manager sign-off in Workday.
3. Employees may take up to 3 paid "Learning Days" per year to attend workshops or study for exams.
4. Unused L&D budgets do not carry over to the next calendar year.

## Performance Reviews & Promotions
1. Formal performance reviews occur twice a year: Mid-Year (July) and Annual (January).
2. Reviews include a self-assessment, 3 peer reviews, and a manager calibration rating (1 to 5 scale).
3. Compensation adjustments and promotion cycles take effect on February 1 and August 1.
4. Employees rated "Exceeds Expectations" (4+) for two consecutive cycles are automatically nominated for the next level promotion panel.

## Equity & ESOP Vesting
1. All full-time employees receive Employee Stock Options (ESOPs) with a standard 4-year vesting schedule and a 1-year cliff.
2. After the 1-year cliff (25% vested), remaining options vest monthly (1/48th per month) over the next 36 months.
3. Departing employees have a 90-day post-termination exercise window to purchase vested options.
4. Equity refreshers are granted annually based on performance and tenure starting in Year 2.

## Equipment & IT Security
1. Engineers receive a MacBook Pro (M3 Pro, 32GB RAM) or equivalent Linux workstation; non-engineering staff receive a MacBook Air (16GB RAM).
2. Company laptops are refreshed every 3 years; employees may buy out their old device at depreciated book value.
3. Full-disk encryption (FileVault/BitLocker) and MDM software must remain enabled at all times.
4. Report lost or stolen devices to IT within 2 hours so remote wipe can be triggered immediately.

## Code of Conduct & Anti-Harassment
1. We maintain a strict zero-tolerance policy toward harassment, discrimination, or bullying of any kind.
2. Concerns can be reported confidentially to HR, your skip-level manager, or via the anonymous ethics hotline.
3. All reports are investigated within 5 business days with strict anti-retaliation protections.
4. Conflicts of interest (such as outside consulting for competitors) must be disclosed to Legal in writing.

## Sabbatical & Tenure Rewards
1. Employees who complete 4 years of continuous full-time service are eligible for a 4-week fully paid sabbatical.
2. Sabbaticals must be scheduled at least 3 months in advance with manager approval and cannot be split into smaller blocks.
3. Tenure milestones are celebrated with cash bonuses: ₹25,000 at 2 years, ₹50,000 at 3 years, and ₹1,00,000 at 5 years.
"""

handbook_path.write_text(content.strip() + "\n", encoding="utf-8")
print(f"Created {handbook_path} ({len(content.split())} words)!")