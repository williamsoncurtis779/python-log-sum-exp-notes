import math

def solve(value):
    return (lambda m: m + math.log(math.fsum(math.exp(x-m) for x in value)))(max(value))
