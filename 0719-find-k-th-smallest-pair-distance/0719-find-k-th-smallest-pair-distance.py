class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        nums.sort()

        n = len(nums)
        left = 0
        right = nums[-1] - nums[0]

        def count(mid):
            ans = 0
            i = 0

            for j in range(n):
                while nums[j] - nums[i] > mid:
                    i += 1

                ans += j - i

            return ans

        while left < right:
            mid = (left + right) // 2

            if count(mid) >= k:
                right = mid
            else:
                left = mid + 1

        return left