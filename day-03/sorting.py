"""Day 3: 排序算法——归并排序与快速排序。

用法: python3 day-03/sorting.py
"""


def merge_sort(xs: list[int]) -> list[int]:
    """归并排序，返回新的已排序列表（不修改原列表）。"""
    if len(xs) <= 1:
        return list(xs)
    mid = len(xs) // 2
    left = merge_sort(xs[:mid])
    right = merge_sort(xs[mid:])
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(xs: list[int]) -> list[int]:
    """快速排序，返回新的已排序列表（不修改原列表）。"""
    if len(xs) <= 1:
        return list(xs)
    pivot = xs[len(xs) // 2]
    less = [x for x in xs if x < pivot]
    equal = [x for x in xs if x == pivot]
    greater = [x for x in xs if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


def is_sorted(xs: list[int]) -> bool:
    """判断列表是否按升序排列。"""
    return all(xs[i] <= xs[i + 1] for i in range(len(xs) - 1))


def main() -> None:
    sample = [5, 2, 9, 1, 7, 3, 8, 4, 6]
    print("original:", sample)
    print("merge_sort:", merge_sort(sample))
    print("quick_sort:", quick_sort(sample))
    print("is_sorted:", is_sorted(merge_sort(sample)))


if __name__ == "__main__":
    # 自测
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([5, 5, 5]) == [5, 5, 5]
    assert merge_sort([9, 8, 7, 6]) == [6, 7, 8, 9]
    assert merge_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([5, 5, 5]) == [5, 5, 5]
    assert quick_sort([9, 8, 7, 6]) == [6, 7, 8, 9]
    assert quick_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    cases = [
        [5, 2, 9, 1, 7, 3, 8, 4, 6],
        [10, -1, 3, 3, 0, -5, 8],
        list(range(20, 0, -1)),
    ]
    for case in cases:
        assert merge_sort(case) == sorted(case)
        assert quick_sort(case) == sorted(case)
        assert is_sorted(merge_sort(case)) is True
    original = [4, 2, 5, 1, 3]
    merge_sort(original)
    quick_sort(original)
    assert original == [4, 2, 5, 1, 3]  # 两种排序都不修改原列表
    assert is_sorted([]) is True
    assert is_sorted([1]) is True
    assert is_sorted([1, 2, 2, 3]) is True
    assert is_sorted([2, 1]) is False
    main()
    print("All tests passed.")
