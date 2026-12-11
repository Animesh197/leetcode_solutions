class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        
        p = [-1] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            p[i + 1] = j
            j += 1
            
        if p[n] != -1:
            return True
            
        sf = [m] * (n + 1)
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            sf[i] = j
            j -= 1
            
        for i in range(n):
            l = p[i]
            r = sf[i + 1]
            if i > 0 and l == -1:
                continue
            if i < n - 1 and r == m:
                continue
            if r - l > 1:
                return True
                
        return False