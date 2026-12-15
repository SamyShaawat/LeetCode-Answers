class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        w = len(land[0]) + 1
        rows = b"\0".join(map(bytes, land)) + bytes(w + 1)
        x = int.from_bytes(rows, "little")
        corners = (x & ~(x << 8 | x << 8 * w)).to_bytes(len(rows), "little")
        next_corner = corners.find
        row_end = rows.find
        res = []
        i = next_corner(1)
        while i >= 0:
            j = row_end(0, i)
            k = i + w
            while rows[k]:
                k += w
            r, c = divmod(i, w)
            res.append([r, c, k // w - 1, c + j - i - 1])
            i = next_corner(1, j)
        return res
