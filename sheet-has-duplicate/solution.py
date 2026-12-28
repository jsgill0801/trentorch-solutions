def has_duplicate(nums: list[int]) -> bool:
    """
    nums: list[int]

    Returns bool: True if any value appears at least twice.
    """
    seen=set()
    for i in range(0,len(nums)):
        if(nums[i] in seen):
            return True
        else:
            seen.add(nums[i])
    return False
