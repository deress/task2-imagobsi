def nest_by_category(data):
    nested = {}

    for item in data:
        category = item["category"]
        sub = item["sub_category"]


        if category not in nested:
            nested[category] = {}
        

        if sub not in nested[category]:
            nested[category][sub] = []
        
        # masukkan item
        nested[category][sub].append(item)
    
    return nested


# Example input
data = [
    {"id": 1, "name": "Alice", "category": "A", "sub_category": "X"},
    {"id": 2, "name": "Bob", "category": "B", "sub_category": "Y"},
    {"id": 3, "name": "Charlie", "category": "A", "sub_category": "Z"},
    {"id": 4, "name": "David", "category": "B", "sub_category": "X"}
]

nested = nest_by_category(data)
print(nested)
