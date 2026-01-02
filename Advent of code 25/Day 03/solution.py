from itertools import combinations as comb

with open('Day 03/puzzle.txt') as f:
    banks=list(map(int, f.read().strip().split()))


def sorting(arr,amount=2):
    subsets=list(comb(arr,amount))
    subsets_sums=["".join(map(str,i)) for i in subsets] 

    maximum=max(subsets_sums)
    position=subsets_sums.index(maximum)

    return list(subsets[position]) + [0], maximum

def find_batteries(banks,amount=2):
    total=0
    for bank in banks:
        spares=[0]*(amount+1)

        for place,i in enumerate(str(bank)):
            i=int(i)

            if i>spares[-1]:
                spares[-1]=i

            spares,maximum=sorting(spares,amount)

        total += int(maximum)

    print(total)

find_batteries(banks,amount=2)
find_batteries(banks,amount=12)