import sys
input = sys.stdin.readline

people = []
for _ in range(int(input())):
    name, solved, minutes = input().split()
    people.append((-int(solved), int(minutes), name))
people.sort()
print("\n".join(name for _, _, name in people))
