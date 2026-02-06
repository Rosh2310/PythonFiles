# Algorithm to find the largest number in a list

def find_largest(numbers):
    # Step 2: Assume first number is largest
    largest = numbers[0]

    # Step 3: Compare with every other number
    for num in numbers:
        if num > largest:
            largest = num  # Step 4: Update if a bigger number is found

    # Step 6: Print the result
    print("The largest number is:", largest)

# Example list
nums = [10, 45, 23, 78, 56]

# Call the function
find_largest(nums)
