import random

lower_bound = 1000
upper_bound = 9999
increments = [200, 600, 300, 400, 299]

current_lower = lower_bound
ranges = []

# Generate subranges
while current_lower <= upper_bound:
    for increment in increments:
        current_upper = current_lower + increment
        ranges.append((current_lower, current_upper))
        current_lower = current_upper + 1

# If the last subrange does not reach the upper bound, add the final subrange
if current_lower <= upper_bound:
    ranges.append((current_lower, upper_bound))

# Shuffle the ranges
random.shuffle(ranges)

# Assign types to the ranges
types = [f"type{i}" for i in range(5)]
assigned_types = {}

for i, subrange in enumerate(ranges):
    type_index = i % len(types)
    assigned_types[subrange] = types[type_index]

# Print the result
for subrange, subtype in assigned_types.items():
    print(f"{subrange[0]},{subrange[1]}, {subtype}")
