user_name=str(input("what is your name:"))
pin=1345
balance=5000
enter_pin=int(input("enter pin:"))
if enter_pin==pin:
	print("Hello",user_name,"welcome to atm_sim_lol")
	print("""1.withdraw money
2.balance
*type 1 to withdraw money or 2 to check your balance*""")
	option=int(input("enter:"))
	if option==2:
		print("your account balance is",5000,"(₹)")
	elif option==1:
		withdrawal=int(input("withdrawal amount:"))
		if withdrawal<=0:print("Invalid amount")
		elif withdrawal<=balance:
			remaining_balance=balance-withdrawal
			print("remaining balance:",remaining_balance)
		else:print("Insufficient balance")			
	else:print("invalid choice")
else:print("inccorect pin")