#Highest and lowest price
prices = [450, 1200, 300, 980, 75]
highest = prices[0]
lowest = prices[0]
for price in prices:
    if price > highest:
        highest = price
        
    if price < lowest:
            lowest = price
print("Highest",highest)
print("Lowest",lowest)