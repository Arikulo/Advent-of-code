with open('Day 02/puzzle.txt') as f:
    ranges = f.readline().split(',')

factors_dict={1:[1],2:[1,2],3:[1,3],4:[1,2,4],5:[1,5],6:[1,2,3,6],7:[1,7],8:[1,2,4,8],9:[1,3,9],10:[1,2,5,10]}
part_1,part_2=0,0

for ids in ranges:
    start, end = map(int, ids.split('-'))
    for i in range(start, end + 1):
        i=str(i)
        length=len(i)
        factors=factors_dict[length]

        for factor in factors[:-1]:
            if i[:factor]* (length//factor) == i:
                part_2 += int(i)
                break

        if i[:length//2]*2==i:
            part_1 += int(i)  
        
print(f'Part 1: {part_1}\nPart 2: {part_2}')
