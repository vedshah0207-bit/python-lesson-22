set_x = {"green", "blue"}
set_y = {"blue", "yellow"}
print(set_x)
print(set_y)

print()

print("intersection of 2 sets:")

set_z = set_x.intersection(set_y)
print(set_z)

print()

set_z = set_x.union(set_y)
print("union", set_z)

print()

set_z = set_x.difference(set_y)
print("difference", set_z)

print()

set_z = set_y.difference(set_x)
print("difference", set_z)

print()

set_z = set_x.symmetric_difference(set_y)
print("symmetric difference", set_z)