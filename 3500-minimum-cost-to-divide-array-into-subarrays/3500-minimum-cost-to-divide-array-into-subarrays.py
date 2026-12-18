class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        total = k * sum(cost)
        C = [0]          # slopes: prefix cost of each cut on the hull
        B = [0]          # intercepts: dp - k * prefix cost
        S = [-1]         # first x where this line becomes the best
        p = x = c = best = 0
        for a, w in zip(nums, cost):
            x += a
            # move to the best cut for x (x only grows)
            while p + 1 < len(S) and S[p + 1] <= x:
                p += 1
            c += w
            best = x * (c - C[p]) + B[p] + total
            b = best - k * c
            # add the cut after this element, dropping useless lines
            t = -((B[-1] - b) // (c - C[-1]))
            while t <= S[-1]:
                C.pop(); B.pop(); S.pop()
                t = -((B[-1] - b) // (c - C[-1]))
            C.append(c); B.append(b); S.append(t)
            if p >= len(S):
                p = len(S) - 1
        return best
