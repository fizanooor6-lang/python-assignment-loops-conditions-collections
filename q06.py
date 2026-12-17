# Even and odd counter

numbers = [12, 7, 9, 20, 33, 48, 51]

result = {"even": 0, "odd": 0}

for number in numbers:

    if number % 2 == 0:
        result["even"] = result["even"] + 1
    else:
        result["odd"] = result["odd"] + 1

print(result)
