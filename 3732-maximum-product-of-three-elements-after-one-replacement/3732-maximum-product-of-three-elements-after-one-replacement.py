class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        hi = max(nums)
        lo = -min(nums)
        if hi >= lo:
            nums.remove(hi)
            return hi * max(lo, max(nums)) * 100000
        nums.remove(-lo)
        return lo * max(hi, -min(nums)) * 100000
