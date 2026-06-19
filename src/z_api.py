import requests
from config import config

class ZApiService:
    def __init__(self):
        
        self.base_url = f"https://api.z-api.io/instances/{config.ZAPI_INSTANCE}/token/{config.ZAPI_TOKEN}/send-text"
        
        self.headers = {
            "Client-Token": config.ZAPI_CLIENT_TOKEN,
            "Content-Type": "application/json"
        }

    def enviar_mensagem(self, telefone: str, mensagem: str):
        """
        Envia uma mensagem de texto via Z-API.
        Retorna True se o envio for bem-sucedido e False em caso de falha.
        """
        
        # payload
        payload = {
            "phone": telefone,
            "message": mensagem
        }

        try:
            resposta = requests.post(self.base_url, headers=self.headers, json=payload)
            
            resposta.raise_for_status() 
            
            return True
            
        except requests.exceptions.RequestException as erro:
            print(f"Erro na API ao enviar para {telefone}: {erro}")
            return False

zapi_service = ZApiService()