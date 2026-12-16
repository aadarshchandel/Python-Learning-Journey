numbers=[2,4,3,5,7]
target=7
for i in range(len(numbers)):
    for j in range(len(numbers)):
        if numbers[i]+numbers[j]==target:
            print(numbers[i],numbers[j])
print("\n")

seen = set()
for num in numbers:
    required = target -num
    if required in seen:
        print(required,num)
    seen.add(num)
 