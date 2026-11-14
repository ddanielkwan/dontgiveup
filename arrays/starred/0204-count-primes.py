# Given an integer n, return the number of prime numbers that are strictly less than n.

 

# Example 1:

# Input: n = 10
# Output: 4
# Explanation: There are 4 prime numbers less than 10, they are 2, 3, 5, 7.
# Example 2:

# Input: n = 0
# Output: 0
# Example 3:

# Input: n = 1
# Output: 0
 

class Solution:
    def countPrimes(self, n: int) -> int:
        primes = [True] * n

        if n <= 1:
            return 0

        primes[0] = primes[1] = False
        count = 0
        # nstead of checking each number individually for primality, we:

        # Assume every number is prime.
        # Start with the first prime (2).
        # Mark all multiples of 2 as non-prime.
        # Move to the next unmarked number (3).
        # Mark all multiples of 3 as non-prime.
        # Repeat.
        for x in range(2, n):
            if primes[x]:
                count += 1

                i = 2 * x
                while i < n:
                    primes[i] = False
                    i += x

        return count