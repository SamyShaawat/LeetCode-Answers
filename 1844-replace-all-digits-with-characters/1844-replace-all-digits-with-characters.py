class Solution:
    def replaceDigits(self, s: str) -> str:
        b = bytearray(s, 'ascii')
        for i in range(1, len(b), 2):
            b[i] += b[i - 1] - 48
        return b.decode()