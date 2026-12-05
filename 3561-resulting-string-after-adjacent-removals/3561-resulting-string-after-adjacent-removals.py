class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        push = st.append
        pop = st.pop
        for c in s:
            if st:
                d = ord(st[-1]) - ord(c)
                if d == 1 or d == -1 or d == 25 or d == -25:
                    pop()
                    continue
            push(c)
        return ''.join(st)
