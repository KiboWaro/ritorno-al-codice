v = float(input("Tensione in volt: "))
r = float(input("Resistenza in ohm: "))
i = v / r
p = (i * i) * r
#cambio in milliampere
i_ma = (i * 1000)
print("Corrente:", round (i_ma, 3), "milliampere")
print("Potenza:", round(p, 3), "watt")
