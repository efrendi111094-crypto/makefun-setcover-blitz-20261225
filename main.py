import os
import sys

sys.setrecursionlimit(10000)
bit_count = int.bit_count


def solve_one(universe, masks):
    full = (1 << universe) - 1
    masks = list({m for m in masks if m})
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    # Drop subsets contained in another subset, largest first.
    masks.sort(key=bit_count, reverse=True)
    kept = []
    for m in masks:
        for other in kept:
            if m | other == other:
                break
        else:
            kept.append(m)
    masks = kept
    if masks[0] == full:
        return 1
    # Renumber elements: fewest covering subsets first, then smallest
    # conflict set. Branching on the lowest uncovered bit then picks
    # the hardest element, and the packing bound below meets the
    # hardest elements first too.
    degree = [0] * universe
    conflict = [0] * universe
    for m in masks:
        rest = m
        while rest:
            low = rest & -rest
            e = low.bit_length() - 1
            degree[e] += 1
            conflict[e] |= m
            rest ^= low
    order = sorted(range(universe),
                   key=lambda e: (degree[e], bit_count(conflict[e])))
    place = [0] * universe
    for i, e in enumerate(order):
        place[e] = i
    renumbered = []
    for m in masks:
        new_mask = 0
        rest = m
        while rest:
            low = rest & -rest
            new_mask |= 1 << place[low.bit_length() - 1]
            rest ^= low
        renumbered.append(new_mask)
    masks = sorted(renumbered, key=bit_count, reverse=True)
    coverers = [[] for _ in range(universe)]
    conflict = [0] * universe
    for m in masks:
        rest = m
        while rest:
            low = rest & -rest
            e = low.bit_length() - 1
            coverers[e].append(m)
            conflict[e] |= m
            rest ^= low
    max_size = bit_count(masks[0])

    def packing(uncovered):
        # Elements no two of which share a subset each need their own.
        count = 0
        rest = uncovered
        while rest:
            low = rest & -rest
            count += 1
            rest &= ~conflict[low.bit_length() - 1]
        return count

    # Greedy cover: the first upper bound.
    uncovered = full
    upper = 0
    while uncovered:
        best = 0
        best_gain = -1
        for m in masks:
            gain = bit_count(m & uncovered)
            if gain > best_gain:
                best_gain = gain
                best = m
        uncovered &= ~best
        upper += 1
    lower = max(-(-universe // max_size), packing(full))
    if lower >= upper:
        return upper

    failed = {}  # uncovered -> largest budget already proven too small

    def search(uncovered, budget):
        if not uncovered:
            return True
        if budget <= 0 or budget <= failed.get(uncovered, -1):
            return False
        if (-(-bit_count(uncovered) // max_size) > budget
                or packing(uncovered) > budget):
            if budget > failed.get(uncovered, -1):
                failed[uncovered] = budget
            return False
        first = (uncovered & -uncovered).bit_length() - 1
        for m in coverers[first]:
            if search(uncovered & ~m, budget - 1):
                return True
        if budget > failed.get(uncovered, -1):
            failed[uncovered] = budget
        return False

    for budget in range(lower, upper):
        if search(full, budget):
            return budget
    return upper


def solve(data):
    numbers = list(map(int, data.split()))
    if not numbers:
        return ""
    pos = 1
    answers = []
    for _ in range(numbers[0]):
        universe, count = numbers[pos], numbers[pos + 1]
        pos += 2
        masks = []
        for _ in range(count):
            size = numbers[pos]
            pos += 1
            mask = 0
            for element in numbers[pos:pos + size]:
                mask |= 1 << element
            pos += size
            masks.append(mask)
        answers.append(str(solve_one(universe, masks)))
    return "\n".join(answers) + "\n"


def main():
    if os.path.isdir("/input"):
        names = os.listdir("/input")
        if names:
            name = names[0]
            with open(os.path.join("/input", name), "rb") as handle:
                data = handle.read()
            out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
            with open(os.path.join("/output", out_name), "w") as handle:
                handle.write(solve(data))
            return
    sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
