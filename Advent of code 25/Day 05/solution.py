import numpy as np

with open('Day 05/puzzle.txt') as f:
    lines = f.read().split('\n')
    empty=lines.index('')
    ranges=lines[:empty]
    numbers=list(map(int, lines[empty+1:]))

    lower_ranges=[int(rng.split('-')[0]) for rng in ranges]
    upper_ranges=[int(rng.split('-')[1])+1 for rng in ranges]

    values=np.array([lower_ranges,upper_ranges])
    values=values.T[np.argsort(values.T[:,0])]

    total_length=sum(int(b)+1-int(a) for a,b in (rng.split('-') for rng in ranges))

part_1=0

for number in numbers:
    larger_than=[val for val in values if val[0]<=number]
    if any(number<val[1] for val in larger_than):
        part_1+=1

print(part_1)

for place in range(len(values)):
    if len(values[place])==1:
        pass
    start, end = values[place]

    for second_place in range(place+1, len(values)):
        other_start, other_end = values[second_place]

        if other_start>=start and other_end<=end:
            total_length-=(other_end-other_start)
            values[second_place]=[0]


        if start<=other_start<end and other_end>end:
            total_length-=(end-other_start)

            values[second_place][0]=end


print(total_length)

