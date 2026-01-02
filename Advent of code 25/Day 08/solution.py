import numpy as np
import matplotlib.pyplot as plt


filepath = 'Day 08/puzzle.txt'
# filepath = 'Day 08/example.txt'

if filepath=='Day 08/example.txt':
    amount=10
else:
    amount=1000

with open(filepath) as f:
    data=[ [int(x) for x in a.split(',')] for a in f.read().splitlines()]

def distance(p1, p2):
    return int(np.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2+ (p1[2]-p2[2])**2))


circuits=[]
dist_array=[]


for i in range(len(data)):
    line=[]
    for j in range(i+1,len(data)):
        dist_array.append((distance(data[i], data[j]), i, j))

dist_array.sort()  


def part_1(dist_array,amount):
    circuits=[]

    for _ in range(amount):
        minimum=dist_array.pop(0)
        x, y=minimum[1], minimum[2]

        x_pos=[i for i, circuit in enumerate(circuits) if x in circuit]
        y_pos=[i for i, circuit in enumerate(circuits) if y in circuit]

        if x_pos == y_pos and x_pos:
            continue

        elif x_pos != y_pos and x_pos and y_pos:
            circuits[x_pos[0]]=list(set(circuits[x_pos[0]] + circuits[y_pos[0]]))

            circuits.pop(y_pos[0])

        elif x_pos:
            circuits[x_pos[0]].append(y)
        
        elif y_pos:
            circuits[y_pos[0]].append(x)

        else:
            circuits.append([x, y])
    


    value=1
    lengths=sorted([len(circuit) for circuit in circuits], reverse=True)[:3]
    for length in lengths:
        value*=length

    print(value)





def part_2(dist_array,data):
    circuits=[]

    while not (len(circuits)==1 and len(circuits[0])>len(data)-1):
        minimum=dist_array.pop(0)
        x, y=minimum[1], minimum[2]

        x_pos=[i for i, circuit in enumerate(circuits) if x in circuit]
        y_pos=[i for i, circuit in enumerate(circuits) if y in circuit]

        if x_pos == y_pos and x_pos:
            continue

        elif x_pos != y_pos and x_pos and y_pos:
            circuits[x_pos[0]]=list(set(circuits[x_pos[0]] + circuits[y_pos[0]]))

            circuits.pop(y_pos[0])

        elif x_pos:
            circuits[x_pos[0]].append(y)
        
        elif y_pos:
            circuits[y_pos[0]].append(x)

        else:
            circuits.append([x, y])


    # print(circuits)

    return x,y


# print(dist_array[:40])

part_1(dist_array.copy(), amount)
a,b=part_2(dist_array.copy(),data)

print(data[a][0]*data[b][0])


# print(dist_array)
# stuff=[data[i] for pair in all_list for i in pair]

# print(stuff)



# dist_array=np.array(dist_array)
# plt.imshow(dist_array)
# plt.colorbar()
# plt.show()

# print(f"The closest pair of points is {closest_pair} with a distance of {min_dist}")