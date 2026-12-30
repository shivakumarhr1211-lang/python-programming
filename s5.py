
names = []
balances = []

# Enter customer details
for i in range(5):
    name = input("Enter customer name: ")
    balance = float(input("Enter initial balance: "))

    if balance < 0:
        print("Invalid balance! Program stopped.")
        exit()

    names.append(name)
    balances.append(balance)


# Display customer details
print("\n----- BANK ACCOUNT DETAILS -----")

for i in range(5):
    print(names[i], ":", balances[i])


# Deposit money
customer = input("\nEnter customer name to deposit: ")

if customer in names:
    index = names.index(customer)

    amount = float(input("Enter deposit amount: "))

    if amount <= 0:
        print("Invalid Amount!")
    else:
        balances[index] += amount
        print("Deposit Successful!")
        print("Updated Balance:", balances[index])
else:
    print("Customer not found!")


# Withdraw money
customer = input("\nEnter customer name to withdraw: ")

if customer in names:
    index = names.index(customer)

    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid Amount!")
    elif amount > balances[index]:
        print("Insufficient Balance!")
    else:
        balances[index] -= amount
        print("Withdrawal Successful!")
        print("Updated Balance:", balances[index])
else:
    print("Customer not found!")


# Final bank report
print("\n----- FINAL BANK REPORT -----")

for i in range(5):
    print(names[i], ":", balances[i])


# Highest balance
print("\nHighest Balance:", max(balances))

# Total bank balance
print("Total Bank Balance:", sum(balances))

# Ascending order
ascending = sorted(balances)
print("\nAscending Order:", ascending)

# Descending order
descending = sorted(balances, reverse=True)
print("Descending Order:", descending)
