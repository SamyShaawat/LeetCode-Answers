class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = max(nums)
        b = min(nums)
        if a < -b:
            a = b
        nums.remove(a)
        return abs(a) * max(max(nums), -min(nums)) * 100000
