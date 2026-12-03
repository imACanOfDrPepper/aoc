file_path = "day2-input.txt"
with open(file_path, "r") as file:
    lines = file.readlines()

prg = lines[0].translate(str.maketrans({"r": "0", "o": "1", "y": "2", "g": "3", "b": "4", "v": "5"})).strip()
curr = 0
total = 0

for num in prg:
    num = int(num)

    total += num - curr

    if num <= curr: total += 6

    curr = num

    print(f"num: {num}, curr: {curr}, total: {total}")


print(total)
