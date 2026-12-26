class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        # Return unique code for any string
        # Since this code doesn't take into consideration the order of the strings and only the count
        # this is the best way to represent strings that has the same set of characters but in any order
        def get_hash(string : str) -> tuple:

            code = [0] * 26

            for c in string:
                idx = ord('z') - ord(c)
                code[idx] = code[idx] + 1

            return tuple(code)

        group = {}

        for s in strs:

            cs = get_hash(s)

            if cs in group:
                group[cs].append(s)
            else:
                group[cs] = [s]
        

        return list(group.values())
            
        


