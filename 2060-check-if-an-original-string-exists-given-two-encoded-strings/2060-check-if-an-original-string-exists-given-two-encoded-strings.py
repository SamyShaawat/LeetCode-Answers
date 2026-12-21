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
        tot2 = 0
        for j in range(n2):
            if s2[j] <= '9':
                lst = []; v = 0; k = j
                while k < n2 and s2[k] <= '9':
                    v = v * 10 + ord(s2[k]) - 48; k += 1; lst.append((k, v))
                r2[j] = lst
                if j == 0 or s2[j - 1] > '9':
                    tot2 += v
        # quick DFS with a small budget: finds most 'true' answers early
        seen = set(); add = seen.add
        stack = [(0, 0, 0)]; push = stack.append; pop = stack.pop
        budget = 300
        while stack and budget:
            st = pop()
            if st in seen:
                continue
            add(st); budget -= 1
            i, j, d = st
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
                if j < n2:
                    push((i, j + 1, d - 1))
            elif d < 0:
                if i < n1:
                    push((i + 1, j, d + 1))
            elif i < n1:
                if j < n2 and s1[i] == s2[j]:
                    push((i + 1, j + 1, 0))
            elif j == n2:
                return True
        if not stack:
            return False
        off = tot2 + n2 + 1          # bit index = d + off, keeps every reachable d >= 0
        Z = 1 << off
        NEG = Z - 1
        POS = -(Z << 1)              # all bits above off
        dp = [[0] * (n2 + 1) for _ in range(n1 + 1)]
        dp[0][0] = Z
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
                        dp[k][j] |= S << v
                    continue
                R2 = r2[j]
                if R2:
                    for k, v in R2:
                        row[k] |= S >> v
                    continue
                if j < n2:
                    c2 = s2[j]
                    p = S & POS
                    if p:
                        row[j + 1] |= p >> 1
                    if c1 == c2 and S & Z:
                        nxt[j + 1] |= Z
                elif not c1:
                    return S & Z != 0
                if c1:
                    q = S & NEG
                    if q:
                        nxt[j] |= q << 1
        return False
