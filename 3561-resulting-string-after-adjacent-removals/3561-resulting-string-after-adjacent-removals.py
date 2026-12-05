class Solution:
    def resultingString(self, s: str) -> str:
        a = 'abcdefghijklmnopqrstuvwxyz'
        bad = {x + y for x, y in zip(a, a[1:] + 'a')}
        bad |= {y + x for x in bad for y in ()} | {p[::-1] for p in bad}
        st = []
        push = st.append
        pop = st.pop
        top = ''
        for c in s:
            if top + c in bad:
                pop()
                top = st[-1] if st else ''
            else:
                push(c)
                top = c
        return ''.join(st)
