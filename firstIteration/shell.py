class HeaderOperator:
	def ops(numbers:list, operations:list):
		temp:float = 0
		
		match operations[0]:
			case "+":
				temp = numbers[0] + numbers[1]
			case "-":
				temp = numbers[0] - numbers[1]
			case ":":
				try:
					temp = numbers[0] - numbers[1]
					isDefinedOperations = "defined"
				except:
					isAddOperations = "undefined"
					return isAddOperations
			case "*":
				temp = numbers[0] * numbers[1]
			case _:
				print("operation unknown.") 
		for n in range(2, len(numbers) - 2):
			counter = n
			match operations[n + 1]:
				case "+":
					temp = temp + numbers[n]
				case "-":
					temp = temp - numbers[n]
				case "/":
					try:
						temp = numbers[0] / numbers[1]
						isDefinedOperations = "defined"
					except ZeroDivisionError:
						isAddOperations = "undefined"
						return isAddOperations
				case "*":
					temp = temp * numbers[n]
				case _:
					print("operation halted, unknown operation.")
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
			HeaderOperator.ops(numbers, operations)
		else:
			return numbers # uses for splitting numbers in a text only
		

def function_finder(cleanString):
	match cleanString[0]:
		case "print":
			print(" ".join(cleanString[1:]))
		case "ops":
			results = DataPreprocessing.numeric(cleanString[1:], True)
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
	function_finder(cleanString)


shell_input()
