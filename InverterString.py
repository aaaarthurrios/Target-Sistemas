def inverter_string(s: str) -> str:
    invertida = ""
    for i in range(len(s)-1, -1, -1):
        invertida += s[i]
    return invertida

# Exemplo
texto = "OpenAI"
print("Original:", texto)
print("Invertida:", inverter_string(texto))
