def print_unique_elements(arr):
    seen = set()  # Set to track all seen elements
    unique = []   # List to track unique elements in their first occurrence order
    
    for element in arr:
        if element not in seen:
            seen.add(element)
            unique.append(element)
    
    # Print the unique elements
    print(" ".join(map(str, unique)))

# Read input
N = int(input().strip())
array = list(map(int, input().strip().split()))

# Print unique elements
print_unique_elements(array)
