"""Contains Duplicate.

Implement:
1. a brute-force solution
2. an optimized set-based solution
"""


def contains_duplicate_bruteforce(nums: list[int]) -> bool:
    """Return True if any value appears at least twice."""
    pass


def contains_duplicate_optimized(nums: list[int]) -> bool:
    """Return True if any value appears at least twice."""
    pass


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
    ]

    for nums, expected in test_cases:
        result = contains_duplicate_optimized(nums)
        print(f"nums={nums}, expected={expected}, got={result}")
