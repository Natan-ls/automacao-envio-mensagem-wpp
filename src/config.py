import os
import sys
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

class Config:

    # Configurações Supabase
    SUPABASE_URL = os.getenv("SUPABASE_URL")
    SUPABASE_KEY = os.getenv("SUPABASE_KEY")


config = Config()

# Validação e Tratamento de Exceções
try:
    if not config.SUPABASE_URL:
        raise ValueError("Variável de ambiente SUPABASE_URL ausente no arquivo .env!")
    
    if not config.SUPABASE_KEY:
        raise ValueError("Variável de ambiente SUPABASE_KEY ausente no arquivo .env!")
    

except ValueError as erro:
    print(f"\nErro: {erro}")
    sys.exit(1)