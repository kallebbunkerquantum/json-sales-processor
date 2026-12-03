
import json


def carregar_vendas(caminho_arquivo):
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {caminho_arquivo}. Usando lista vazia.")
        return []
    except json.JSONDecodeError:
        print(f"JSON inválido em: {caminho_arquivo}. Usando lista vazia.")
        return []

def calcular_resumo(vendas):
    valores_pagos = []
    canceladas = 0
    pendentes = 0

    for venda in vendas:
        status = venda.get("status")
        if status == "pago":
            valor = venda.get("valor")
            if valor is not None:
               valores_pagos.append(valor) 
        elif status == "cancelado":
            canceladas += 1
        elif status == "pendente":
            pendentes += 1

    quantidade_pagas = len(valores_pagos)
    total_pago = sum(valores_pagos)

    if quantidade_pagas > 0:
        maior_venda = max(valores_pagos)
        ticket_medio = total_pago / quantidade_pagas
    else:
        maior_venda = 0
        ticket_medio = 0

    return {
        "total_pago": total_pago,
        "maior_venda": maior_venda,
        "quantidade_pagas": quantidade_pagas,
        "ticket_medio": ticket_medio,
        "canceladas": canceladas,
        "pendentes": pendentes,
    }


def salvar_resumo(caminho_saida, resumo):
    with open(caminho_saida, "w", encoding="utf-8") as saida:
        json.dump(resumo, saida, indent=4, ensure_ascii=False)


# Execução principal
vendas = carregar_vendas("vendas.json")
resumo = calcular_resumo(vendas)
salvar_resumo("resumo_v2.json", resumo)
print(resumo)
