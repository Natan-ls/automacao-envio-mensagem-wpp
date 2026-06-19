import os
import sys
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

class Config:

    # Configurações Supabase
    SUPABASE_URL = os.getenv("SUPABASE_URL")
    SUPABASE_KEY = os.getenv("SUPABASE_KEY")

    # Configurações Z-API
    ZAPI_INSTANCE = os.getenv("ZAPI_INSTANCE")
    ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")
    ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")

config = Config()

# Validação e Tratamento de Exceções
try:
    if not config.SUPABASE_URL:
        raise ValueError("Variável de ambiente SUPABASE_URL ausente no arquivo .env!")
    
    if not config.SUPABASE_KEY:
        raise ValueError("Variável de ambiente SUPABASE_KEY ausente no arquivo .env!")
    
    if not config.ZAPI_INSTANCE:
        raise ValueError("Variável de ambiente ZAPI_INSTANCE ausente no arquivo .env!")
        
    if not config.ZAPI_TOKEN:
        raise ValueError("Variável de ambiente ZAPI_TOKEN ausente no arquivo .env!")

    if not config.ZAPI_CLIENT_TOKEN:
        raise ValueError("Variável de ambiente ZAPI_CLIENT_TOKEN ausente no arquivo .env!")

except ValueError as erro:
    print(f"\nErro: {erro}")
    sys.exit(1)