class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_contrib(is_max: bool) -> int:
            n = len(nums)
            st = []
            total = 0
            for i in range(n + 1):
                while st and (
                    i == n
                    or (nums[st[-1]] <= nums[i] if is_max else nums[st[-1]] >= nums[i])
                ):
                    mid = st.pop()
                    left = st[-1] if st else -1
                    total += nums[mid] * (mid - left) * (i - mid)
                st.append(i)
            return total

        return sum_contrib(True) - sum_contrib(False)