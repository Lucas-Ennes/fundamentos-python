import random

print("=== JOGO DE ADIVINHAÇÃO ===")

while True:
    numero_secreto = random.randint(1, 100)
    tentativas = 0

    print("\nEu pensei em um número entre 1 e 100.")
    print("Tente adivinhar!")

    while True:
        palpite = int(input("Digite seu palpite: "))
        tentativas += 1

        if palpite < numero_secreto:
            print("Muito baixo! 📉")
        elif palpite > numero_secreto:
            print("Muito alto! 📈")
        else:
            print(f"🎉 Parabéns! Você acertou em {tentativas} tentativas!")
            break

    jogar_novamente = input("Quer jogar novamente? (s/n): ")

    if jogar_novamente.lower() != "s":
        print("Obrigado por jogar! 👋")
        break