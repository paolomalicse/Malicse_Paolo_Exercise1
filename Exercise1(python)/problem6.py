import string

s = "abcdefghijklmnopqrstuvwxyz" 
s2 = "The quick brown fox jumps over the lazy dog"
s3 = "Hello"

letters = set(s.replace(" ", "").lower())
letters2 = set(s2.replace(" ", "").lower())
letters3 = set(s3.replace(" ", "").lower())

print(set(string.ascii_lowercase).issubset(letters))
print(set(string.ascii_lowercase).issubset(letters2))
print(set(string.ascii_lowercase).issubset(letters3))
