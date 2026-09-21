import json

def carregar_conta():
    try:
        with open("conta.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def salvar_conta(conta):
    try:
        with open("conta.json", "w", encoding="utf-8") as f:
            json.dump(conta, f, ensure_ascii=False, indent=4)
        print(" Conta guardada com sucesso!")
    except Exception as e:
        print(f"Erro ao guardar dados: {e}")

def depositar(conta, valor):
    if valor <= 0:
        print("Aviso: O valor do depósito deve ser maior que zero.")
        return
    conta["saldo"] += valor
    conta["historico"].append(f"Depósito: R$ {valor:.2f}")
    print(f" Depósito concluído. Saldo atual: R$ {conta['saldo']:.2f}")

def sacar(conta, valor):
    if valor <= 0:
        print("Aviso: O valor do levantamento deve ser maior que zero.")
        return
    if valor > conta["saldo"]:
        print("Erro: Saldo insuficiente para realizar esta operação.")
        return
    conta["saldo"] -= valor
    conta["historico"].append(f"Levantamento: R$ {valor:.2f}")
    print(f" Levantamento concluído. Saldo atual: R$ {conta['saldo']:.2f}")

def extrato(conta):
    print(f"\n=== EXTRATO: {conta['titular'].upper()} ===")
    if not conta["historico"]:
        print("Não há movimentações registradas.")
    else:
        for movimento in conta["historico"]:
            print(f"> {movimento}")
    print(f"Saldo disponível: R$ {conta['saldo']:.2f}\n")

# --- INÍCIO DO PROGRAMA ---
print("=== SISTEMA BANCO PYBANK ===")
conta = carregar_conta()

if conta is None:
    nome_input = input("Nenhuma conta localizada. Digite o seu nome para criar uma: ")
    conta = {
        "titular": nome_input,
        "saldo": 0,
        "historico": []
    }
    print(f"Conta criada para {conta['titular']}!")
else:
    print(f"Bem-vindo de volta, {conta['titular']}!")

while True:
    print(f"\nSaldo: R$ {conta['saldo']:.2f}")
    print("[1] Depositar | [2] Levantar | [3] Extrato | [4] Guardar e Sair")
    opcao = input("Escolha uma opção: ").strip()

    if opcao in ("1", "2"):
        try:
            valor = float(input("Digite o valor: R$ "))
        except ValueError:
            print("Entrada inválida. Por favor, digite apenas números.")
            continue
        
        if opcao == "1":
            depositar(conta, valor)
        else:
            sacar(conta, valor)

    elif opcao == "3":
        extrato(conta)

    elif opcao == "4":
        salvar_conta(conta)
        print("Encerrando o sistema. Até logo!")
        break
    else:
        print("Opção incorreta. Escolha um número do menu.")
