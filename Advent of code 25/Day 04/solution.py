
with open('Day 04/puzzle.txt') as f:
    data = [list(line) for line in f.read().strip().split('\n')]


def count_neighbors(data,x,y):
    neighbors=0
    directions=[(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]
    for direction in directions:
        new_x=x+direction[0]
        new_y=y+direction[1]
        if 0<=new_x<len(data) and 0<=new_y<len(data[0]) and data[new_x][new_y]=='@':
            neighbors+=1
    if neighbors<4:
        return True
    return False

papers=[(x,y) for x in range(len(data)) for y in range(len(data[0])) if data[x][y]=='@']
length=len(papers)

part_1=0

for paper in papers:
    if count_neighbors(data,paper[0],paper[1]):
        part_1+=1

print(f'part_1: {part_1}')

carry_on=True

part_2=0

while carry_on:
    for paper in papers:
        if count_neighbors(data,paper[0],paper[1]):
            part_2+=1
            data[paper[0]][paper[1]]='.'
    
    papers=[(x,y) for x in range(len(data)) for y in range(len(data[0])) if data[x][y]=='@']
    if length==len(papers):
        carry_on=False
    length=len(papers)


print(f'part_2: {part_2}')





