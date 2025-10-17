def sieve_of_eratosthenes(n: int) -> list:
    if n < 2:
        return []

    primes = []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, n + 1):
        if is_prime[p]:
            primes.append(p)
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False

    return primes


if __name__ == "__main__":
    try:
        n = int(input("Enter a number: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        exit(1)
        
    print(f"Prime numbers: {sieve_of_eratosthenes(n)}")