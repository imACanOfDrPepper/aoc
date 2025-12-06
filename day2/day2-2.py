file_path = 'day2-input.txt'

with open(file_path, 'r') as file:
    ranges = file.readlines()[0]

ranges = ranges.split(",")

output = 0

for id_range in ranges:
    low_bound, high_bound = [int(val) for val in id_range.split("-")]

    for id_num in range(low_bound, high_bound+1):
        length = len(str(id_num))
        
        for window_size in range(1, length//2+1):
            bad_flag = False

            if len(str(id_num)) % window_size != 0:
                continue

            window = str(id_num)[:window_size]
            rest = str(id_num)[window_size:]

            while rest:
                part = rest[:window_size]
                if part == window:
                    rest = rest[window_size:]
                else:
                    bad_flag = True
                    break

            if bad_flag:
                continue
            else:
                output += id_num
                break

print(output)
