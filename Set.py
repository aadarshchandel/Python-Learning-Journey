tags={"python","code","learn","python"}
print(tags)
tags.add("beginner")
print(tags)
tags.discard("beginner")
print(tags)

set_a={1,2,3}
set_b={1,2,3}
print(set_a | set_b)
print(set_a & set_b)
print(set_a - set_b)
cites={"Ujjain","Indore","Ujjain","Dewas"}
print(cites)
unique_lengths={len(c) for c in cites}
print(unique_lengths)
