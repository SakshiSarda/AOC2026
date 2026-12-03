from collections import Counter

with open("input.txt") as f:
    ids = [line.strip() for line in f if line.strip()]

counts = Counter(ids)
least_three = counts.most_common()[-3:]

answer = 1
for id_, count in least_three:
    answer *= int(id_)

print(least_three)
print(answer)