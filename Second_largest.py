numbers=[10,20,5,30,25]
largest=float("-inf")
second_largest=float("-inf")
for num in numbers:
    if num >largest:
        second_largest=largest
        largest=num
    elif num>second_largest and num!=largest:
        second_largest=num
print("second Largest:",second_largest)