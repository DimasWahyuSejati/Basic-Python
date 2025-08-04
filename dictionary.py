customer = {"name":"Dimas",  "age":20, "addres":"Banyumas"}

name = customer["name"]
age = customer["age"]
address = customer["addres"]

customer["Company"] = "x"
customer["name"] = "Dimas Wahyu"

del customer["addres"]

for key, value in customer.items():
    print(f"{key}:{value}")