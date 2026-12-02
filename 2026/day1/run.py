import heapq
from pathlib import Path
from collections import defaultdict

CURR_DIR = Path(__file__).parent

def solution(file_name):
    freq = defaultdict(int)
    with open(CURR_DIR / file_name, 'r') as file:
        for line in file:
            number = int(line.strip())
            freq[number] += 1
    h = []
    for i, f in freq.items():
        if len(h) < 3:
            heapq.heappush(h, (f, i))
            continue
        if h[0][0] < f:
            heapq.heappop(h)
            heapq.heappush(h, (f, i))
            continue

    output = 1
    for i in h:
        output *= i[1]
    return output

if __name__ == "__main__":
    test = False
    filename = 'test_input.txt' if test else 'input.txt'
    print(solution(filename))