def min_max():
    nums = eval(input('Enter an array of integers'))
    if len(nums) == 0:
        print('array empty')
        return None
    current_min = nums[0]
    current_max = nums[0]

    for n in nums:
        if current_min > n:
            current_min = n
        if current_max < n:
            current_max = n
    print([current_min, current_max])
    return [current_min, current_max]


min_max()
