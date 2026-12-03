balance=5000
print("""Welcome to ATM 2.0

1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit
""")
while True:
	choose=int(input("choose:"))
	if choose==1:
		print("your balance is",balance,"(₹)")
	elif choose==2:
		deposit_amount=int(input("deposit amount:"))
		if deposit_amount<=0:
			print("invalid amount")
		else:
			balance=balance+deposit_amount
			print("your new balance is",balance,"(₹)")
	elif choose==3:
		withdrawal=int(input("withdrawal amount:"))
		if withdrawal>balance:
			print("insuficient balance")
		elif withdrawal<=0:
				print("invalid amount")
		else:
			balance=balance-withdrawal
			print("your new balance is",balance,"(₹)")
	elif choose==4:
		break
	else:
		print("invalid choice")