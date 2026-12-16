contagem = {}
with open ("auth.log", "r") as arquivo:
    for linha in arquivo:
        if "Failed password" in linha:
            palavras = linha.split()
            posicao = palavras.index("from")
            ip = palavras[posicao + 1]
            if ip in contagem:
                contagem[ip] = contagem[ip] + 1
            else:
                contagem[ip] = 1
print(contagem)