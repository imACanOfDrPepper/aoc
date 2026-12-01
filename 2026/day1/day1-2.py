from collections import Counter

file_path = "day1-input.txt"
with open(file_path, "r") as file:
    lines = file.readlines()

counts = [int(v[0]) for v in Counter(lines).most_common()[-3:]]

print(counts[0] * counts[1] * counts[2])
