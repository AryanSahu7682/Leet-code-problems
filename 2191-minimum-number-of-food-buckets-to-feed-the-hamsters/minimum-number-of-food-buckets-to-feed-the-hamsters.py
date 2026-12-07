class Solution(object):
    
    def minimumBuckets(self, hamsters):

        n = len(hamsters)
        bucket = 0
        for i in range(n):
            if hamsters[i] == 'H':
                if i > 0 and hamsters[i - 1] == 'B':
                    continue
                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters = hamsters[:i+1] + 'B' + hamsters[i+2:]
                    bucket += 1
                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters = hamsters[:i-1] + 'B' + hamsters[i:]
                    bucket += 1
                else:
                    return -1

        return bucket