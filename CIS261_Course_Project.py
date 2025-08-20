# Kenmeisha Mason
# CIS261
# Course Project Phase 1

total_employees = 0
total_hours = 0
total_gross_pay = 0
total_income_taxes = 0
total_net_pay = 0

while True:

    employee_name = input("Enter employee name(or 'End' to finish): ")

    if employee_name.lower() == "end":
        break

    hours_worked = float(input("Enter hours worked: "))
    hourly_rate = float(input("Enter hourly rate: "))
    income_tax_rate = float(input("Enter income tax rate (as a decimal, e.g, 0.10 for 10%): "))

    gross_pay = hours_worked * hourly_rate
    income_taxes = gross_pay * income_tax_rate
    net_pay = gross_pay - income_taxes

    total_employees += 1
    total_hours += hours_worked
    total_gross_pay += gross_pay
    total_income_taxes += income_taxes
    total_net_pay += net_pay

    print("\nEmployee:", employee_name)
    print("Hours Worked:", hours_worked)
    print("Hourly Rate:", hourly_rate)
    print("Gross Pay:", gross_pay)
    print("Income Taxes:", income_taxes)
    print("Net Pay:", net_pay, "\n")


    print("\n--- Summary ---")
    print("Total Employees:", total_employees)
    print("Total Hours Worked:", total_hours)
    print("Total Gross Pay:", total_gross_pay)
    print("Total Income Taxes:", total_income_taxes)
    print("Total Net Pay:", total_net_pay)
