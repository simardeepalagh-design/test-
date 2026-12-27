"""Binary search for a value in an ascending sequence.

Run the examples with:
    python -m doctest -v dsa/python/binary_search.py

Run the small demonstration with:
    python dsa/python/binary_search.py
"""


def binary_search(values: list[int], target: int) -> int:
    """Return an index of target in sorted values, or -1 when it is absent.

    The input must be sorted in ascending order. If the target appears more
    than once, any matching index may be returned.

    Examples:
        >>> binary_search([1, 3, 5, 7, 9], 7)
        3
        >>> binary_search([1, 3, 5, 7, 9], 2)
        -1
        >>> binary_search([], 4)
        -1
        >>> binary_search([6], 6)
        0
        >>> binary_search([1, 2, 2, 2, 5], 2) in (1, 2, 3)
        True
    """
    left = 0
    right = len(values) - 1

    while left <= right:
        middle = left + (right - left) // 2
        guess = values[middle]

        if guess == target:
            return middle
        if guess < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


if __name__ == "__main__":
    numbers = [2, 5, 8, 12, 16, 23, 38]
    target = 16
    result = binary_search(numbers, target)

    if result == -1:
        print(f"{target} was not found.")
    else:
        print(f"{target} found at index {result}.")
