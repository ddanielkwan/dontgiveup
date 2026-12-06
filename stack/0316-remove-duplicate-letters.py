#     Given a string s, remove duplicate letters so that every letter
#  appears once and only once. You must make sure your result is the smallest 
# in lexicographical order among all possible results.

 

# Example 1:

# Input: s = "bcabc"
# Output: "abc"
# Example 2:

# Input: s = "cbacdcbc"
# Output: "acdb"
 

class Solution:
    def removeDuplicateLetters(self, s: str) -> str:

        freq = Counter(s)

        stack = [] #monotonic stack

        #b:2 
        #c: 2 
        #a : 1
        #e.g bcabc

        # stack[] = [a]
        #seen = [a] 
        seen = set()

        #ive seen b now
        #ive seen c now
        #ive seen a now

        #stack at this point is 
        #b,c,a
        #seen is
        #b,c,a
        #freq is b:1 c :1 a : 0

        for ch in s:
            #b c, a

            freq[ch] -= 1

            # already included
            if ch in seen:
                continue

            # maintain lexicographically smallest stack
            # the idea here , use stack to remove larger if my curren char is smaller only if the last eelement in stack freq > 0 so it will likely appear again
            while (
                stack
                and ch < stack[-1]
                and freq[stack[-1]] > 0
            ):
                seen.remove(stack.pop())

            stack.append(ch)
            seen.add(ch)

        return "".join(stack)