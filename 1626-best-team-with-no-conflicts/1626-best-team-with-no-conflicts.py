class Solution:
    def bestTeamScore(self, scores: list[int], ages: list[int]) -> int:
        p = sorted(zip(ages, scores))
        n = len(p)
        dp = [s for _, s in p]
        for i in range(n):
            for j in range(i):
                if p[j][1] <= p[i][1]:
                    dp[i] = max(dp[i], dp[j] + p[i][1])
        return max(dp)