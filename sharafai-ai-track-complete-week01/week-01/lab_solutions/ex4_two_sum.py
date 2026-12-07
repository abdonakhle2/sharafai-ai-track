from typing import List, Optional


def two_sum(nums: List[int], target: int) -> Optional[List[int]]:
    """
    Find indices of two numbers in `nums` that add up to `target` in O(N) time.
    Uses a single-pass hash map (dict) mapping value -> index.
    """
    seen: dict[int, int] = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], index]
        seen[num] = index
    return None


if __name__ == "__main__":
    # Standard case
    assert two_sum([2, 7, 11, 15], 9) == [0, 1], "Failed standard case"
    # Edge case: Empty list
    assert two_sum([], 9) is None, "Failed empty list case"
    # Edge case: No valid pair exists
    assert two_sum([1, 2, 3], 10) is None, "Failed no-solution case"
    # Edge case: Negative numbers
    assert two_sum([-3, 4, 3, 90], 0) == [0, 2], "Failed negative numbers case"
    # Edge case: Duplicate numbers forming target
    assert two_sum([3, 3], 6) == [0, 1], "Failed duplicate numbers case"
    # Edge case: Single element list
    assert two_sum([5], 5) is None, "Failed single element case"

    print("All assertions passed successfully!")
