chars = ['r', 'o', 'y', 'g', 'b', 'v']

def add_next_char(candidates, next_char):
    options = [chars if next_char == '?' else [next_char]]
    return [s + o for s in candidates for o in options]

def check_candidates(candidates, code):
    for candidate in candidates:
        repeats_needed = (len(code) // len(candidate)) + 1
        repeated = (candidate * repeats_needed)[:len(code)]

        if match_instruction_code(repeated, code):
            return True
    return False

def match_instruction_code(instruction, code):
    for i in range(len(code)):
        if code[i] == '?':
            continue
        elif code[i] == instruction[i]:
            continue
        else:
            return False
    return True


def part1(codes):
    total = 0

    for code in codes:
        candidates = [""]

        for i, char in enumerate(code):
            candidates = add_next_char(candidates, char)
            if check_candidates(candidates, code):
                total += i + 1
                break
    print(total)

def part2(codes):
    total = 0

    code = "".join(codes)
    candidates = [""]

    for i, char in enumerate(code):
        candidates = add_next_char(candidates, code[i])
        if check_candidates(candidates, code):
            total += i + 1
            break
    print(total)


def main():
    codes = open('input.txt').read().split()
    part1(codes)
    part2(codes)

main()