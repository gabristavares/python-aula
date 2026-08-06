valor = float(input("Valor da compra:"))
print("1 - dinheiro ou cheque, 10% de desconto")
print("2 - cartão de crédito, 5% de desconto")
print("3 - 2x preço normal")
print("4 - 4x acréscimo de 7%")
forma_pgto = int (input("escolha uma das opções acima:"))
match forma_pgto:
    case 1:
        desc = valor * 0.1 
        print(f"O desconto foi de (desc), vc pagara{valor - desc}")
    case 2: 
        desc = valor * 0.05
        print(f"O desconto foi de (desc), vc pagara {valor - desc}")
    case 3 :
        desc = valor / 2
        print(f"Voce pagará 2x = (parcela)")
    case 4 :
        acrescimo = valor * 0.7
        parcela = (valor + acrescimo)
        print(f"O valor do produto será de {valor + acrescimo:.2f} em 4x ")
    case _:
        print("forma de pagamento invalida")