def conta_vogais(texto):
    return sum([1 for letra in texto if letra in "aeiouAEIOU"])


print(conta_vogais("Ola sou Maria"))