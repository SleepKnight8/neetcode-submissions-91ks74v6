from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        self.s = s
        self.t = t

        return Counter(s) == Counter(t)
