# Definindo preços e capacidades por sessão
preco_inteira_filme1 = 20.0
preco_inteira_filme2 = 15.0
preco_inteira_filme3 = 10.0

capacidade_sessao1_filme1 = 50
capacidade_sessao2_filme1 = 50
capacidade_sessao1_filme2 = 40
capacidade_sessao2_filme2 = 40
capacidade_sessao1_filme3 = 30
capacidade_sessao2_filme3 = 30

# Contadores de ingressos vendidos
vendas_inteira1_sessao1 = 0
vendas_meia1_sessao1 = 0
vendas_vip1_sessao1 = 0

vendas_inteira1_sessao2 = 0
vendas_meia1_sessao2 = 0
vendas_vip1_sessao2 = 0

vendas_inteira2_sessao1 = 0
vendas_meia2_sessao1 = 0
vendas_vip2_sessao1 = 0

vendas_inteira2_sessao2 = 0
vendas_meia2_sessao2 = 0
vendas_vip2_sessao2 = 0

vendas_inteira3_sessao1 = 0
vendas_meia3_sessao1 = 0
vendas_vip3_sessao1 = 0

vendas_inteira3_sessao2 = 0
vendas_meia3_sessao2 = 0
vendas_vip3_sessao2 = 0

# Avaliações
avaliacao_filme1 = 0
avaliacao_filme2 = 0
avaliacao_filme3 = 0
avaliacoes_filme1 = 0
avaliacoes_filme2 = 0
avaliacoes_filme3 = 0

# Mapa de assentos para cada sessão (0 = livre, 1 = ocupado)
assentos_sessao1_filme1 = 0
assentos_sessao2_filme1 = 0
assentos_sessao1_filme2 = 0
assentos_sessao2_filme2 = 0
assentos_sessao1_filme3 = 0
assentos_sessao2_filme3 = 0

