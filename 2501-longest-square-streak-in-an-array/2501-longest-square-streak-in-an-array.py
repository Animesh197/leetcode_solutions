class Solution:
    def longestSquareStreak(self, nums: list[int]) -> int:
        s = set(nums)
        ans = -1
        for x in s:
            curr = x
            streak = 1
            while curr * curr in s:
                curr *= curr
                streak += 1
            if streak >= 2:
                ans = max(ans, streak)
        return ans