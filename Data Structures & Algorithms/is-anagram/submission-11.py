class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        hashmap = [0] * 26

        if len(s) != len(t):
            return False

        for i,j in zip(s,t):
            hashmap[ord('z') - ord(i)] += 1
            hashmap[ord('z') - ord(j)] -= 1

        if any(hashmap):
            return False
        return True
        