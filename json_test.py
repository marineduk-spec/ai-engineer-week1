import json

bread = {"name": "marraqueta", "price": 2090}

with open("bread.json", "w") as f:
    json.dump(bread, f)

    print("저장 완료")