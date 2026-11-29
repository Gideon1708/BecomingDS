from collections import defaultdict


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