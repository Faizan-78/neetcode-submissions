class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        seen = {')': '(', '}':'{', ']':'['}
        for ch in s:

            if ch in "({[":
                st.append(ch)
            else:
                if not st:
                  return False
                elif st[-1] == seen[ch]:
                  st.pop()
                else:
                  return False
        return not st