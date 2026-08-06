def inverter_dicionario(dicionario):
    invertido = {}

    for ingles, portugues in dicionario.items():
        invertido[portugues] = ingles

    return invertido


# Exemplo de uso
dicionario = {
    "house": "casa",
    "dog": "cachorro",
    "cat": "gato",
    "book": "livro"
}

print(inverter_dicionario(dicionario))