import json
with open("products.json") as f:
    data = json.load(f)
for x in data["products"]:
    print("Название:", x["name"])
    print("Цена:", x["price"])
    print("Вес:", x["weight"])
    if x["available"]:
        print("В наличии")
    else:
        print("Нет в наличии")
    print()