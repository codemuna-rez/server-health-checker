while True: 
	cpu=int(input("Enter CPU usage: "))
	memory=int(input("Enter memory usage: "))

	if cpu > 80 and memory > 80:
		print("CRITICAL - both CPU and memory high!") 
	elif cpu > 80 and memory > 80: 
		print("WARNING - one resource is high!")
	else:
		print("ALL system normal") 
