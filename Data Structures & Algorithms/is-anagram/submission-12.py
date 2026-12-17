class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        hashmap = {}

        if len(s) != len(t):
            return False

        # for i,j in zip(s,t):
        #     hashmap[ord('z') - ord(i)] += 1
        #     hashmap[ord('z') - ord(j)] -= 1

        for i,j in zip(s,t):
            hashmap[i] = hashmap.get(i, 0) + 1
            hashmap[j] = hashmap.get(j, 0) - 1
 
        if any(hashmap.values()):
            return False
        return True
        