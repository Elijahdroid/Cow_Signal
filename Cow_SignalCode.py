file = open("cowsignal.in", "r")
cow_num = file.readline()
cow_input = file.readlines()
f = open("cowsignal.out", "w")


cow_num = cow_num.split()

times = cow_num[len(cow_num)-1]
cow_output = []
string = ""
for i in range(0, len(cow_input)):
    for j in range(0, len(cow_input[i])):
        if cow_input[i][j] == "\n":
            string += "\n"
        else:
            string += cow_input[i][j]
            string += cow_input[i][j]
    cow_output.append(string)
    cow_output.append(string)
    string = ""

f.writelines(cow_output)
f.close()

