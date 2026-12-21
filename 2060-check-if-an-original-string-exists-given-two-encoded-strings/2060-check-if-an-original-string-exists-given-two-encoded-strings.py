class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        r1 = [None] * (n1 + 1)
        for i in range(n1):
            if s1[i] <= '9':
                lst = []; v = 0; k = i
                while k < n1 and s1[k] <= '9':
                    v = v * 10 + ord(s1[k]) - 48; k += 1; lst.append((k, v))
                r1[i] = lst
        r2 = [None] * (n2 + 1)
        for j in range(n2):
            if s2[j] <= '9':
                lst = []; v = 0; k = j
                while k < n2 and s2[k] <= '9':
                    v = v * 10 + ord(s2[k]) - 48; k += 1; lst.append((k, v))
                r2[j] = lst
        dp = [[set() for _ in range(n2 + 1)] for _ in range(n1 + 1)]
        dp[0][0].add(0)
        for i in range(n1 + 1):
            row = dp[i]
            R1 = r1[i]
            c1 = s1[i] if i < n1 else ''
            nxt = dp[i + 1] if i < n1 else None
            for j in range(n2 + 1):
                S = row[j]
                if not S:
                    continue
                if R1:
                    for k, v in R1:
                        dp[k][j].update([d + v for d in S])
                    continue
                R2 = r2[j]
                if R2:
                    for k, v in R2:
                        row[k].update([d - v for d in S])
                    continue
                c2 = s2[j] if j < n2 else ''
                for d in S:
                    if d == 0:
                        if c1:
                            if c1 == c2:
                                nxt[j + 1].add(0)
                        elif not c2:
                            return True
                    elif d > 0:
                        if c2:
                            row[j + 1].add(d - 1)
                    elif c1:
                        nxt[j].add(d + 1)
        return False
