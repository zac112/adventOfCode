from collections import Counter 
with open('data.txt') as f:
    ids = Counter(map(int,f.readlines()))

print("Most common things",ids.most_common(3))
print("Least common things",list(ids.most_common()[-3:]))
