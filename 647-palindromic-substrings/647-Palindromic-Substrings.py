class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        n = len(s)

        def expand(left, right):
            c = 0

            while left >= 0 and right < n and s[left] == s[right]:
                c += 1
                left -= 1
                right += 1

            return c

        for i in range(n):
            count += expand(i, i)       # Odd length
            count += expand(i, i + 1)   # Even length

        return count


        