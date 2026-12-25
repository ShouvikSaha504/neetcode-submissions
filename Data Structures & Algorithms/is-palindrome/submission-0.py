class Solution:
    def isPalindrome(self, s: str) -> bool:
        lst = [i for i in  s if i.isalnum()]
        word1="".join(lst).lower()
        word2 = word1[::-1]

        return word1 == word2
        