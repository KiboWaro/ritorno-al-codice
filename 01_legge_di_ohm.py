v = float(input("Tensione in volt: "))
r = float(input("Resistenza in ohm: "))
i = v / r
p = (i * i) * r
print("Corrente:", i, "ampere")
print("Potenza:", p, "watt")
