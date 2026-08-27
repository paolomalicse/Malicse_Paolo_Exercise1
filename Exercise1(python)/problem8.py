s = "Python is Awesome"
s2 = "Hello World"
result = " ".join([word[::-1].swapcase() for word in s.split()])
result2 = " ".join([word[::-1].swapcase() for word in s2.split()])
print(result)
print(result2)
