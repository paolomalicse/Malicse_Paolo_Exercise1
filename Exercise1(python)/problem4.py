set = "Hello"
set1 = "World"
set2 = "Dog"
set3  = ""

n = 1
n1 = 3
n2 = 15
n3 = 2

print(set[:n] + set[n+1:] if n < len(set) else set)
print(set1[:n1] + set1[n1+1:] if n1 < len(set1) else set1)
print(set2[:n2] + set2[n2+1:] if n2 < len(set2) else set2)
print(set3[:n3] + set3[n3+1:] if n3 < len(set3) else set3)
