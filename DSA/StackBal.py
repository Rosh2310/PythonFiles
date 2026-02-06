def is_balanced(expr):  
    # Initialize an empty stack to keep track of opening brackets hhhhhh
    stack = []

    # Loop through each character in the expression
    for char in expr:
        # If the character is an opening bracket, push it onto the stack
        if char in "([{":
            stack.append(char)
        
        # If the character is a closing bracket
        elif char in ")]}":
            # If the stack is empty, there’s no opening bracket to match → unbalanced
            if not stack:
                return False

            # Pop the top element from the stack (last unmatched opening bracket)
            top = stack.pop()

            # Check if the popped opening bracket and the current closing bracket match
            if (top == '(' and char != ')') or \
               (top == '[' and char != ']') or \
               (top == '{' and char != '}'):
                # If they don't match, it's unbalanced
                return False

    # After processing all characters:
    # If the stack is empty → all brackets were matched correctly → balanced
    # If the stack is not empty → there are unmatched opening brackets → unbalanced
    return not stack  # equivalent to (len(stack) == 0)

# Test cases:
print(is_balanced("{[()]}"))   #  Balanced → True
print(is_balanced("{[(])}"))   #  Not balanced → False
