import re
from db_supabase import lista_contatos
from z_api import zapi_service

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
    print("Iniciando rotina de envio de mensagens...\n")
    
    # Busca os contatos que estão no supabase
    contatos = lista_contatos.buscar_contatos()
    
    if not contatos:
        print("Nenhum contato encontrado no banco de dados.")
        return

    # Processa e valida cada contato
    for contato in contatos:
        numero = contato.get("numero_telefone")
        nome_contato = contato.get("nome_contato")
        
        # Tratamento para nomes nulos ou com espaços vazios
        if not nome_contato.strip():
            nome_contato = "Sem nome"
                
        numero_telefone = formatar_numero_telefone(numero)

        if nome_contato and numero_telefone:

            data = {'nome_contato': nome_contato,
                    'numero_telefone': numero_telefone,
                    'mensagem': f"Olá, {nome_contato} tudo bem com você?"}

            print(f"Enviando mensagem para {data['nome_contato']} ({data['numero_telefone']})")

            resposta = zapi_service.enviar_mensagem(data["numero_telefone"], data["mensagem"])

            if resposta:
                print("Mensagem enviada com sucesso!")

            else:
                print("Falha no envio da mensagem!")
        
        else:
            print(f"Número telefone inválido: {numero}")
    
    print("Rotina finalizada!")


if __name__ == "__main__":
    main()