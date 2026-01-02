import re
from itertools import combinations

with open('Day 10/example.txt') as f:
    data=f.read().splitlines()


def toggle_positions(diagram, positions):
    """Toggle positions in diagram between '.' and '#'"""
    diagram_list = list(diagram)
    for pos in positions:
        if diagram_list[pos] == '.':
            diagram_list[pos] = '#'
        else:
            diagram_list[pos] = '.'
    return ''.join(diagram_list)


def can_turn_off(diagram, buttons):
    """Check if diagram can be made fully off (all dots), find minimum button presses"""
    n = len(buttons)
    target = '.' * len(diagram)
    
    # Try all combinations of button presses, starting from smallest
    for r in range(n + 1):
        for combo in combinations(range(n), r):
            current = diagram
            for button_idx in combo:
                current = toggle_positions(current, buttons[button_idx])
            if current == target:
                return True, combo  # Returns first (minimum) solution
    return False, None


total_button_presses = 0

for line_num, line in enumerate(data):
    diagram = re.findall(r'\[([^\]]*)\]', line)[0]
    button_strs = re.findall(r'\(([^)]*)\)', line)
    joltage_str = re.findall(r'\{([^}]*)\}', line)[0]
    
    # Parse buttons as lists of positions
    buttons = []
    for btn in button_strs:
        positions = [int(x) for x in btn.split(',')]
        buttons.append(positions)
    
    # Parse joltages
    joltages = [int(x) for x in joltage_str.split(',')]
    
    # Check if can turn off
    can_off, combo = can_turn_off(diagram, buttons)
    
    print(f"Line {line_num + 1}: {diagram}")
    print(f"  Can turn off: {can_off}")
    if can_off:
        num_presses = len(combo)
        print(f"  Button combination: {combo}")
        print(f"  Number of presses: {num_presses}")
        total_button_presses += num_presses
    print()

print(f"Total button presses: {total_button_presses}")




