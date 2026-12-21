class HeaderOperator:
	def math(numbers:list, operations:list):
		temp:float = 0
		
		match operations[0]:
			case "+":
				temp = numbers[0] + numbers[1]
			case "-":
				temp = numbers[0] - numbers[1]
			case ":":
				try:
					temp = numbers[0] - numbers[1]
					isDefinedOperations = True
				except:
					isDefinedOperations = False
					return isDefinedOperations
			case "*":
				temp = numbers[0] * numbers[1]
			case _:
				print("operation unknown.") 
		# the loop func only runs if len(numbers) > 2
		for n in range(1, len(numbers) - 1):
			match operations[n]:
				case "+":
					temp = temp + numbers[n + 1]
				case "-":
					temp = temp - numbers[n + 1]
				case "/":
					try:
						temp = temp / numbers[n + 1]
				
					except ZeroDivisionError:
						print(f"undefined at pos {n}: {temp}  {operations[n]}  {numbers[n+1]}")
						isDefinedOperations = False
						return isDefinedOperations
				case "*":
					temp = temp * numbers[n + 1]
				case _:
					print("")
		print(f"temp: {temp}")
		return temp


class DataPreprocessing:
	def numeric(data, isAMathOperations):
		numbers:list  = []
		operations:list = []
		for i in data:
			isNumber = i.isdigit()
			if isNumber == True:
				numbers.append(float(i))
			else:
				operations.append(i)
		if isAMathOperations:
			print(f"raw numeric preprocessing: {numbers} and {operations}")
			computed_result:float = HeaderOperator.math(numbers, operations)
			return computed_result
		else:
			return numbers # uses for splitting numbers in a text only
	def sortBlock(unsortedBlock:str):
		sortedBlock:list = []
		for c in unsortedBlock:
			sortedBlock.append(c)
		return sortedBlock

def header_finder(cleanString):
	match cleanString[0]:
		case "print":
			print(" ".join(cleanString[1:]))
		case "math":
			if cleanString[1] == "--no-space":
				unsortedNumericalBlock:list = DataPreprocessing.sortBlock(cleanString[2])
				results:float = DataPreprocessing.numeric(unsortedNumericalBlock, True)
				print(results)
			else:
				results:float = DataPreprocessing.numeric(cleanString[1:], True)
				print(results)
		case "name":
			name = cleanString[1:]
			shell_input()
		case _:
			print("garbage!")


def shell_input():
	data:str
	data = input("bayu@forge.sh> ")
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
	print(f"clnstring: {cleanString}")
	header_finder(cleanString)


shell_input()
