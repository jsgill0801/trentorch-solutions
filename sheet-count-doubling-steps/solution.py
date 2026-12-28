def count_doubling_steps(n: int) -> int:
    """
    n: int

    Returns int: how many times the loop body runs.
    """
    num=1
    count=0
    while num<n:
        num=num*2
        count=count+1
    return count
        
    pass
