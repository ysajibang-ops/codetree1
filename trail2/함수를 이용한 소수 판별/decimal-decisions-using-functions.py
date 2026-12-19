a, b = map(int, input().split())


def is_prime(n):
    if n < 2:
        return False
    for j in range(2, int(n**0.5) + 1):
        if n % j == 0:
            return False
    return True


def sum_primes(a, b):
    total = 0
    for i in range(a, b + 1):
        if is_prime(i):
            total += i
    return total


print(sum_primes(a, b))