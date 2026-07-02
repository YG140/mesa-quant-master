from pathlib import Path

# Pasta raiz do projeto
ROOT_DIR = Path(__file__).resolve().parent.parent

# Diretórios
DATABASE_DIR = ROOT_DIR / "database"
LOG_DIR = ROOT_DIR / "logs"
EXPORT_DIR = ROOT_DIR / "exports"
ASSETS_DIR = ROOT_DIR / "assets"

# Criar diretórios automaticamente
DATABASE_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)
EXPORT_DIR.mkdir(exist_ok=True)
ASSETS_DIR.mkdir(exist_ok=True)

# Banco de Dados
DATABASE_PATH = DATABASE_DIR / "carteira.db"

# Cache
CACHE_TTL = 300  # segundos

# Scanner
MIN_DY = 6.0
MAX_PL = 15.0
MAX_PVP = 1.5
MIN_ROE = 15.0

# Aplicação
APP_NAME = "Mesa Quant Master"
APP_VERSION = "1.0 Alpha"