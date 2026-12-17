class Solution:
    def maxCompatibilitySum(self, students: list[list[int]], mentors: list[list[int]]) -> int:

        m, n = len(students), len(students[0])
        s = [[sum(students[i][k] == mentors[j][k] for k in range(n)) for j in range(m)] for i in range(m)]
        dp = [0] * (1 << m)

        for mask in range(1 << m):
            i = mask.bit_count()
            if i == m:
                continue
            for j in range(m):
                if not (mask & (1 << j)):
                    nm = mask | (1 << j)
                    dp[nm] = max(dp[nm], dp[mask] + s[i][j])
                    
        return dp[-1]