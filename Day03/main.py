import copy

def print_debug_map(ma, rowIndex, colIndex, candidateCol, candidateRow):
    m = copy.deepcopy(ma)
    m[rowIndex][colIndex] = '!'
    m[candidateRow][colIndex] = '?'
    m[rowIndex][candidateCol] = '?'
    m[candidateRow][candidateCol] = '+'

    for row in m:
        print("".join(row))

    print()


def part1(m):
    total = 0

    for rowIndex, row in enumerate(m):

        for colIndex, char in enumerate(row):

            if char == '#':

                candidatesCol = []
                for colIndex2, char2 in enumerate(row):
                    if char2 == '#' and colIndex < colIndex2:
                        candidatesCol.append(colIndex2)

                candidatesRow = []
                for rowIndex2, row2 in enumerate(m):
                    if row2[colIndex] == '#' and rowIndex < rowIndex2:
                        candidatesRow.append(rowIndex2)

                if not candidatesCol or not candidatesRow:
                    continue

                for candidateCol in candidatesCol:

                    for candidateRow in candidatesRow:

                        if m[candidateRow][candidateCol] == '#' and candidateCol - colIndex == candidateRow - rowIndex:
                            #print_debug_map(m, rowIndex, colIndex, candidateCol, candidateRow)
                            total += 1

    print(total)

def part2(m):
    total = 0

    pos = []
    for i, row in enumerate(m):
        for j, char in enumerate(row):
            if char == '#':
                pos.append([i, j])
    
    for row1, col1 in pos:
        for row2, col2 in pos:
            if row1 == row2 and col1 == col2:
                continue

            #if row1 > row2:
            #    continue
            
            #middle = [abs(row2 - row1), abs(col2 - col1)]
            middle = [(row1 + row2) / 2, (col1 + col2) / 2]
            vecTo1 = [row1 - middle[0], col1 -  middle[1]]

            vecToLeft = [- vecTo1[1], vecTo1[0]]
            vecToRight = [vecTo1[1], - vecTo1[0]]

            posA = [middle[0] + vecToLeft[0], middle[1] + vecToLeft[1]]
            posB = [middle[0] + vecToRight[0], middle[1] + vecToRight[1]]

            if posA in pos and posB in pos:
                #print(middle, [row1, col1], [row2, col2], posA, posB)
                total += 1

            #print(middle, [row1, col1], vecTo1)
    print(total // 4)

    


def main():
    m = list(map(list, open('input.txt').read().split()))
    part1(copy.deepcopy(m))
    part2(copy.deepcopy(m))

main()