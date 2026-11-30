user_name=str(input("enter your name:"))
balance=5000
pin=1234
enter_pin=int(input("enter pin:"))
if enter_pin==pin:print("Hello",user_name,"your starting balance is",balance,"(₹)")
else:print("incorrect pin")
if enter_pin==pin:withdrawal=int(input("withdrawal amount:"))
if enter_pin==pin:remaining_balance=balance-withdrawal
if enter_pin==pin:
	if withdrawal <= 0:print("sale ja kam kar apna >:(")
	elif withdrawal <= balance:print("remaining balance:",remaining_balance)
	else:print("tere papa mukesh ambani hai? ;)")