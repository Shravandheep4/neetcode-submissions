class Solution:
    def isPalindrome(self, s: str) -> bool:

        s_ = ""
        for i in s:
            if i.isalnum():
                s_ = s_ + i.lower()
    
        l, r = 0, len(s_) - 1

        print(s_)

        while l <= r :

            if s_[l] != s_[r]:
                return False

            l+=1
            r-=1

        return True
