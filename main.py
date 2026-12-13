import bisect
import os


def lis_length(values):
    tails = []
    for value in values:
        index = bisect.bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)


def main():
    with open("/input/lis.in", encoding="utf-8") as f:
        data = list(map(int, f.read().split()))
    answers = []
    position = 1
    for _ in range(data[0] if data else 0):
        count = data[position]
        position += 1
        answers.append(str(lis_length(data[position:position + count])))
        position += count
    os.makedirs("/output", exist_ok=True)
    with open("/output/lis.out", "w", encoding="utf-8") as f:
        f.write("\n".join(answers))


if __name__ == "__main__":
    main()
