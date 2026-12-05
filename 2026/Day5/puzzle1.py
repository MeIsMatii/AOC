# [A] => Appends 'A' [digit] to the value e.g. 0 (initial) [3] => 3
# [*A] =>  multiplies given value by A
# [/A] => divides by A
# [A->B] => Replaces all instances of A with B e.g. 12134 [1->5] => 52534
# [oct] => octal shit?
# [bksp] => removes last digit

actions = ["", "[/2]", "[*8]" , "[3]" , "[oct]" , "[1->9]" , "[4]" , "[bksp]" , "[0->9]" , "[*6]"]


def main() :
    found_nums: list[int] = []
    for action1 in range(len(actions)):
        for action2 in range(len(actions)):
            for action3 in range(len(actions)):
                num: int = process_sequence([
                    actions[action1],
                    actions[action2],
                    actions[action3]
                ])

                if num not in found_nums:
                    found_nums.append(num)
    found_nums.sort()
    print(found_nums)

    sum = 0
    for num in found_nums:
        sum += num
    
    print(sum)

def process_sequence(action_sequence: list[str])-> int:
    num = 0
    for action in action_sequence:
        num = process_action(action, num)
    
    return num

def process_action(action: str, num: int)-> int:
    if action == "":
        return num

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

    digit = action[1: -1]
    #print(f"action={action}, num={num}, digit={digit}")

    if num == 0:
        return int(digit)
    
    return int(str(num) + digit)


if __name__ == "__main__":
    assert process_sequence([]) == 0
    assert process_sequence(["[9]", "[oct]", "[bksp]"]) == 1
    assert process_sequence(["[9]", "[9]", "[9]"]) == 999
    main()