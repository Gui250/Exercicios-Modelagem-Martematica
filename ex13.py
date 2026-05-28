from loguru import logger


# Configura o arquivo onde os logs serão salvos 
logger.add(    
    "logs.log",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
    level="INFO",
    rotation="500 KB",
    encoding="utf-8"
)

# Logs do tipo INFO
logger.info("Sistema iniciado com sucesso.")

# Logs do tipo WARNING
logger.warning("Uso de memória acima do esperado.")

# Logs do tipo ERROR
logger.error("Falha ao conectar ao banco de dados.")