def max_subarray_sum(nums: list[int]) -> int:
    """
    nums: list[int]

    Returns int: the largest sum of a contiguous, non-empty run of nums.
    """
    best=curr=nums[0]
    for x in nums[1:]:
        curr=max(x, curr+x)
        best=max(best,curr)
    return best
