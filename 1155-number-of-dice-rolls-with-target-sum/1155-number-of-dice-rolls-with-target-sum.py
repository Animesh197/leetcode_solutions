class Solution:
    def numRollsToTarget(self, n: int, k: int, target: int) -> int:
        mod = 10**9 + 7
        dp = [0] * (target + 1)
        dp[0] = 1
        
        for i in range(1, n + 1):
            new_dp = [0] * (target + 1)
            for j in range(1, target + 1):
                for face in range(1, min(k, j) + 1):
                    new_dp[j] = (new_dp[j] + dp[j - face]) % mod
            dp = new_dp
            
        return dp[target]