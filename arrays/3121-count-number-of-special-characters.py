
# You are given a string word. A letter c is called special if it appears both in
#  lowercase and uppercase in word, and every lowercase occurrence of 
# c appears before the first uppercase occurrence of c.

# Return the number of special letters in word.

 

# Example 1:

# Input: word = "aaAbcBC"

# Output: 3

# Explanation:

# The special characters are 'a', 'b', and 'c'.

# Example 2:

# Input: word = "abc"

# Output: 0

# Explanation:

# There are no special characters in word.

class Solution:
    def numberOfSpecialChars(self, word: str) -> int:

        last_lower = {}
        first_upper = {}
    #we only care about last lower and first upper
    #aaAA
        for i, c in enumerate(word):
            if c.islower():#so we always replace
                last_lower[c] = i
            else:
                lc = c.lower() #keep key consistent

                if lc not in first_upper:
                    first_upper[lc] = i

        ans = 0

        for c in last_lower:
            if c in first_upper and last_lower[c] < first_upper[c]:
                ans += 1

        return ans