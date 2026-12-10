class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        m = {}
        g = m.get
        for a, b in reversed(operations):
            m[a] = g(b, b)
        return [g(x, x) for x in nums]
