input = open("input.txt", "r").readlines()

program = ""

program = program + "acc = 2026\n"
# acc = acc + -128 if acc > 822 else acc
for line in input:
    if not line.find("if") == -1:
        line = line[:-1] + " else acc\n"
        spliced = line.split("if")
        statement = spliced[0][:-1][6:]
        line = f"acc = ({statement}) if {spliced[1]}"
        program = program + line
    else:
        program = program + line

program = program + '\nprint(acc)\n'

open("program.py", "w", encoding="utf-8").write(program)
        
print("Program created! use \033[1;91m'python3 program.py'\033[0m to run it!")
        

