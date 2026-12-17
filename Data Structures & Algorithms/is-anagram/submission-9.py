class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        hashmap = [0] * 26

        for i in s:
            hashmap[ord('z') - ord(i)] += 1

        for i in t:
            hashmap[ord('z') - ord(i)] -= 1

        if any(hashmap):
            return False
        return True
        