from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())
        d = len(counts) - k
        return sum(counts[:d]) if d > 0 else 0