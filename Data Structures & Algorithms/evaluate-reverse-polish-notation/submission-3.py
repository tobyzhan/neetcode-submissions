class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        for i in range(len(tokens)):

            if tokens[i] not in "+-*/":
                stack.append(tokens[i])
            
            elif stack and tokens[i] == "+":
                last = int(stack.pop())
                stack.append(int(stack.pop()) + last)
            
            elif stack and tokens[i] == "/":
                last = int(stack.pop())
                stack.append(int(stack.pop()) / last)

            elif stack and tokens[i] == "*":
                last = int(stack.pop())
                stack.append(last * int(stack.pop()))
            
            elif stack and tokens[i] == "-":
                last = int(stack.pop())
                stack.append(int(stack.pop()) - last)
        
        return int(stack[0])