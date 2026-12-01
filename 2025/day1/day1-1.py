file_path = "day1-input.txt"
with open(file_path, "r") as file:
    lines = file.readlines()

dial = 50
password = 0

for line in lines:
    direction_char = line[0]
    if direction_char == "L":
        direction = -1
    else:
        direction = 1

    amount = int(line[1:])
    dial += amount * direction

    while not ((dial >= 0) and (dial <= 99)):
        dial += direction * -100

    if dial == 0:
        password += 1

print(password)
