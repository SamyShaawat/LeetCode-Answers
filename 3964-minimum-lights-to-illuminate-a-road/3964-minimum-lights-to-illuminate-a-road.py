import numpy as np

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        if n < 600:
            starts = []
            ends = []
            reach = 0
            for i, v in enumerate(lights):
                if v:
                    l = i - v
                    if l > reach:
                        starts.append(reach)
                        ends.append(l)
                    elif starts and l < ends[-1]:
                        while starts and starts[-1] >= l:
                            starts.pop()
                            ends.pop()
                        if ends and ends[-1] > l:
                            ends[-1] = l
                    if i + v >= reach:
                        reach = i + v + 1
            ans = (n - reach + 2) // 3 if reach < n else 0
            for s, e in zip(starts, ends):
                ans += (e - s + 2) // 3
            return ans
        a = np.array(lights, dtype=np.int32)
        pos = np.flatnonzero(a)
        if not pos.size:
            return (n + 2) // 3
        v = a[pos]
        # first dark cell after each bulb, next lit cell before the following bulb
        right = np.maximum.accumulate(pos + v) + 1
        left = np.minimum.accumulate((pos - v)[::-1])[::-1]
        gaps = left[1:] - right[:-1]
        ans = int(((gaps[gaps > 0] + 2) // 3).sum())
        if left[0] > 0:
            ans += (int(left[0]) + 2) // 3
        if right[-1] < n:
            ans += (n - int(right[-1]) + 2) // 3
        return ans
