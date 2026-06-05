import time
sala = [
    ["A1", "A2", "A3", "A4"], 
    ["B1", "B2", "B3", "B4"],
    ["C1", "C2", "C3", "C4"],
    ["D1", "D2", "D3", "D4"]
    ]
ingressos = 0
faturamento = 0
ocupados = []
ocupando = []
print("===_ SISTEMA CINEMATRIZ _===")

while True:
    opc = int(input("\n   Selecione a opção que desejar:\n 1 - Visualizar sala\n 2 - Vender ingresso\n 3 - Resumo do faturamento\n 4 - Fechar bilheteria e sair\n    Opção: "))
    match opc:
        case 1:
            print(" -" * 8)
            for l in range(0, 4):
                for c in range(0, 4):
                    print(f"[{sala[l][c]:^2}]", end="")
                print()
            print("assentos ocupados: ", ocupados)
            time.sleep(3)
        case 2:
            assbusca = str(input("\n\nDigite o Código do assento que será comprado (ex: D1): " )).upper()
            encontrado = False

            if assbusca in ocupados or assbusca in ocupando:
                print("\n\nEste assento está ocupado\n")
                time.sleep(1)
                continue

            for i in range(4):
                for j in range(4):
                    if sala[i][j] == assbusca and sala[i][j] != "X":
                        print(f"\n\nAssento comprado na posição [{i}][{j}] com sucesso!!!!\n")
                        sala[i][j] = "X"
                        faturamento += 25
                        ingressos += 1
                        ocupados.append(assbusca)
                        encontrado = True
                        time.sleep(1)
            if encontrado == False:
                print("\n\nAssento não encontrado\n")
                time.sleep(2)

        case 3:
            with open("relat_report_de_vendas_cinematriz.txt", "w") as relat_final:
                relat_final.write(f"\nIngressos vendidos: {ingressos}\nFaturamento do cinema: {faturamento}\n")
            with open("relat_report_de_vendas_cinematriz.txt", "r") as relat_final:
                content = relat_final.read()
            print(f"\n{content}")
            time.sleep(3)
                
        case 4:
            print("\n\n\n\n\nFechando sistema e salvando dados...")
            with open("relat_report_de_vendas_cinematriz.txt", "w") as relat_final:
                relat_final.write(f"\nIngressos vendidos: {ingressos}\nFaturamento do cinema: {faturamento}\n")
            break
        case _:
            print("\n\nComando inexistente!\n")
