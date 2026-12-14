import re

def run_instruction(ins, start):
    new = start

    # [A]
    if re.match("\\[[0-9]*\\]", ins):
        a = ins[1:-1]
        new = int(a if new == 0 else str(new) + a)

    # [*A]
    elif re.match("\\[\\*[0-9]*\\]", ins):
        a = int(ins[2:-1])
        new = new * a

    # [/A]
    elif re.match("\\[\\/[0-9]*\\]", ins):
        a = int(ins[2:-1])
        new = new // a

    # [A->B]
    elif re.match("\\[[0-9]*\\-\\>[0-9]*\\]", ins):
        a = ins[1:ins.find('-')]
        b = ins[ins.find('>')+1:-1]
        new = int(str(new).replace(a, b))

    # [oct]
    elif re.match("\\[oct\\]", ins):
        new = int(format(new, 'o'))

    # [bksp]
    elif re.match("\\[bksp\\]", ins):
        bksp = str(new)[:-1]
        new = 0 if not bksp else int(bksp)

    return new if new < 10000 else start


def run_for_n(n, instructions):
    possible = set([0])
    
    for i in range(n):
        results = set()
        for p in possible:
            for ins in instructions:
                results.add(run_instruction(ins, p))
        possible = possible.union(results)
    return sum(possible)


def part1(instructions):
    print(run_for_n(3, instructions))


def part2(instructions):
    print(run_for_n(15, instructions))


def main():
    instructions = open("input.txt").read().split(" ")
    part1(instructions)
    part2(instructions)
    

main()