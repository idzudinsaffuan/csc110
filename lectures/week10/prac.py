import math
def euclidean_gcd(a: int, b : int) -> int:
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    return x

def extended_euclidean_gcd(a: int, b: int) -> tuple[int, int, int]:
    x, y = a, b
    px, qx = 1, 0
    py, qy = 0, 1
    while y != 0:
        q, r = divmod(x, y)
        x, y = y, r
        px, qx, py, qy = py, qy, px - q*py, qx - q*qy
    return (x, px, qx)
