products = {
    "olma": 12000,
    "banan": 25000,
    "uzum": 18000,
    "anor": 22000,
    "nok": 15000
}


nomlar = set(products.keys())
print(nomlar)

narxlar = set(products.values())
print(narxlar)


for nom, narx in products.items():
    print(f"{nom}: {narx} so'm")


products["shaftoli"] = 20000
print(products)