"""Day 22: Two pointers.

Two classic two-pointer exercises:
1. two_sum_sorted(nums, target): find a pair in a sorted list that
   adds up to target, in O(n) time by moving pointers inward.
2. remove_duplicates(nums): compact a sorted list in place so each
   value appears once, returning the new length.
"""


def two_sum_sorted(nums, target):
    """Return indices (i, j), i < j, with nums[i] + nums[j] == target.

    ``nums`` must be sorted ascending. Return None if no pair matches.
    """
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return (left, right)
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def remove_duplicates(nums):
    """Compact sorted ``nums`` in place; return the unique count.

    The first ``count`` elements afterwards are the distinct values
    in ascending order.
    """
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write


if __name__ == "__main__":
    assert two_sum_sorted([1, 2, 4, 6, 10], 8) == (1, 3)
    assert two_sum_sorted([1, 2, 4, 6, 10], 3) == (0, 1)
    assert two_sum_sorted([1, 2, 4, 6, 10], 100) is None
    assert two_sum_sorted([], 0) is None
    data = [1, 1, 2, 2, 2, 3, 5, 5]
    count = remove_duplicates(data)
    assert count == 4
    assert data[:count] == [1, 2, 3, 5]
    assert remove_duplicates([]) == 0
    assert remove_duplicates([7]) == 1
    print("two pointers: all tests passed")
