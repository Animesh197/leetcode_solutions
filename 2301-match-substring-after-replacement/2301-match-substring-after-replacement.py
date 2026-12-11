class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = {(a, b) for a, b in mappings}
        
        m = len(sub)
        for i in range(len(s) - m + 1):
            ok = True
            for j in range(m):
                if sub[j] != s[i + j] and (sub[j], s[i + j]) not in allowed:
                    ok = False
                    break
            if ok:
                return True
                
        return False