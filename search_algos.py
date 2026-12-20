import math


def linear_search(arr, target):
    steps = 0
    for i, element in enumerate(arr):
        steps += 1
        if element == target:
            return i, steps
    return -1, steps


def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    steps = 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, steps


def ternary_search(arr, target, left=None, right=None, steps=0):
    if left is None:
        left, right = 0, len(arr) - 1
    if left <= right:
        steps += 1
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3
        if arr[mid1] == target:
            return mid1, steps
        elif arr[mid2] == target:
            return mid2, steps
        elif target < arr[mid1]:
            return ternary_search(arr, target, left, mid1 - 1, steps)
        elif target > arr[mid2]:
            return ternary_search(arr, target, mid2 + 1, right, steps)
        else:
            return ternary_search(arr, target, mid1 + 1, mid2 - 1, steps)
    return -1, steps


def _binary_sub(arr, target, left, right, steps):
    while left <= right:
        steps += 1
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1, steps


def exponential_search(arr, target):
    if not arr:
        return -1, 0
    steps = 1
    if arr[0] == target:
        return 0, steps
    i = 1
    n = len(arr)
    while i < n and arr[i] <= target:
        steps += 1
        i *= 2
    return _binary_sub(arr, target, i // 2, min(i, n - 1), steps)


def interpolation_search(arr, target):
    low, high = 0, len(arr) - 1
    steps = 0
    while low <= high and target >= arr[low] and target <= arr[high]:
        steps += 1
        if low == high:
            return (low, steps) if arr[low] == target else (-1, steps)
        if arr[high] == arr[low]:
            break
        pos = low + ((target - arr[low]) * (high - low)) // (arr[high] - arr[low])
        if arr[pos] == target:
            return pos, steps
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    return -1, steps


def jump_search(arr, target):
    n = len(arr)
    if n == 0:
        return -1, 0
    jump = int(math.sqrt(n))
    left, right = 0, 0
    steps = 0
    while right < n and arr[right] < target:
        steps += 1
        left = right
        right += jump
    for i in range(left, min(right, n)):
        steps += 1
        if arr[i] == target:
            return i, steps
    return -1, steps