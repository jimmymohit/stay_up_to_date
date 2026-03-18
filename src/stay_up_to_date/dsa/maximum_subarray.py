"""Maximum Subarray.

Implement:
1. a brute-force solution
2. an optimized Kadane's algorithm solution
"""


def max_subarray_bruteforce(nums: list[int]) -> int:
    """Return the maximum subarray sum using the brute-force approach."""
    pass


def max_subarray_optimized(nums: list[int]) -> int:
    """Return the maximum subarray sum using the optimized approach."""
    pass


if __name__ == "__main__":
    test_cases = [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ([1], 1),
        ([5, 4, -1, 7, 8], 23),
    ]

    for nums, expected in test_cases:
        result = max_subarray_optimized(nums)
        print(f"nums={nums}, expected={expected}, got={result}")
