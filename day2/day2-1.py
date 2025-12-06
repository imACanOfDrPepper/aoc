file_path = 'day2-input.txt'

with open(file_path, 'r') as file:
    ranges = file.readlines()[0]

ranges = ranges.split(",")

output = 0

for id_range in ranges:
    low_bound, high_bound = [int(val) for val in id_range.split("-")]

    for id_num in range(low_bound, high_bound+1):
        length = len(str(id_num))

        if length % 2 == 1:
            continue

        lower_half = int(str(id_num)[:length//2])
        upper_half = int(str(id_num)[length//2:])

        if lower_half == upper_half:
            output += id_num

print(output)
