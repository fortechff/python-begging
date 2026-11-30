user=(input("user's name:"))
balance=5000
print("Hello",user,"your starting balance is",balance,"(₹)")
withdrawal=int(input("withdrawal amount:"))
remaining_balance=balance-withdrawal
if withdrawal <= 0:print("sale ja kam kar apna >:(")
elif withdrawal <= balance:print("remaining balance:",remaining_balance)
else:print("tere papa mukesh ambani hai? ;)")