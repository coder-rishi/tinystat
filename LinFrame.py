class LinFrame:
	def __init__(self, iterable: list[int | float] | dict[int | float, int]) -> None:
		if type(iterable) == dict:
			self.freq = iterable
			self.storage = []
			for i in self.freq:
				self.storage += [i for j in range(self.freq[i])]

		elif type(iterable) == list:
			self.storage = iterable
			self.freq = {}
			for i in self.storage:
				if i not in self.freq:
					self.freq[i] = 1
				else:
					self.freq[i] += 1

		else:
			raise TypeError("LinFrame takes in only list[int | float] or dict[int | float, int] as data argument")

	def sum(self) -> float:
		total = 0
		for i in self.freq:
			total += i*self.freq[i]
		return total

	def mean(self) -> float:
		return self.sum()/len(self.storage)

	def __len__(self) -> int:
		return len(self.storage)

	def __getitem__(self, key: int) -> int | float:
		return self.storage[key]

	def reps(self, key: int | float) -> int:
		return self.freq[key]

	def max(self) -> int | float:
		max = self.storage[0]
		for i in self.freq:
			if i > max:
				max = i
		return max

	def min(self) -> int | float:
		min = self.storage[0]
		for i in self.freq:
			if i < min:
				min = i
		return min

	def mode(self) -> int | float:
		mode, modefreq = self.storage[0], self.freq[self.storage[0]]
		for i in self.freq:
			if self.freq[i] > modefreq:
				mode, modefreq = i, self.freq[i]
		return mode

	def modefreq(self) -> int:
		return self.freq[self.mode()]

	def frequencies(self) -> dict[int | float, int]:
		return self.freq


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


