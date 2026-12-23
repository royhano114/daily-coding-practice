"""Day 23: Backtracking.

Two classic backtracking exercises:
1. subsets(nums): every subset of a list of distinct numbers, built by
   deciding include/exclude for each element and undoing the choice.
2. permutations(nums): every ordering of a list of distinct numbers,
   built by trying each unused element next and undoing the choice.
"""


def subsets(nums):
    """Return all subsets of ``nums`` (distinct values), as lists."""
    result = []
    path = []

    def dfs(start):
        result.append(list(path))
        for i in range(start, len(nums)):
            path.append(nums[i])
            dfs(i + 1)
            path.pop()

    dfs(0)
    return result


def permutations(nums):
    """Return all permutations of ``nums`` (distinct values), as lists."""
    result = []
    path = []
    used = [False] * len(nums)

    def dfs():
        if len(path) == len(nums):
            result.append(list(path))
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            dfs()
            path.pop()
            used[i] = False

    dfs()
    return result


if __name__ == "__main__":
    assert subsets([]) == [[]]
    assert sorted(map(tuple, subsets([1, 2, 3]))) == [
        (), (1,), (1, 2), (1, 2, 3), (1, 3), (2,), (2, 3), (3,),
    ]
    assert len(subsets([1, 2, 3, 4])) == 16
    assert permutations([]) == [[]]
    assert sorted(map(tuple, permutations([1, 2, 3]))) == [
        (1, 2, 3), (1, 3, 2), (2, 1, 3),
        (2, 3, 1), (3, 1, 2), (3, 2, 1),
    ]
    assert len(permutations([1, 2, 3, 4])) == 24
    print("backtracking: all tests passed")
