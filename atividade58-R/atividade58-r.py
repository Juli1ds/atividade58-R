# Leia uma frase e mostre:
# A palavra mais longa e a mais curta.
# A quantidade total de palavras digitadas.
# Dica: use split().
palavra = str(input("Digite uma frase: ")).split()
total = len(palavra)
max(palavra, key=len)
print(f"A maior palavra é: {max(palavra, key=len)}. E a menor é: {min(palavra, key=len)}")
print(f"A quantidade de palavras digitadas são: {total}")