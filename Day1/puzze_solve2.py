with open ('puzzle_input.txt','r') as f:
	string = f.read()

str_list = string.split('\n')[:-1]

print(str_list)

safe = list(range(0,100))
print(str_list)
p=50
zeros=0

for ins in str_list:
	print(ins)
	if ins[0] == "L":
		p -=  int(ins[1:])
		zeros -= (p // 100)
		p = safe[p % 100]
	elif ins[0] == "R":
		p += int(ins[1:])
		zeros += (p // 100)
		p = p % 100
	print(ins, p)
	print(zeros)
	
print(zeros)

