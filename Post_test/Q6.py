city=["Bhopal", "Pune", "Hyderabad","Mysore","Manglore","Banglore","Lucknow","Coimbatore"]
print(city[:4])
print(city[4:])

city.append("Kerala")
print(city)

city.pop(0)
print(city)

tu=tuple(city)
print(tu)