"""
Task 1: Caching Fibonacci
"""

def caching_fibonacci():
    """
    Creates a Fibonacci function with internal caching using a closure.
    """
    cache = { 0: 0, 1: 1 }

    def fibonacci(n: int) -> int:
        """
        Compute the n-th Fibonacci number using recursion with memoization.
        
        :param n (int): The index of the Fibonacci number to compute.
        :return: int: The n-th Fibonacci number.
        """
        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci

def main() -> None:
    fib = caching_fibonacci()

    print(fib(10))
    print(fib(15))

if __name__ == "__main__":
    main()
