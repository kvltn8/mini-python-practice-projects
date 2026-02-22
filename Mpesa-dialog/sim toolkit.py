

print("----------------Welcome to sim toolkit---------------")
print("""
      1. Safaricom +
      2. Mpesa
""")
choice = int(input("Please select an option to proceed(1 or 2): "))
if choice == 1:
  print("""
       1. My Account
       2. M-Banking services
  """)
elif choice == 2:
  print("""
      1. Send Money
      2. Withdraw Cash
      3. Loans and Savings
      4. Lipa na M-PESA
      5. My Account
  """)
else:
  print("Invalid choice")
