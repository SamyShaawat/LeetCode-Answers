class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        n = len(s)
        for w in words:
            if not s.startswith(w, i):
                return False
            i += len(w)
            if i == n:
                return True
        return False
