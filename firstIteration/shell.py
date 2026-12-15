def shell_input():
	data:str
	data = input("bayu@forge.sh> ")
	shell_output(data)


def preprocessing(ins:str):
	cleanString:list = []
	counter:int = 0
	counterHistory = counter
	for c in ins:
		if c == " ":
			cleanString.append(ins[counterHistory:counter]) # header
			counter = counter + 1
		else:
			counter = counter + 1 
			continue
		
	shell_output(cleanString)


def shell_output(ins:list):
	if ins[0] == "print":
		print(ins[1:])
	else:
		print(f"ins: {ins}")
		print("garbage!")


shell_input()
