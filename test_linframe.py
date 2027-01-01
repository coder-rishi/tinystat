from LinFrame import LinFrame
from time import perf_counter as pc
import random
import statistics

def test_median_hand_cases():
	assert (m:=LinFrame([5, 6, 1, 3, 2, 3]).median()) == 3, f"got {m} for input [5, 6, 1, 3, 2, 3]" # unsorted, even size, one occurrence of median
	assert (m:=LinFrame([1, 5, 6, 2, 4, 3]).median()) == 3.5, f"got {m} for input [1, 5, 6, 2, 4, 3]" # unsorted, even size, median does not occur
	assert (m:=LinFrame([1, 4, 5, 7, 6, 3, 2]).median()) == 4, f" got {m} for input [1, 4, 5, 7, 6, 3, 2]" # unsorted, odd size, one occurrence of median
	assert (m:=LinFrame([3, 5, 3, 2, 7, 1, 6]).median()) == 3, f"got {m} for input [3, 5, 3, 2, 7, 1, 6]"# unsorted, odd size, two occurrences of median
	
def test_median_random():
	for i in range(500):
		d = [random.randint(1, 50) for _ in range(random.randint(20, 100))]
		pred_med = LinFrame(d).median()
		assert pred_med == (m:=statistics.median(d)), f"got {pred_med} for input {d} instead of {m}"





