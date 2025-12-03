users = {
    "Alice": ["Coding", "Music", "Hiking", "Pizza"],
    "Bob":   ["Movies", "Hiking", "Tacos"],
    "Charlie": ["Coding", "Pizza", "Gaming", "Music"],
    "David": ["Cooking", "Travel"]
}
target = "Alice"
target_interests = users.get(target)
del users[target]
best_match_name = None
best_match_count = 0
for names , interests in users.items():
    a = 0
    for i in range(len(interests)):
        if interests[i] in target_interests:
            a += 1
    print(f"Comparing Alice with {names}... {a} shared interests.")
    if a > best_match_count:
        best_match_name = names
        best_match_count = a
    a=0
print("-"*20)
print(f"Best match for {target} is {best_match_name} with {best_match_count} shared interests.")