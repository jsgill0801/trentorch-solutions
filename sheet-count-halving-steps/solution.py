def count_halving_steps(n: int) -> int:
    """
    n: int

    Returns int: how many times the loop body runs.
    """
    count = 0
    while n > 1:
        n //= 2
        count += 1
    return count
    pass
