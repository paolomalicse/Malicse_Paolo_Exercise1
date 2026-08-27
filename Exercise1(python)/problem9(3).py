from collections import Counter

s = "Python"
freq = Counter(s)
repeats = sorted([ch for ch, count in freq.items() if count > 1])

if repeats:
    print(len(repeats))
    print(" ".join(repeats))
else:
    print(0)
    print("None")
