class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if 'HHH' in hamsters or hamsters[:2] == 'HH' or hamsters[-2:] == 'HH' or hamsters == 'H':
            return -1
        return hamsters.count('H') - hamsters.count('H.H')
