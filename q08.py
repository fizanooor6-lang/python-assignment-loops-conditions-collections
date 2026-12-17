#Unique values and the most frequent
nums = [3, 5, 3, 8, 5, 3, 9]
count = {}
for num in nums:
    if num in count:
        count[num] = count[num] + 1
    else:
        count[num] = 1
print("Unique:", list(count.keys()))
most_frequent = 0
highest_count = 0
for num, frequency in count.items():
    if frequency > highest_count:
        highest_count = frequency
        most_frequent = num

print("Most frequent:", most_frequent)
print("Times:", highest_count)
