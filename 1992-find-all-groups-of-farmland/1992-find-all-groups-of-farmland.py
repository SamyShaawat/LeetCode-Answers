class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m = len(land)
        w = len(land[0]) + 1
        h = m + 1
        rows = b"\0".join(map(bytes, land)) + b"\0"
        cols = b"\0".join(map(bytes, zip(*land))) + b"\0"
        x = int.from_bytes(rows, "little")
        corners = (x & ~(x << 8 | x << 8 * w)).to_bytes(len(rows), "little")
        next_corner = corners.find
        row_end = rows.find
        col_end = cols.find
        res = []
        i = next_corner(1)
        while i >= 0:
            r, c = divmod(i, w)
            j = row_end(0, i)
            k = c * h
            res.append([r, c, col_end(0, k + r) - k - 1, j - r * w - 1])
            i = next_corner(1, j)
        return res
