class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        s = len(grid[0])
        g = int(b'\0'.join(map(bytes, grid)).translate(b'01' + bytes(254)), 2)
        ans = 0
        p = g
        while p:
            p = (p & p >> 1 & p >> 2) >> s & g
            ans += p.bit_count()
        p = g
        while p:
            p = (p & p << 1 & p << 2) << s & g
            ans += p.bit_count()
        return ans
