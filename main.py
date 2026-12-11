import os
from bisect import bisect_left


def lis_length(values):
    tails = []
    for value in values:
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)


def main():
    name = os.listdir("/input")[0]
    numbers = iter(map(int, open("/input/" + name).read().split()))
    answers = []
    for _ in range(next(numbers)):
        count = next(numbers)
        answers.append(str(lis_length([next(numbers) for _ in range(count)])))
    open("/output/" + name[:-2] + "out", "w").write("\n".join(answers))


if __name__ == "__main__":
    main()
