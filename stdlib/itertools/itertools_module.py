import itertools

# --- infinite iterators ---
# count
for i in itertools.islice(itertools.count(10, 3), 5):
    print(i, end=" ")   # 10 13 16 19 22
print()

# cycle
colors = list(itertools.islice(itertools.cycle(["red", "green", "blue"]), 7))
print(colors)

# repeat
print(list(itertools.repeat(0, 5)))


# --- terminating iterators ---
# chain — flatten iterables
print(list(itertools.chain([1,2], [3,4], [5])))
print(list(itertools.chain.from_iterable([[1,2],[3,4],[5]])))

# compress — filter by boolean selector
data   = ["a", "b", "c", "d", "e"]
select = [1, 0, 1, 0, 1]
print(list(itertools.compress(data, select)))   # a, c, e

# dropwhile / takewhile
nums = [1, 3, 2, 5, 7, 4, 6]
print(list(itertools.dropwhile(lambda x: x < 4, nums)))  # [5, 7, 4, 6] — NOT a filter
print(list(itertools.takewhile(lambda x: x < 4, nums)))  # [1, 3, 2]

# islice
print(list(itertools.islice(range(100), 5, 20, 3)))   # start, stop, step

# starmap — like map but unpacks each element
ops = [(2, 3), (4, 5), (1, 7)]
print(list(itertools.starmap(lambda a, b: a**b, ops)))

# groupby (input must be sorted by key)
data = sorted(["apple", "apricot", "banana", "blueberry", "cherry"], key=lambda s: s[0])
for key, group in itertools.groupby(data, key=lambda s: s[0]):
    print(f"  {key}: {list(group)}")

# accumulate (running aggregate)
import operator
print(list(itertools.accumulate([1,2,3,4,5])))                      # running sum
print(list(itertools.accumulate([1,2,3,4,5], operator.mul)))        # running product
print(list(itertools.accumulate([3,7,2,9,1,4], max)))               # running max


# --- combinatoric iterators ---
print(list(itertools.product("AB", repeat=2)))       # cartesian product
print(list(itertools.permutations("ABC", 2)))         # ordered selection
print(list(itertools.combinations("ABCD", 2)))        # unordered, no repeat
print(list(itertools.combinations_with_replacement("ABC", 2)))  # with repeat

# pairwise (Python 3.10)
print(list(itertools.pairwise([1,2,3,4,5])))
