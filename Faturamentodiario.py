import json

# Exemplo de JSON
dados_json = '''
[
  {"dia": 1, "valor": 22174.1664},
  {"dia": 2, "valor": 24537.6698},
  {"dia": 3, "valor": 0.0},
  {"dia": 4, "valor": 26742.6612},
  {"dia": 5, "valor": 0.0},
  {"dia": 6, "valor": 42889.2258},
  {"dia": 7, "valor": 46251.174}
]
'''
faturamento = json.loads(dados_json)

# Filtra dias com valor > 0
valores = [dia["valor"] for dia in faturamento if dia["valor"] > 0]

menor = min(valores)
maior = max(valores)
media = sum(valores) / len(valores)

dias_acima_media = len([v for v in valores if v > media])

print(f"Menor valor: {menor:.2f}")
print(f"Maior valor: {maior:.2f}")
print(f"Dias acima da média: {dias_acima_media}")
