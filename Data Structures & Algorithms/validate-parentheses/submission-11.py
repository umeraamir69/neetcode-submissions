class Solution:
    def isValid(self, s: str) -> bool:
        data = {"(" : ")" , "{" : "}" , "[": "]"}
        stack = []



        for i in s:
            if i in data.keys():
                stack.append(i)
            elif i in data.values():
                if stack and data[stack[-1]] == i :
                    stack.pop()
                else:
                    return False
        
        if len(stack) == 0:
            return True
        
        return False

                