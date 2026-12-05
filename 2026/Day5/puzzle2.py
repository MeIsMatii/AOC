# [A] => Appends 'A' [digit] to the value e.g. 0 (initial) [3] => 3
# [*A] =>  multiplies given value by A
# [/A] => divides by A
# [A->B] => Replaces all instances of A with B e.g. 12134 [1->5] => 52534
# [oct] => octal shit?
# [bksp] => removes last digit

import sys
sys.setrecursionlimit(20000) # else RecursionError: maximum recursion depth exceeded

actions = ["", "[/2]", "[*8]" , "[3]" , "[oct]" , "[1->9]" , "[4]" , "[bksp]" , "[0->9]" , "[*6]"] # hardcoded :3


def main() :
    found_nums: set[int] = {0}
    rec_check_sequence(0, found_nums)
    print(len(found_nums))
    print(max(found_nums))
    

    print(found_nums)

    sum = 0
    for num in found_nums:
        sum += num
    
    print(sum)

def rec_check_sequence(num: int,found_nums: set[int]): #returns nothing bc it should modify found_nums
    for action in actions:
        new_num = process_action(action, num)
        if new_num not in found_nums and new_num < 10000:
            found_nums.add(new_num)
            rec_check_sequence(new_num, found_nums)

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
    main()