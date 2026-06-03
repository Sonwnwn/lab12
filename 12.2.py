import json
with open("products.json") as f:
    data = json.load(f)
name = input("Название: ")
price = int(input("Цена: "))
weight = int(input("Вес: "))
avail = input("В наличии? да/нет: ") == "да"
data["products"].append({
    "name": name,
    "price": price,
    "weight": weight,
    "available": avail
})
with open("products.json", "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
for x in data["products"]:
    print(x["name"], x["price"], x["weight"], "в наличии" if x["available"] else "нет")