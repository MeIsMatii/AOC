# [A] => Appends 'A' [digit] to the value e.g. 0 (initial) [3] => 3
# [*A] =>  multiplies given value by A
# [/A] => divides by A
# [A->B] => Replaces all instances of A with B e.g. 12134 [1->5] => 52534
# [oct] => octal shit?
# [bksp] => removes last digit



actions = ["[A]", "[*A]", "[/A]", "[A->B]", "[oct]", "[bksp]"]

def process_action(action: str, num: int)-> int:
    if action == "[bksp]":
        return int(str(num)[:-1] or "0")
    
    if action == "[oct]":
        return int(oct(num)[2:])
    
    if "*" in action:
        return num * int(action[2:-1])

    if "/" in action:
        return num // int(action[2:-1])
    
    if "->" in action:
        old, new = action[1:-1].split("->")
        return int(str(num).replace(old, new))

    digit = action[1:-1]

    if num == 0:
        return int(digit)
    
    return int(str(digit + digit))


print(process_action("[3]", 0))