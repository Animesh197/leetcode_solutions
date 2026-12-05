from bisect import bisect_left

class Solution:
    def findRightInterval(self, intervals):
        n = len(intervals)

        starts = sorted((intervals[i][0], i) for i in range(n))
        start_vals = [x[0] for x in starts]

        ans = []

        for start, end in intervals:
            i = bisect_left(start_vals, end)

            if i == n:
                ans.append(-1)
            else:
                ans.append(starts[i][1])

        return ans