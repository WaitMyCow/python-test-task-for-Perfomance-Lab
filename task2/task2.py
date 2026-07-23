import sys

circle_file = sys.argv[1]
points_file = sys.argv[2]

with open(circle_file, "r") as file:
    center_x, center_y = map(float, file.readline().split())
    radius = float(file.readline())

radius_squared = radius ** 2

with open(points_file, "r") as file:
    for line in file:
        x, y = map(float, line.split())
        distance_squared = (x - center_x) ** 2 + (y - center_y) ** 2
        if distance_squared == radius_squared:
            print(0)
        elif distance_squared < radius_squared:
            print(1)
        else:
            print(2)
            