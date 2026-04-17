prices = [10000, 25000, 45000, 120000, 85000]
with_tax = list(map(lambda x: round(x * 1.12, 2), prices))
print(with_tax)

fahrenheit = [32, 68, 98.6, 212, 77]
celsius = list(map(lambda f: round((f - 32) * 5/9, 1), fahrenheit))
print(celsius)
