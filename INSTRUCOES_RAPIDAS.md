# 🚀 Instruções Rápidas - Scraper FNS

## ⚡ Uso Super Rápido (3 passos)

### 1️⃣ Instalar
```bash
chmod +x install.sh
./install.sh
```

### 2️⃣ Configurar
Edite as primeiras linhas do `scraper.py`:
```python
ANO = 2025
MES = 6
UF = "SANTA CATARINA"
TIPO = "Outros Pagamentos"
PROGRAMA = "FARMACIA POPULAR"
```

### 3️⃣ Executar
```bash
python3 scraper.py
```

## 🎯 Resultado
- ✅ Arquivo CSV com todos os dados
- ✅ Pasta `data/` criada automaticamente
- ✅ Progresso em tempo real
- ✅ Salvamento automático a cada 10 páginas

## 📋 Estados Disponíveis
```
ACRE, ALAGOAS, AMAPA, AMAZONAS, BAHIA, CEARA, DISTRITO FEDERAL,
ESPIRITO SANTO, GOIAS, MARANHAO, MATO GROSSO, MATO GROSSO DO SUL,
MINAS GERAIS, PARA, PARAIBA, PARANA, PERNAMBUCO, PIAUI,
RIO DE JANEIRO, RIO GRANDE DO NORTE, RIO GRANDE DO SUL,
RONDONIA, RORAIMA, SANTA CATARINA, SAO PAULO, SERGIPE, TOCANTINS
```

## 🔧 Programas Disponíveis
```
CONSELHOS, CONTRATO DE GESTÃO, CONTRATOS ADMINISTRATIVOS,
DEMANDAS JUDICIAIS, FARMACIA POPULAR, ORGANISMOS INTERNACIONAIS,
TRANSFERÊNCIAS A ÓRGÃOS FEDERAIS
```

## ⚠️ Importante
- Use nomes **COMPLETOS** e em **MAIÚSCULAS**
- Sem acentos (ex: "SAO PAULO", não "São Paulo")
- Aguarde alguns minutos para completar
- Verifique a pasta `data/` para o arquivo CSV

## 🆘 Problemas?
1. **Erro de dependências**: Execute `./install.sh`
2. **Poucos registros**: Verifique se o estado está correto
3. **Travou**: Aguarde ou reinicie o script
4. **Mais ajuda**: Consulte o `README.md` completo

---
**🎉 Pronto! Seu scraper está funcionando!**
