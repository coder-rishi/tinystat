class LinFrame:
    def __init__(self, iterable: list[int | float] | dict[int | float, int]) -> None:
        if isinstance(iterable, dict):
            if (len(iterable) == 0):
                raise ValueError("Iterable cannot be empty")
            self.freq = iterable.copy()
            zero_freq = []
            for i in self.freq:
                if self.freq[i]<0:
                    raise ValueError("Frequencies must be non-negative")
                elif self.freq[i] == 0:
                    zero_freq.append(i)
            for j in zero_freq:
                self.freq.pop(j, None)

        elif isinstance(iterable, list):
            if (len(iterable) == 0):
                raise ValueError("Iterable cannot be empty")
            self.freq = {}
            for i in iterable:
                if i not in self.freq:
                    self.freq[i] = 1
                else:
                    self.freq[i] += 1
        else:
            raise TypeError("LinFrame takes in only list[int | float] or dict[int | float, int] as data argument")

        self.size = sum(self.freq[i] for i in self.freq)

    def sum(self) -> int | float:
        total = 0
        for i in self.freq:
            total += i*self.freq[i]
        return total

    def mean(self) -> int | float:
        return self.sum()/self.size

    def __len__(self) -> int:
        return self.size

    def reps(self, key: int | float) -> int:
        return self.freq.get(key, 0)

    def max(self) -> int | float:
        return max(self.freq)

    def min(self) -> int | float:
        return min(self.freq)

    def mode(self) -> list[int | float]:
        modes = []
        modefreq = 0
        for i in self.freq:
            if self.freq[i] > modefreq:
                modes=[i]
                modefreq=self.freq[i]
            elif self.freq[i] == modefreq:
                modes.append(i)
        return modes

    def modefreq(self) -> int:
        return self.freq[self.mode()[0]]

    def frequencies(self) -> dict[int | float, int]:
        return self.freq

    def __str__(self):
        return str(self.freq)


def main():
    testdata = [-1, 1, 2, 2, 5, 5, 5, 4, 3.14, 33/5]
    lf1 = LinFrame(testdata)
    print("frequencies:", lf1.frequencies())
    print("sum:", lf1.sum())
    print("max:", lf1.max())
    print("min:", lf1.min())
    print("mode: ", lf1.mode(), " modefreq:", lf1.modefreq())
    print("number of occurrences of 2:", lf1.reps(2))


if __name__ == "__main__":
    main()


