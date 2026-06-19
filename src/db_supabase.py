from supabase import create_client, Client
from config import config

class ListaTelefoneRepository:
    def __init__(self):

        self.client: Client = create_client(config.SUPABASE_URL, config.SUPABASE_KEY)
    
  
    """Retorna a lista de contatos do banco de dados."""
    def buscar_contatos(self) -> list:
        try:
            resposta = self.client.table("lista_telefone").select("nome_contato, numero_telefone").execute()
            return resposta.data
        except Exception as erro:
            print(f"Erro ao realizar consulta: {erro}")
            return []


lista_contatos = ListaTelefoneRepository()