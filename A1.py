def longest_alternating_subarray(arr):
    if not arr:
        return 0
    max_len = 1
    current_len = 1
    for i in range(1, len(arr)):
        if (arr[i] % 2) != (arr[i-1] % 2):
            current_len += 1
        else:
            current_len = 1
        max_len = max(max_len, current_len)
    return max_len
arr = [1, 2, 3, 4, 5, 7, 9]
print(longest_alternating_subarray(arr)) 