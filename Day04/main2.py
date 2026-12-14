def fits(code, p):
    return all(len({c for c in code[r::p] if c != '?'}) <= 1 for r in range(p))

def shortest(code):
    return next(p for p in range(1, len(code) + 1) if fits(code, p))

def part1(codes):
    return sum(shortest(code) for code in codes)

def part2(codes):
    return shortest("".join(codes))

def main():
    codes = open('input.txt').read().split()
    print(part1(codes))
    print(part2(codes))

main()