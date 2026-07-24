dias = int(input("Dias aulgados: "))
km = float(input("Km rodados: "))

preco_dias = dias * 90

if km <= 100:
    preco_km = km * 0.20
else:
    peco_km = km * 0.15

total = preco_dias + preco_km
print(f"Total a pagar: R$ {total:.2f}")