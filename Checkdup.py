def remove_duplicates(file_path):
    with open(file_path, 'r') as file:
        numbers = [line.strip() for line in file]

    seen_numbers = set()
    duplicates_indices = set()

    for i, number in enumerate(numbers):
        if number in seen_numbers:
            duplicates_indices.add(i)
        else:
            seen_numbers.add(number)

    deduplicated_numbers = [number for i, number in enumerate(numbers) if i not in duplicates_indices]

    with open(file_path, 'w') as file:
        file.write('\n'.join(deduplicated_numbers))

file_path = 'Recharge_Number100.txt'
remove_duplicates(file_path)

print("Duplicates removed.")
