# 🏥 Configuração de Exemplo - Scraper FNS
# Copie este arquivo para config.py e edite conforme necessário

# =============================================================================
# PARÂMETROS DE BUSCA - Edite conforme seus dados desejados
# =============================================================================

# Ano da consulta (ex: 2025, 2024, 2023...)
ANO = 2025

# Mês da consulta (1-12)
# 1=Janeiro, 2=Fevereiro, 3=Março, 4=Abril, 5=Maio, 6=Junho
# 7=Julho, 8=Agosto, 9=Setembro, 10=Outubro, 11=Novembro, 12=Dezembro
MES = 6

# Estado (use o nome completo em maiúsculas)
UF = "SANTA CATARINA"

# Tipo de consulta
TIPO = "Outros Pagamentos"  # ou "Fundo a Fundo"

# Programa (use em maiúsculas, sem acentos)
PROGRAMA = "FARMACIA POPULAR"

# =============================================================================
# CONFIGURAÇÕES AVANÇADAS (opcional)
# =============================================================================

# Timeout para operações (em milissegundos)
TIMEOUT = 15000

# Intervalo entre páginas (em milissegundos)
PAGE_INTERVAL = 3000

# Salvar progresso a cada N páginas
SAVE_INTERVAL = 10

# =============================================================================
# ESTADOS DISPONÍVEIS
# =============================================================================
ESTADOS_DISPONIVEIS = [
    "ACRE",
    "ALAGOAS", 
    "AMAPA",
    "AMAZONAS",
    "BAHIA",
    "CEARA",
    "DISTRITO FEDERAL",
    "ESPIRITO SANTO",
    "GOIAS",
    "MARANHAO",
    "MATO GROSSO",
    "MATO GROSSO DO SUL",
    "MINAS GERAIS",
    "PARA",
    "PARAIBA",
    "PARANA",
    "PERNAMBUCO",
    "PIAUI",
    "RIO DE JANEIRO",
    "RIO GRANDE DO NORTE",
    "RIO GRANDE DO SUL",
    "RONDONIA",
    "RORAIMA",
    "SANTA CATARINA",
    "SAO PAULO",
    "SERGIPE",
    "TOCANTINS"
]

# =============================================================================
# TIPOS DE CONSULTA DISPONÍVEIS
# =============================================================================
TIPOS_DISPONIVEIS = [
    "Fundo a Fundo",
    "Outros Pagamentos"
]

# =============================================================================
# PROGRAMAS DISPONÍVEIS
# =============================================================================
PROGRAMAS_DISPONIVEIS = [
    "CONSELHOS",
    "CONTRATO DE GESTÃO",
    "CONTRATOS ADMINISTRATIVOS",
    "DEMANDAS JUDICIAIS",
    "FARMACIA POPULAR",
    "ORGANISMOS INTERNACIONAIS",
    "TRANSFERÊNCIAS A ÓRGÃOS FEDERAIS"
]

# =============================================================================
# EXEMPLOS DE CONFIGURAÇÃO
# =============================================================================

# Exemplo 1: Farmácia Popular em São Paulo - Janeiro 2025
# ANO = 2025
# MES = 1
# UF = "SAO PAULO"
# TIPO = "Outros Pagamentos"
# PROGRAMA = "FARMACIA POPULAR"

# Exemplo 2: Contratos Administrativos no Rio de Janeiro - Março 2025
# ANO = 2025
# MES = 3
# UF = "RIO DE JANEIRO"
# TIPO = "Fundo a Fundo"
# PROGRAMA = "CONTRATOS ADMINISTRATIVOS"

# Exemplo 3: Demandas Judiciais em Minas Gerais - Dezembro 2024
# ANO = 2024
# MES = 12
# UF = "MINAS GERAIS"
# TIPO = "Outros Pagamentos"
# PROGRAMA = "DEMANDAS JUDICIAIS"
