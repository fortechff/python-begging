attempts=0
number=777
won=False
while attempts<5:
	gtn=int(input("Guess the number:"))
	if gtn>number:
		print("Too high!")
		attempts=attempts+1
	elif gtn<number:
		print("Too low!")
		attempts=attempts+1
	else:
		won=True
		attempts=attempts+1
		print("""You win!
attempts:""",attempts)
		break
if not won:
	print("Game Over!")