# Menu principal
while True:
    print("\n---- Sistema de Gestão do CineMack ----")
    print("1. Comprar ingressos para Filme 1 - Sessão 1")
    print("2. Comprar ingressos para Filme 1 - Sessão 2")
    print("3. Comprar ingressos para Filme 2 - Sessão 1")
    print("4. Comprar ingressos para Filme 2 - Sessão 2")
    print("5. Comprar ingressos para Filme 3 - Sessão 1")
    print("6. Comprar ingressos para Filme 3 - Sessão 2")
    print("7. Avaliar um filme")
    print("8. Encerrar o dia e exibir o relatório")
    print("9. Resetar todas as vendas e assentos")
    print("10. Sair")

    opcao = input("Escolha uma opção: ")

    # Verifica se a entrada é válida
    if not opcao.isdigit() or not (1 <= int(opcao) <= 10):
        print("Por favor, insira uma opção válida.")
        continue

    opcao = int(opcao)

    if opcao in [1, 2, 3, 4, 5, 6]:
        # Lógica para compra de ingressos
        filme = (opcao - 1) // 2 + 1
        sessao = (opcao - 1) % 2 + 1
        capacidade = eval(f'capacidade_sessao{sessao}_filme{filme}')
        
        # Calcula assentos ocupados
        assentos_ocupados = 0
        if filme == 1:
            assentos_ocupados = vendas_inteira1_sessao1 + vendas_meia1_sessao1 + vendas_vip1_sessao1 if sessao == 1 else vendas_inteira1_sessao2 + vendas_meia1_sessao2 + vendas_vip1_sessao2
        elif filme == 2:
            assentos_ocupados = vendas_inteira2_sessao1 + vendas_meia2_sessao1 + vendas_vip2_sessao1 if sessao == 1 else vendas_inteira2_sessao2 + vendas_meia2_sessao2 + vendas_vip2_sessao2
        elif filme == 3:
            assentos_ocupados = vendas_inteira3_sessao1 + vendas_meia3_sessao1 + vendas_vip3_sessao1 if sessao == 1 else vendas_inteira3_sessao2 + vendas_meia3_sessao2 + vendas_vip3_sessao2
        
        print(f"Assentos disponíveis para Filme {filme} - Sessão {sessao}: {capacidade - assentos_ocupados}")
        
        tipo_ingresso = input("Escolha o tipo de ingresso (1: Inteira, 2: Meia, 3: VIP, 4: Voltar): ")

        if tipo_ingresso == '4':
            continue
        
        if not tipo_ingresso.isdigit() or not (1 <= int(tipo_ingresso) <= 3):
            print("Tipo de ingresso inválido.")
            continue

        tipo_ingresso = int(tipo_ingresso)
        quantidade = int(input("Quantos ingressos deseja comprar? "))

        if quantidade > (capacidade - assentos_ocupados):
            print("Quantidade de ingressos maior que o número de assentos disponíveis.")
            continue

        # Atualiza as vendas
        if filme == 1:
            if sessao == 1:
                if tipo_ingresso == 1:
                    vendas_inteira1_sessao1 += quantidade
                elif tipo_ingresso == 2:
                    vendas_meia1_sessao1 += quantidade
                elif tipo_ingresso == 3:
                    vendas_vip1_sessao1 += quantidade
            else:
                if tipo_ingresso == 1:
                    vendas_inteira1_sessao2 += quantidade
                elif tipo_ingresso == 2:
                    vendas_meia1_sessao2 += quantidade
                elif tipo_ingresso == 3:
                    vendas_vip1_sessao2 += quantidade
        elif filme == 2:
            if sessao == 1:
                if tipo_ingresso == 1:
                    vendas_inteira2_sessao1 += quantidade
                elif tipo_ingresso == 2:
                    vendas_meia2_sessao1 += quantidade
                elif tipo_ingresso == 3:
                    vendas_vip2_sessao1 += quantidade
            else:
                if tipo_ingresso == 1:
                    vendas_inteira2_sessao2 += quantidade
                elif tipo_ingresso == 2:
                    vendas_meia2_sessao2 += quantidade
                elif tipo_ingresso == 3:
                    vendas_vip2_sessao2 += quantidade
        elif filme == 3:
            if sessao == 1:
                if tipo_ingresso == 1:
                    vendas_inteira3_sessao1 += quantidade
                elif tipo_ingresso == 2:
                    vendas_meia3_sessao1 += quantidade
                elif tipo_ingresso == 3:
                    vendas_vip3_sessao1 += quantidade
            else:
                if tipo_ingresso == 1:
                    vendas_inteira3_sessao2 += quantidade
                elif tipo_ingresso == 2:
                    vendas_meia3_sessao2 += quantidade
                elif tipo_ingresso == 3:
                    vendas_vip3_sessao2 += quantidade

    elif opcao == 7:
        print("Escolha um filme para avaliar:")
        print("1. Avaliar Filme 1")
        print("2. Avaliar Filme 2")
        print("3. Avaliar Filme 3")

        filme = input("Escolha o filme: ")
        if not filme.isdigit() or not (1 <= int(filme) <= 3):
            print("Escolha inválida.")
            continue

        filme = int(filme)
        nota = int(input("Avalie o filme (1 a 5 estrelas): "))
        
        if filme == 1:
            avaliacao_filme1 += nota
            avaliacoes_filme1 += 1
        elif filme == 2:
            avaliacao_filme2 += nota
            avaliacoes_filme2 += 1
        elif filme == 3:
            avaliacao_filme3 += nota
            avaliacoes_filme3 += 1

    elif opcao == 8:
        print("\n---- Relatório Final ----")
        receita_total = 0  # Inicializa a receita total
        
        for filme in range(1, 4):
            for sessao in range(1, 3):
                # Vendas por sessão e tipo de ingresso
                if filme == 1:
                    vendas_inteira = vendas_inteira1_sessao1 if sessao == 1 else vendas_inteira1_sessao2
                    vendas_meia = vendas_meia1_sessao1 if sessao == 1 else vendas_meia1_sessao2
                    vendas_vip = vendas_vip1_sessao1 if sessao == 1 else vendas_vip1_sessao2
                    preco = preco_inteira_filme1
                elif filme == 2:
                    vendas_inteira = vendas_inteira2_sessao1 if sessao == 1 else vendas_inteira2_sessao2
                    vendas_meia = vendas_meia2_sessao1 if sessao == 1 else vendas_meia2_sessao2
                    vendas_vip = vendas_vip2_sessao1 if sessao == 1 else vendas_vip2_sessao2
                    preco = preco_inteira_filme2
                elif filme == 3:
                    vendas_inteira = vendas_inteira3_sessao1 if sessao == 1 else vendas_inteira3_sessao2
                    vendas_meia = vendas_meia3_sessao1 if sessao == 1 else vendas_meia3_sessao2
                    vendas_vip = vendas_vip3_sessao1 if sessao == 1 else vendas_vip3_sessao2
                    preco = preco_inteira_filme3

                # Calcular receita
                receita_inteira = vendas_inteira * preco
                receita_meia = vendas_meia * (preco / 2)
                receita_vip = vendas_vip * (preco * 1.5)

                # Atualiza receita total
                receita_total += receita_inteira + receita_meia + receita_vip
                
                # Impressão do relatório
                print(f"Filme {filme} - Sessão {sessao}:")
                print(f"Quantidade de ingressos vendidos:")
                print(f"- Inteira: {vendas_inteira}")
                print(f"- Meia: {vendas_meia}")
                print(f"- VIP: {vendas_vip}")
                print(f"Receita por tipo (Sessão {sessao}):")
                print(f"- Inteira: R$ {receita_inteira:.2f}")
                print(f"- Meia: R$ {receita_meia:.2f}")
                print(f"- VIP: R$ {receita_vip:.2f}")
                print("")

        # Calcular média de avaliações
        media_avaliacao_filme1 = avaliacao_filme1 / avaliacoes_filme1 if avaliacoes_filme1 > 0 else 0
        media_avaliacao_filme2 = avaliacao_filme2 / avaliacoes_filme2 if avaliacoes_filme2 > 0 else 0
        media_avaliacao_filme3 = avaliacao_filme3 / avaliacoes_filme3 if avaliacoes_filme3 > 0 else 0

        print("Média de avaliações:")
        print(f"Filme 1: {media_avaliacao_filme1:.2f} estrelas")
        print(f"Filme 2: {media_avaliacao_filme2:.2f} estrelas")
        print(f"Filme 3: {media_avaliacao_filme3:.2f} estrelas")
        
        # Calcular total de ingressos vendidos
        total_ingressos_vendidos = (vendas_inteira1_sessao1 + vendas_meia1_sessao1 + vendas_vip1_sessao1 +
                                     vendas_inteira1_sessao2 + vendas_meia1_sessao2 + vendas_vip1_sessao2 +
                                     vendas_inteira2_sessao1 + vendas_meia2_sessao1 + vendas_vip2_sessao1 +
                                     vendas_inteira2_sessao2 + vendas_meia2_sessao2 + vendas_vip2_sessao2 +
                                     vendas_inteira3_sessao1 + vendas_meia3_sessao1 + vendas_vip3_sessao1 +
                                     vendas_inteira3_sessao2 + vendas_meia3_sessao2 + vendas_vip3_sessao2)

        print(f"Total de ingressos vendidos: {total_ingressos_vendidos}")
        print(f"Receita total do dia: R$ {receita_total:.2f}")

        # Encerrar o dia
        break

    elif opcao == 9:
        # Resetar todas as vendas e assentos
        vendas_inteira1_sessao1 = vendas_meia1_sessao1 = vendas_vip1_sessao1 = 0
        vendas_inteira1_sessao2 = vendas_meia1_sessao2 = vendas_vip1_sessao2 = 0
        vendas_inteira2_sessao1 = vendas_meia2_sessao1 = vendas_vip2_sessao1 = 0
        vendas_inteira2_sessao2 = vendas_meia2_sessao2 = vendas_vip2_sessao2 = 0
        vendas_inteira3_sessao1 = vendas_meia3_sessao1 = vendas_vip3_sessao1 = 0
        vendas_inteira3_sessao2 = vendas_meia3_sessao2 = vendas_vip3_sessao2 = 0

        print("Todas as vendas e assentos foram resetados.")

    elif opcao == 10:
        print("Sistema encerrado.")
        break