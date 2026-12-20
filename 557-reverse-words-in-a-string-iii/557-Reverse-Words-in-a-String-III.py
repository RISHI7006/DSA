class Solution:
    def reverseWords(self, s: str) -> str:
        ans = ""
        sb = ""

        for ch in s:
            if ch != ' ':
                sb += ch
            else:
                ans += sb[::-1]
                ans += " "
                sb = ""

        ans += sb[::-1]

        return ans