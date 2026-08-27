s = "Hello World"
s2 = "Wonderful World"
result = " ".join(["".join(sorted(word.lower())) for word in s.split()])
print(result)
result2 = " ".join(["".join(sorted(word.lower())) for word in s2.split()])
print(result2)
