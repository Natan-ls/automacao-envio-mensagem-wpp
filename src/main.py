import re
from db_supabase import lista_contatos

def formatar_numero_telefone(telefone: str):
    """
    Limpa um número de telefone e o formata para o padrão da Z-API (55 + DDD + Numero).
    Retorna None se o número for inválido.
    """
    if not telefone:
        return None

    # Remove tudo o que não for dígito (espaços, hifens, parênteses, sinal de +)
    apenas_numeros = re.sub(r'\D', '', str(telefone))
    tamanho = len(apenas_numeros)

    if tamanho >= 10 and tamanho <= 11:
        # Adiciona o "55"
        return f"55{apenas_numeros}"
    
    elif tamanho >= 12 and tamanho <= 13 and apenas_numeros.startswith("55"):
        # Número já possui o "55" no início
        return apenas_numeros
    
    else:
        # Número fora do padrão (muito curto ou muito longo)
        return None

def main():
    print("Iniciando rotina de processamento de contatos...\n")
    
    # Busca os contatos através do repositório
    contatos = lista_contatos.buscar_contatos()
    
    if not contatos:
        print("Nenhum contato encontrado no banco de dados.")
        return

    # Processa e valida cada contato
    for contato in contatos:
        nome_contato = contato.get("nome_contato", "Sem Nome")
        numero = contato.get("numero_telefone")
        
        numero_telefone = formatar_numero_telefone(numero)

        if nome_contato and numero_telefone:

            data = {'nome_contato': nome_contato,
                    'numero_telefone': numero_telefone,
                    'mensagem': f"Olá, {nome_contato} tudo bem com você?"}

            print(data)
        
        else:
            print(f"Número telefone inválido: {numero}")



if __name__ == "__main__":
    main()