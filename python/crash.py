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