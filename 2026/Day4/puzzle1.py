def main():
    input = "input.txt"
    with open(input, 'r') as file:
        barcode: list[str] = []

        min_instructions = 0
        for line in file:
            barcode = list(line.strip())
            min_instructions += get_min_instructions(barcode)
        print(min_instructions)

def get_min_instructions(barcode: list[str])-> int:
    for k in range(1, len(barcode) + 1):
        valid: bool = True

        for i in range(len(barcode)):
            for j in range(i + 1, len(barcode)):
                if i % k == j % k: # same slot in pattern
                    if (barcode[i] != '?' and #if ? then it cannot be incorrect
                        barcode[j] != '?' and
                        barcode[i] != barcode[j]): # same slot in pattern != same char => incorrect
                        valid = False
                        break

            if not valid:
                break

        if valid:
            print(f"{barcode} => {k}")
            return k

    return len(barcode)

    
    


def get_occurences(barcode: list[str])-> dict[str, int]:
    seen_chars: dict[str, int] = dict()
        
    for char in barcode:
        if not char in seen_chars:
            seen_chars.update({char: 1})
        else:
            seen_chars[char] += 1
        
    return seen_chars





if __name__ == "__main__":
    assert get_min_instructions(list("rgbrgbrgb")) == 3
    assert get_min_instructions(list("?rv")) == 2
    assert get_min_instructions(list("o??v???y")) == 5

    main()



    