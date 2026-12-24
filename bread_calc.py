import json

def calculate_total(price, quantity):
    return price * quantity

name = input("빵 이름을 입력하세요: ")
price = int(input("가격을 입력하세요: "))
quantity = int(input("수량을 입력하세요: "))

total = calculate_total(price, quantity)
print(name, "합계:", total)

record = {
    "name": name,
    "price" : price,
    "quantity": quantity,
    "total": total,
}

with open("result.json", "w", encoding="utf-8") as f:
    json.dump(record, f, ensure_ascii=False, indent=2)

    print("result,json에 저장 완료")
