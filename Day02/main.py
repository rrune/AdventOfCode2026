from itertools import pairwise

mapping = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

def distance(ins):
    total = 0
    for prev, cur in pairwise(ins):
        d = (cur - prev)
        total += (d % 6) or 6
    return total

def main():
    nums = list(map(mapping.get, list(open('input.txt').read())))
    nums.insert(0, 0)

    print(distance(nums))

    nums = [x or 6 for x in nums].sort(reverse=True)
    print(distance(nums))


main()