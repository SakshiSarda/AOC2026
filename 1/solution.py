from collections import Counter

with open("input.txt") as f:
    ids = [line.strip() for line in f if line.strip()]

counts = Counter(ids)
top_three = counts.most_common(3)

answer = 1
for id_, count in top_three:
    answer *= int(id_)

print(top_three)
print(answer)