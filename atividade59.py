# Centímetros, milímetros e quilômetros.
# Mostre todos os resultados formatados.
# Exemplo: 1.5m → 150cm | 1500mm | 0.0015km.
# Função para converter metros para outras unidades
def converter_metros(metros):
    centimetros = metros * 100
    milimetros = metros * 1000
    quilometros = metros / 1000
    resultado = f"{metros}m → {centimetros}cm | {milimetros}mm | {quilometros}km"
    return resultado
metros = 1.5
print(converter_metros(metros))
print(converter_metros(0.75))
print(converter_metros(1234))
