def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Collect all 2-digit primes
two_digit_primes = [num for num in range(10, 100) if is_prime(num)]

print("All 2-digit prime numbers are:")
print(two_digit_primes)
