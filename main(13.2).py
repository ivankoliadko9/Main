arr = [1, 2, 2, 2, 3, 4, 4, 5, 6]
target = 2


def lower_bound(arr, target):
    left = 0
    right = len(arr)

    while left < right:
        mid = (left + right) // 2

        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left


def upper_bound(arr, target):
    left = 0
    right = len(arr)

    while left < right:
        mid = (left + right) // 2

        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid

    return left


count = upper_bound(arr, target) - lower_bound(arr, target)

print(arr)
print(target)
print(count)
