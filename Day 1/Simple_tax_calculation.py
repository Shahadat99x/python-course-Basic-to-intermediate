##sallary after tax

gross=float(input ("Enter your gross monthly salary: "))
tax_rate = float(input ("enter your tax rate (in percentage):"))
tax_decimal = tax_rate / 100
tax_amount = gross * tax_decimal
net= gross - tax_amount

print(f"Gross : {gross} | Tax : {tax_amount} | Net: {net}")