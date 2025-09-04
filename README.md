# 🏥 Scraper FNS - Farmácia Popular

Um scraper automatizado para extrair dados da consulta FNS (Fundo Nacional de Saúde) do site do Ministério da Saúde, especificamente para dados de Farmácia Popular.

## 📋 Descrição

Este scraper automatiza a extração de dados da consulta FNS, permitindo capturar todos os registros paginados (até 17.000+ registros) de uma única vez, salvando os dados em formato CSV.

## ✨ Funcionalidades

- ✅ **Preenchimento automático de filtros** (ano, mês, tipo de consulta, programa, estado, município)
- ✅ **Paginação automática** através de todas as páginas (até 108 páginas)
- ✅ **Salvamento periódico** a cada 10 páginas para evitar perda de dados
- ✅ **Progresso em tempo real** mostrando registros capturados
- ✅ **Tratamento robusto de erros** com múltiplas estratégias de clique
- ✅ **Detecção automática de modais** interferentes
- ✅ **Arquivo CSV final** com todos os dados extraídos

## 🛠️ Pré-requisitos

### Python 3.7+
```bash
python --version
```

### Dependências
```bash
pip install -r requirements.txt
```

## 📦 Instalação

1. **Clone ou baixe o projeto:**
```bash
git clone <url-do-repositorio>
cd scraper
```

2. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

3. **Execute o scraper:**
```bash
python scraper.py
```

## ⚙️ Configuração

### Parâmetros de Busca

Edite as variáveis no início do arquivo `scraper.py`:

```python
# Parâmetros de busca
ANO = 2025                    # Ano da consulta
MES = 6                       # Mês (1-12)
UF = "SANTA CATARINA"         # Estado (nome completo)
TIPO = "Outros Pagamentos"    # Tipo de consulta
PROGRAMA = "FARMACIA POPULAR" # Programa (em maiúsculas)
```

### Estados Disponíveis

Use o nome completo do estado:
- `"ACRE"`
- `"ALAGOAS"`
- `"AMAPA"`
- `"AMAZONAS"`
- `"BAHIA"`
- `"CEARA"`
- `"DISTRITO FEDERAL"`
- `"ESPIRITO SANTO"`
- `"GOIAS"`
- `"MARANHAO"`
- `"MATO GROSSO"`
- `"MATO GROSSO DO SUL"`
- `"MINAS GERAIS"`
- `"PARA"`
- `"PARAIBA"`
- `"PARANA"`
- `"PERNAMBUCO"`
- `"PIAUI"`
- `"RIO DE JANEIRO"`
- `"RIO GRANDE DO NORTE"`
- `"RIO GRANDE DO SUL"`
- `"RONDONIA"`
- `"RORAIMA"`
- `"SANTA CATARINA"`
- `"SAO PAULO"`
- `"SERGIPE"`
- `"TOCANTINS"`

### Tipos de Consulta Disponíveis

- `"Fundo a Fundo"`
- `"Outros Pagamentos"`

### Programas Disponíveis

- `"CONSELHOS"`
- `"CONTRATO DE GESTÃO"`
- `"CONTRATOS ADMINISTRATIVOS"`
- `"DEMANDAS JUDICIAIS"`
- `"FARMACIA POPULAR"`
- `"ORGANISMOS INTERNACIONAIS"`
- `"TRANSFERÊNCIAS A ÓRGÃOS FEDERAIS"`

## 🚀 Como Usar

### 1. Configurar Parâmetros
Edite as variáveis no início do arquivo `scraper.py` conforme seus dados desejados.

### 2. Executar o Scraper
```bash
python scraper.py
```

### 3. Acompanhar o Progresso
O scraper mostrará o progresso em tempo real:
```
🔍 Accessing website...
📝 Filling filters...
  Selecting '2025' from dropdown...
  ✓ Selected '2025' using label
  Selecting 'Junho' from dropdown...
  ✓ Selected 'Junho' using label
  ...
📊 Total rows scraped so far: 1000
💾 Progress saved: 1000 rows
```

### 4. Aguardar Conclusão
O processo pode levar alguns minutos dependendo da quantidade de dados.

## 📁 Estrutura de Arquivos

```
scraper/
├── scraper.py              # Script principal
├── requirements.txt        # Dependências Python
├── README.md              # Este arquivo
└── data/                  # Pasta criada automaticamente
    └── fns_farmacia_popular_SANTA CATARINA_2025-06.csv
```

## 📊 Saída

### Arquivo CSV
O arquivo será salvo em:
```
data/fns_{programa}_{estado}_{ano}-{mes}.csv
```

### Colunas do CSV
- **Nome da Entidade**: Nome da farmácia/entidade
- **UF**: Unidade Federativa
- **Município**: Cidade
- **CPF/CNPJ**: Documento de identificação
- **Ações**: Ações disponíveis

### Exemplo de Saída
```csv
Nome da Entidade,UF,Município,CPF/CNPJ,Ações
FARMACIA POPULAR CENTRO,SC,FLORIANOPOLIS,12.345.678/0001-90,Ver Detalhes
FARMACIA POPULAR NORTE,SC,JOINVILLE,98.765.432/0001-10,Ver Detalhes
...
```

## 🔧 Solução de Problemas

### Erro de Dependências
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Erro de Timeout
O scraper tem timeouts configurados. Se houver problemas de conexão, aguarde e tente novamente.

### Modal Interferindo
O scraper detecta e fecha automaticamente modais que interferem na navegação.

### Poucos Registros Capturados
Verifique se:
- O estado está correto (nome completo)
- O programa está em maiúsculas
- O tipo de consulta está correto

## 📈 Estatísticas de Performance

- **Tempo médio**: 5-10 minutos para ~1.000 registros
- **Páginas por minuto**: ~10-15 páginas
- **Registros por página**: 10 registros
- **Salvamento automático**: A cada 10 páginas

## 🛡️ Recursos de Segurança

- **Salvamento periódico**: Dados salvos a cada 10 páginas
- **Tratamento de erros**: Múltiplas tentativas de clique
- **Detecção de modais**: Fechamento automático de interferências
- **Timeout configurável**: Evita travamentos

## 📝 Logs e Debugging

O scraper fornece logs detalhados:
- ✅ Sucessos (verde)
- ⚠️ Avisos (amarelo)
- ❌ Erros (vermelho)
- 📊 Progresso (azul)

## 🤝 Contribuição

Para contribuir com melhorias:
1. Faça um fork do projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Abra um Pull Request

## 📄 Licença

Este projeto é de uso livre para fins educacionais e de pesquisa.

## 🆘 Suporte

Em caso de problemas:
1. Verifique se todas as dependências estão instaladas
2. Confirme se os parâmetros estão corretos
3. Verifique a conexão com a internet
4. Consulte os logs de erro para mais detalhes

## 🎯 Exemplo de Uso Completo

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Editar parâmetros no scraper.py
# ANO = 2025
# MES = 6
# UF = "SANTA CATARINA"
# TIPO = "Outros Pagamentos"
# PROGRAMA = "FARMACIA POPULAR"

# 3. Executar
python scraper.py

# 4. Aguardar conclusão
# ✅ Scraping completed successfully!
# 📁 File saved to: /home/user/scraper/data/fns_farmacia_popular_SANTA CATARINA_2025-06.csv
# 📊 Total records scraped: 1073 rows
```

---

**Desenvolvido para automatizar a extração de dados da consulta FNS do Ministério da Saúde.**
