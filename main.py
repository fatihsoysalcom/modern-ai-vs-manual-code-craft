import time

# The Craft Era: Hand-crafted, memory-conscious, optimized algorithm
def craft_fibonacci(n):
    """Calculates Fibonacci iteratively with O(1) space, respecting hardware limits."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# The Modern Era: Heavy wrapper / brute-force abstraction leveraging unlimited cloud/AI resources
def modern_bloated_fibonacci(n):
    """Generates a massive recursive tree, mimicking modern framework overhead."""
    import functools
    
    @functools.lru_cache(maxsize=None)
    def recursive_helper(x):
        if x < 2:
            return x
        return recursive_helper(x-1) + recursive_helper(x-2)
        
    return recursive_helper(n)

def benchmark():
    n = 30
    
    # Benchmarking the Craft approach
    start = time.perf_counter()
    res_craft = craft_fibonacci(n)
    duration_craft = time.perf_counter() - start
    
    # Benchmarking the Modern bloated approach
    start = time.perf_counter()
    res_modern = modern_bloated_fibonacci(n)
    duration_modern = time.perf_counter() - start
    
    print(f"--- Software Craftsmanship vs Modern Engineering Benchmark (n={n}) ---")
    print(f"Craft Result: {res_craft} | Time: {duration_craft:.8f} seconds (Low overhead, optimal memory)")
    print(f"Modern Result: {res_modern} | Time: {duration_modern:.8f} seconds (Heavy caching/abstraction)")

if __name__ == "__main__":
    benchmark()
