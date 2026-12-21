class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
    
        st = []
        for num in tokens:
            if num not in "+*-/":
                st.append(int(num))
            else:
                a = st.pop()
                b = st.pop()

                if num == '+':
                    result = int(b+a)
                elif num == '-':
                    result = int(b-a)
                elif num == '*':
                    result = int(b*a)
                elif num == '/':
                    result = int(b/a)
                st.append(result)
        return st[-1]