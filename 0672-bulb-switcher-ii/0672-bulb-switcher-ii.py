class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if not presses:
            return 1
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        if presses == 1:
            return 4
        return 7 if presses == 2 else 8
