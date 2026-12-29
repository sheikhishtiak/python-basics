trips = [
    {"fare": 20, "tip": 5},
    {"fare": 15, "tip": 0},
    {"fare": 30, "tip": 10},
    {"fare": 12},
]
total = 0
for trip in trips:
    if "tip" in trip:
        if trip["tip"] > 0:
            total += trip["fare"]
    else:
        print("Tip value is missing from the trip:", trip["fare"])
print(total)
