import re
from db_supabase import lista_contatos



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
        numero_telefone = contato.get("numero_telefone")
        
        
        if nome_contato and numero_telefone:

            data = {'nome_contato': nome_contato,
                    'numero_telefone': numero_telefone,
                    'mensagem': f"Olá, {nome_contato} tudo bem com você?"}

            print(data)



if __name__ == "__main__":
    main()