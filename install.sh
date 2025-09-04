#!/bin/bash

# 🏥 Script de Instalação - Scraper FNS
# Este script instala todas as dependências necessárias

echo "🏥 Instalando Scraper FNS - Farmácia Popular"
echo "=============================================="

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Por favor, instale Python 3.7+ primeiro."
    echo "   Ubuntu/Debian: sudo apt install python3 python3-pip"
    echo "   CentOS/RHEL: sudo yum install python3 python3-pip"
    echo "   macOS: brew install python3"
    exit 1
fi

echo "✅ Python 3 encontrado: $(python3 --version)"

# Verificar se pip está instalado
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 não encontrado. Instalando..."
    python3 -m ensurepip --upgrade
fi

echo "✅ pip3 encontrado: $(pip3 --version)"

# Atualizar pip
echo "📦 Atualizando pip..."
python3 -m pip install --upgrade pip

# Instalar dependências
echo "📦 Instalando dependências..."
python3 -m pip install -r requirements.txt

# Verificar instalação
echo "🔍 Verificando instalação..."
python3 -c "import playwright; print('✅ Playwright instalado com sucesso')" 2>/dev/null || {
    echo "❌ Erro na instalação do Playwright"
    echo "   Tentando instalar novamente..."
    python3 -m pip install playwright
    python3 -m playwright install chromium
}

python3 -c "import pandas; print('✅ Pandas instalado com sucesso')" 2>/dev/null || {
    echo "❌ Erro na instalação do Pandas"
    exit 1
}

# Criar diretório de dados
echo "📁 Criando diretório de dados..."
mkdir -p data

# Tornar o script executável
chmod +x scraper.py

echo ""
echo "🎉 Instalação concluída com sucesso!"
echo ""
echo "📋 Próximos passos:"
echo "1. Edite os parâmetros no arquivo scraper.py"
echo "2. Execute: python3 scraper.py"
echo ""
echo "📖 Para mais informações, consulte o README.md"
echo ""
echo "🚀 Boa sorte com seu scraping!"
