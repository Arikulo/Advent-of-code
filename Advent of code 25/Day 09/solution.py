import numpy as np
import matplotlib.pyplot as plt

with open('Day 09/puzzle.txt') as f:
    data=[[int(x) for x in a.split(',')] for a in f.read().splitlines()]

def area(point_1,point_2):
    return (1+abs(point_1[0]-point_2[0])) * (1+abs(point_1[1]-point_2[1]))

largest_area=0
part_2=0
part_2_points=[]

for i in range(len(data)):
    for j in range(i+1,len(data)):
        if area(data[i], data[j])>largest_area:
            largest_area=area(data[i], data[j])
        if  area(data[i], data[j])>part_2 and ((data[i][1]<50130 and data[j][1]<50130) or (data[i][1]>50130 and data[j][1]>50130)):
            part_2=area(data[i], data[j])
            part_2_points=[data[i],data[j]]

print(largest_area)
print(part_2)

print(part_2_points)

for i in range(len(data)-1):
    plt.plot([data[i][0],data[i+1][0]],[data[i][1],data[i+1][1]])



plt.show()
