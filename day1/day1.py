import fileinput
filename = 'day1_input.txt'
# filename = "sample.txt"

start_position = 50

land_on_zero_count = int(0)

def solve(line): 
    global start_position
    line = line.strip()

    if not line:
        return
    try:
        steps = int(line[1:])
    except ValueError:
        return
    if line[0] == "L":
        start_position -= steps
        handle_out_of_bounds()
    elif line[0] == "R":
        start_position += steps
        handle_out_of_bounds() 

def handle_out_of_bounds():
    global start_position
    if start_position < 0 or start_position > 99:
        start_position = start_position % 100

for i, line in enumerate(fileinput.input(files=filename), start=1):
    # print(line, end="")
    solve(line)
    if(start_position == 0):
        land_on_zero_count += 1
    # print(start_position)
    # if i == 10:
    #     break

print(land_on_zero_count)