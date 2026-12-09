class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        m = {}
        for a, b in mappings:
            m[a] = m.get(a, a) + b
        return re.search(''.join('[' + m.get(c, c) + ']' for c in sub), s) is not None
