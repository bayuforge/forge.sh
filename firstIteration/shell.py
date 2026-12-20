def shell_input():
	data:str
	data = input("bayu@new_shell> ")
	preprocessing(data)


def preprocessing(ins:str):
	cleanString:list = []
	counter:int = 0
	counterHistory = 0
	for c in ins:
		if c == " ":
			cleanString.append(ins[counterHistory:counter]) # header
			counterHistory = counter + 1
			counter = counter + 1
		else:
			counter = counter + 1 
			continue
	cleanString.append(ins[counterHistory:counter])
	shell_output(cleanString)


def shell_output(ins:list):
	if ins[0] == "print":
		#print(ins) (only for debugging)
		print(" ".join(ins[1:]))
	else:
		#print(f"ins: {ins}") (only for debugging)
		print("garbage!")


shell_input()
