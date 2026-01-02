
with open('Day 07/puzzle.txt') as f:
    manifold = [list(x) for x in f.read().split('\n')]


part_1=0
part_2=0

for first in range(len(manifold)-1):
    second = first + 1
    if first == 0:
        manifold[first][manifold[first].index('S')] = 1

    timelines= [(i, x) for i, x in enumerate(manifold[first]) if x not in  ['^','.']]
    for pos,val in timelines:
        if manifold[second][pos] == '.':
            manifold[second][pos] = val

        elif type(manifold[second][pos])==int:
            manifold[second][pos] += val


        elif manifold[second][pos] == '^':

            if type(manifold[second][pos-1])==int:
                manifold[second][pos-1] += val
            else:
                manifold[second][pos-1] = val

            if type(manifold[second][pos+1])==int:
                manifold[second][pos+1] += val
            else:
                manifold[second][pos+1] = val
            part_1+=1



part_2=sum(x for x in manifold[-1] if type(x)==int)

print(part_1)
print(part_2)

