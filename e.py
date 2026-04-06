def binary_search(search_list, value):
    path_to_target = []
    low = 0
    high = len(search_list) - 1
    while low <= high:
        mid = (low + high) // 2
        value_at_middle = search_list[mid]
        path_to_target.append(value_at_middle)

        if value == value_at_middle:
            return path_to_target, f'Value found at index {mid}'
        elif value > value_at_middle:
            low = mid + 1
        else:
            high = mid - 1

    return [], "Value not found"

print(binary_search([1, 2, 3, 4, 5], 3))
print(binary_search([1, 2, 3, 4, 5, 9], 4))
print(binary_search([1, 3, 5, 9, 14, 22], 10))


def square_root_bisection(number, tolerance=1e-7, max_iterations=100):
    # Handle negative numbers
    if number < 0:
        raise ValueError("Square root of negative number is not defined in real numbers")

    # Handle 0 and 1
    if number == 0 or number == 1:
        print(f"The square root of {number} is {number}")
        return number

    # Set initial bounds
    low = 0
    high = max(1, number)

    iteration = 0

    while iteration < max_iterations:
        mid = (low + high) / 2

        # Check interval width (key fix)
        if (high - low) <= tolerance:
            print(f"The square root of {number} is approximately {mid}")
            return mid

        # Adjust bounds
        if mid * mid < number:
            low = mid
        else:
            high = mid

        iteration += 1

    # If not converged
    print(f"Failed to converge within {max_iterations} iterations")
    return None


def merge_sort(array):
    if len(array) <= 1:
        return

    middle_point = len(array) // 2
    left_part = array[:middle_point]
    right_part = array[middle_point:]

    merge_sort(left_part)
    merge_sort(right_part)

    left_array_index = 0
    right_array_index = 0
    sorted_index = 0

    while left_array_index < len(left_part) and right_array_index < len(right_part):
        if left_part[left_array_index] < right_part[right_array_index]:
            array[sorted_index] = left_part[left_array_index]
            left_array_index += 1
        else:
            array[sorted_index] = right_part[right_array_index]
            right_array_index += 1
        sorted_index += 1

    while left_array_index < len(left_part):
        array[sorted_index] = left_part[left_array_index]
        left_array_index += 1
        sorted_index += 1

    while right_array_index < len(right_part):
        array[sorted_index] = right_part[right_array_index]
        right_array_index += 1
        sorted_index += 1


if __name__ == '__main__':
    numbers = [4, 10, 6, 14, 2, 1, 8, 5]
    print('Unsorted array: ')
    print(numbers)
    merge_sort(numbers)
    print('Sorted array: ')
    print(numbers)










def hanoi_solver(n):
    source = list(range(n, 0, -1))
    auxiliary = []
    target = []

    moves = []

    def record():
        moves.append(f"{source} {auxiliary} {target}")

    def solve(num, src, aux, tgt):
        if num == 1:
            tgt.append(src.pop())
            record()
        else:
            solve(num - 1, src, tgt, aux)
            tgt.append(src.pop())
            record()
            solve(num - 1, aux, src, tgt)

    record()

    solve(n, source, auxiliary, target)

    return "\n".join(moves)