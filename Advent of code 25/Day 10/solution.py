import re
from itertools import combinations

with open('Day 10/puzzle.txt') as f:
    data=f.read().splitlines()

diagram_dict={'.':'#', '#':'.'}

total=0

for place,line in enumerate(data):
    diagram = re.findall(r'\[([^\]]*)\]', line)[0]
    buttons = [list(map(int, btn.split(','))) for btn in re.findall(r'\(([^)]*)\)', line)]
    joltage = list(map(int, re.findall(r'\{([^}]*)\}', line)[0].split(',')))

    data[place] = (diagram, buttons, joltage)
    initial='.'*len(diagram)

    for i in range(1, len(buttons)+1):
        for combo in combinations(range(len(buttons)), i):
            current = list(diagram)
            for button_idx in combo:
                for pos in buttons[button_idx]:
                    current[pos] = diagram_dict[current[pos]]
            if ''.join(current) == initial:
                total+=i
                break
        else:
            continue
        break


print("Total button presses:", total)





