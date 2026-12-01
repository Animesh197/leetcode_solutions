class Solution:
    def rotatedDigits(self, n: int) -> int:
        ans = 0

        for i in range(1, n + 1):
            s = str(i)

            if any(ch in '347' for ch in s):
                continue

            if any(ch in '2569' for ch in s):
                ans += 1

        return ans