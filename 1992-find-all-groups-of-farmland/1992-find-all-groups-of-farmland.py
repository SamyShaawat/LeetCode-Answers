class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        n = len(land[0])
        prev = bytes(n)
        rows = [*map(bytes, land), prev]
        res = []
        add = res.append
        for r in range(len(land)):
            cur = rows[r]
            if cur == prev:
                continue
            find = cur.find
            i = find(1)
            while i >= 0:
                j = find(0, i)
                if j < 0:
                    j = n
                if not prev[i]:
                    k = r + 1
                    while rows[k][i]:
                        k += 1
                    add([r, i, k - 1, j - 1])
                i = find(1, j)
            prev = cur
        return res
