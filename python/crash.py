from collections import defaultdict, Counter


#beginning
for i in [1, 2, 3, 4, 5]:
    print(i)
    for j in [1, 2, 3, 4, 5]:
        print(j)
        print(i + j)
    print(i)
print("done looping")


for i in [1, 2, 3, 4, 5]:
    
    #notice the blankline
    print(i)
    

double = lambda x: x*2
print(double(10))


tab_string = "this line has a tab \t in it"
print(tab_string)
not_tab_string  = r"\t"
print(not_tab_string)



x, y = [1, 2]
print(x)
print(y)
_, y = [1, 2]
print(y)


grades = {"Joel": 80, "Tim": 95}
print(grades["Joel"])
print(grades.get("Joel"))
print(grades.get("Peter", 0))
print("Joel" in grades)
print("Peter" in grades)


tweet = {
    "user": "joelgrus",
    "text": "Data Science is Awesome",
    "retweet_count": 100,
    "hashtags": ["#data", "#science", "#datascience", "#awesome", "#yolo"]
}


tweet_keys = tweet.keys()
tweet_values = tweet.values()
tweet_items = tweet.items()

print(tweet_keys)
print(tweet_values)
print(tweet_items)


print("users" in tweet_keys)
print("joelgrus" in tweet_values)



dd_dict = defaultdict(dict)
dd_dict["Joel"]["City"] = "Seattle"
print(dd_dict)
dd_dict["Tim"]["City"] = "New York", "TOKYO"
print(dd_dict)


c = Counter([0, 1, 2, 0])
print(c)

x = 9
parity = "even" if x % 2 == 0 else "odd"
print(parity)


#list comprehensions

even_numbers = [x for x in range(5) if x % 2 == 0]
print(even_numbers)

squares = [x * x for x in range(5)]
print(squares)

square_dict = {x: x * x for x in range(5)}
print(square_dict)



list1 = ['a', 'b', 'c']
list2 = [1, 2, 3]
pairs = [pair for pair in zip(list1, list2)]
print(pairs)


pare = [('a', 1), ('b', 2), ('c', 3)]
letters, numbers = zip(*pare)

print(letters)
print(numbers)


assert 1+1 == 2
assert 1+1 == 2, "1 + 1 should equal 2 but it does not"

def smallest_item(xs):
    return min(xs)

assert smallest_item([10, 20, 5, 40]) == 5
assert smallest_item([1, 0, -1, 2]) == -1


class CountingClicker:
    """A clicker that counts how many times you've clicked it."""
    
    def __init__(self, count=0):
        self.count = count
        
    def __repr__(self):
        return f"CountingClicker(count={self.count})"
    
    def click(self, num_times=1):
        self.count += num_times
        
    def read(self):
        return self.count
    
    def reset(self):
        self.count = 0
        
clicker = CountingClicker()
assert clicker.read() == 0, f"Expected clicker.read() to be 0 but got {clicker.read()}"
clicker.click()
clicker.click()
assert clicker.read() == 2, f"Expected clicker.read() to be 2 but got {clicker.read()}"
clicker.reset()
assert clicker.read() == 0, f"Expected clicker.read() to be 0 but got {clicker.read()}"

def generate_range(n):
    i=0
    while i < n:
        yield i
        i += 1

evens_below_20 = (i for i in generate_range(20) if i % 2 == 0)
print(list(evens_below_20))


names = ["Alice", "Bob", "Charlie", "Debbie", "Esther", "Frank", "George", "Harry"]

for i, name in enumerate(names):
    print(f"name {i} is {names[i]}")


def add(a, b):
    return a + b

assert add(10, 5) == 15
assert add([1, 2], [3]) == [1, 2, 3]
assert add("hi ", "there") == "hi there"

try:
    add(10, "five")
except TypeError:
    print("Cannot add an int to a string")
    

