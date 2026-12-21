class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def dfs(i, j, d):
            if i == n and j == m:
                return d == 0

            if i < n and s1[i].isdigit():
                k = i
                v = 0
                while k < n and s1[k].isdigit():
                    v = v * 10 + int(s1[k])
                    if dfs(k + 1, j, d + v):
                        return True
                    k += 1
                return False

            if j < m and s2[j].isdigit():
                k = j
                v = 0
                while k < m and s2[k].isdigit():
                    v = v * 10 + int(s2[k])
                    if dfs(i, k + 1, d - v):
                        return True
                    k += 1
                return False

            if d == 0:
                return i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)
            if d > 0:
                return j < m and dfs(i, j + 1, d - 1)
            return i < n and dfs(i + 1, j, d + 1)

        return dfs(0, 0, 0)