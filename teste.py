# Historinha com if e else em Python

print("Bem-vindo à nossa historinha interativa!")
nome = input("Qual é o seu nome? ")

print(f"\nOlá, {nome}! Você está em uma floresta misteriosa.")
print("Você encontra uma bifurcação no caminho.")
escolha1 = input("Você vai para a esquerda (escreva 'esquerda') ou para a direita (escreva 'direita')? ").lower()

if escolha1 == "esquerda":
    print("\nVocê vai para a esquerda e encontra um rio.")
    escolha2 = input("Você tenta atravessar o rio (escreva 'atravessar') ou volta (escreva 'voltar')? ").lower()
    
    if escolha2 == "atravessar":
        print("\nVocê atravessa o rio com sucesso e encontra um tesouro! Parabéns!")
    else:
        print("\nVocê volta e perde a oportunidade. A aventura termina aqui.")
        
elif escolha1 == "direita":
    print("\nVocê vai para a direita e encontra um dragão!")
    escolha3 = input("Você luta contra o dragão (escreva 'lutar') ou foge (escreva 'fugir')? ").lower()
    
    if escolha3 == "lutar":
        print("\nVocê derrota o dragão e se torna um herói! Vitória!")
    else:
        print("\nVocê foge, mas o dragão te persegue. Fim da história.")
        
else:
    print("\nEscolha inválida. A aventura termina.")
