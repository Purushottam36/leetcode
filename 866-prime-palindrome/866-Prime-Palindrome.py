class Solution:
    def primePalindrome(self, n: int) -> int:
        def is_prime(num: int) -> bool:
            if num < 2:
                return False
            if num % 2 == 0:
                return num == 2
            for d in range(3, int(num**0.5) + 1, 2):
                if num % d == 0:
                    return False
            return True

        # 11 is the only even-length prime palindrome
        if 8 <= n <= 11:
            return 11

        # Generate odd-length palindromes from roots
        for root in range(1, 100000):
            s = str(root)
            palindrome = int(s + s[-2::-1])
            if palindrome >= n and is_prime(palindrome):
                return palindrome