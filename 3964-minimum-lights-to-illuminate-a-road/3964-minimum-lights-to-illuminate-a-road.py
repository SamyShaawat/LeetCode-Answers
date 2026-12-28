class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        starts = []
        ends = []
        reach = 0          # first position not lit from the left
        last = -n - 1      # end of the latest dark gap
        for i, v in enumerate(lights):
            if v:
                l = i - v
                if l > reach:
                    starts.append(reach)
                    ends.append(l)
                    last = l
                elif l < last:
                    while starts and starts[-1] >= l:
                        starts.pop()
                        ends.pop()
                    if ends:
                        if ends[-1] > l:
                            ends[-1] = l
                        last = ends[-1]
                    else:
                        last = -n - 1
                if i + v >= reach:
                    reach = i + v + 1
        if reach < n:
            starts.append(reach)
            ends.append(n)
        ans = done = 0
        for s, e in zip(starts, ends):
            if s < done:
                s = done
            if s < e:
                k = (e - s + 2) // 3
                ans += k
                done = s + 3 * k
        return ans
