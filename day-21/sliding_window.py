"""Day 21: Sliding window.

Two classic sliding-window exercises:
1. max_subarray_sum(nums, k): maximum sum of any contiguous subarray
   of fixed length k, in O(n) time instead of O(n*k).
2. longest_unique_substring(s): length of the longest substring
   without repeating characters, using a variable-size window.
"""


def max_subarray_sum(nums, k):
    """Return the maximum sum of a contiguous subarray of length k."""
    if k <= 0 or k > len(nums):
        raise ValueError("k must be between 1 and len(nums)")
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best


def longest_unique_substring(s):
    """Return the length of the longest substring with unique chars."""
    last_seen = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert max_subarray_sum([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_subarray_sum([-1, -2, -3], 2) == -3
    assert max_subarray_sum([5], 1) == 5
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    assert longest_unique_substring("") == 0
    print("sliding window: all tests passed")
