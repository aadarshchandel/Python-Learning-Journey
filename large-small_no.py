no=[10,5,25,3,18]
large=no[0]
small=no[0]
for num in no:
    if num>large:
        large=num
    if num<small:
        small=num
print("largest:\t",large)
print("smallest:\t",small)