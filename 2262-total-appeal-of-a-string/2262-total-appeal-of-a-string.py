class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        curr = 0
        total = 0

        for i, ch in enumerate(s):
            curr += i - last.get(ch, -1)
            last[ch] = i
            total += curr

        return total