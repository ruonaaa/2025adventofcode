### PART 1 ###
with open('/Users/ruolinchen/Coding/2025adventofcode/Day 1/input.txt', 'r') as file:
    pointer = 50
    count = 0
    for line in file:
        direction = line[0]
        distance = int(line[1:])
        # print(direction, distance, pointer)
        if direction == 'L':
            for i in range(distance):
                if pointer == 0:     
                    pointer = 99
                else:
                    pointer-=1
        if direction == 'R':
            for i in range(distance):
                if pointer == 99:
                    pointer = 0
                else:
                    pointer+=1
        if pointer == 0:
            count+=1
    print(count)

### PART 2 ###
with open('/Users/ruolinchen/Coding/2025adventofcode/Day 1/input.txt', 'r') as file:
    pointer = 50
    count = 0
    for line in file:
        direction = line[0]
        distance = int(line[1:])
        # print(direction, distance, pointer)
        if direction == 'L':
            for i in range(distance):
                if pointer == 0:     
                    pointer = 99
                    count+=1
                else:
                    pointer-=1
        if direction == 'R':
            for i in range(distance):
                if pointer == 0:
                    count+=1
                if pointer == 99:
                    pointer = 0
                else:
                    pointer+=1
    print(count)