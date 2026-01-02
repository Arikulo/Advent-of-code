
with open('Day 01/puzzle.txt') as f:
    lines = f.read().split('\n')


number=50
number_2=50
direction={'L':-1,'R':1}
part_1,part_2=0,0


for line in lines:
    sign,step=line[0],int(line[1:])

    increment=direction[sign]*step

    quotient,remainder=divmod(number+increment,100)
    quotient=abs(quotient)

    if increment<0 and remainder==0:
        quotient+=1

    if quotient>0 and number==0 and increment<0:
        quotient-=1

    part_2+=quotient
    number=remainder

    if number==0:
        part_1+=1


print(f'\nPart 1 = {part_1},    Part 2 = {part_2}\n')

