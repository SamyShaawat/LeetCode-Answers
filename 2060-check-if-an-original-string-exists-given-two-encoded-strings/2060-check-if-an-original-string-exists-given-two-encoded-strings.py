class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        r1 = [None] * (n1 + 1); L1 = [0] * (n1 + 1); lo1 = [0] * (n1 + 1); hi1 = [0] * (n1 + 1)
        for i in range(n1 - 1, -1, -1):
            if s1[i] <= '9':
                lst = []; v = 0; k = i; h = 0
                while k < n1 and s1[k] <= '9':
                    v = v * 10 + ord(s1[k]) - 48; k += 1; lst.append((k, v))
                    if v + hi1[k] > h: h = v + hi1[k]
                r1[i] = lst; lo1[i] = ord(s1[i]) - 48 + lo1[i + 1]; hi1[i] = h
            else:
                L1[i] = L1[i + 1] + 1; lo1[i] = lo1[i + 1] + 1; hi1[i] = hi1[i + 1] + 1
        r2 = [None] * (n2 + 1); L2 = [0] * (n2 + 1); lo2 = [0] * (n2 + 1); hi2 = [0] * (n2 + 1)
        for j in range(n2 - 1, -1, -1):
            if s2[j] <= '9':
                lst = []; v = 0; k = j; h = 0
                while k < n2 and s2[k] <= '9':
                    v = v * 10 + ord(s2[k]) - 48; k += 1; lst.append((k, v))
                    if v + hi2[k] > h: h = v + hi2[k]
                r2[j] = lst; lo2[j] = ord(s2[j]) - 48 + lo2[j + 1]; hi2[j] = h
            else:
                L2[j] = L2[j + 1] + 1; lo2[j] = lo2[j + 1] + 1; hi2[j] = hi2[j + 1] + 1
        seen = set(); add = seen.add
        stack = [(0, 0, 0)]; push = stack.append; pop = stack.pop
        while stack:
            st = pop()
            if st in seen:
                continue
            add(st)
            i, j, d = st
            if d < lo2[j] - hi1[i] or d > hi2[j] - lo1[i]:
                continue
            R = r1[i]
            if R:
                for k, v in R:
                    push((k, j, d + v))
                continue
            R = r2[j]
            if R:
                for k, v in R:
                    push((i, k, d - v))
                continue
            if d > 0:
                l2 = L2[j]
                if l2:
                    m = d if d < l2 else l2
                    push((i, j + m, d - m))
            elif d < 0:
                l1 = L1[i]
                if l1:
                    m = -d if -d < l1 else l1
                    push((i + m, j, d + m))
            elif i < n1:
                if j < n2 and s1[i] == s2[j]:
                    push((i + 1, j + 1, 0))
            elif j == n2:
                return True
        return False
