numbers = [4, 2, 2, 8, 3, 3, 1]

count = [0] * (max(numbers) + 1)

for num in numbers:
    count[num] += 1

result = []

for i in range(len(count)):
    for j in range(count[i]):
        result.append(i)

print(result)