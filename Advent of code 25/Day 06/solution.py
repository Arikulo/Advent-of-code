import numpy as np

# version = 'example'
version = 'puzzle'

with open(f'Day 06/{version}.txt') as f:
    maths = f.read().split('\n')
    columns=np.array([[int(x) for x in line.split()] for line in maths[:-1]]).T
    length=max(len(str(a)) for x in columns for a in x)

    operations=[x for x in maths[-1].split(' ') if x!='']

part_1=0

for i in range(len(operations)):
    if operations[i]=='+':
        part_1+=sum(columns[i])
    
    elif operations[i]=='*':
        part_1+=np.prod(columns[i])

print(part_1)

with open(f'Day 06/{version}.txt') as f:
    maths =[x.split('\n')[0] for x in f.readlines()[:-1]]

new_numbers=[]
for i in range(len(maths[0])):
    stuff=''.join([x[i] for x in maths if x[i]!=' '])
    new_numbers.append(stuff)

indexes=[i for i,x in enumerate(new_numbers) if x=='']
chunks=[[int(x) for x in new_numbers[i:j] if x!=''] for i,j in zip([0]+indexes,indexes+[None])]

part_2=0

for i in range(len(operations)):

    if operations[i]=='+':
        part_2+=sum(chunks[i])

    elif operations[i]=='*':
        placeholder=1
        for i in chunks[i]:
            placeholder*=i
        part_2+=placeholder



print(part_2)