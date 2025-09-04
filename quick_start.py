#!/usr/bin/env python3
"""
🏥 Quick Start - Scraper FNS
Script de exemplo para uso rápido do scraper
"""

import asyncio
from scraper import run

def main():
    """
    Função principal para execução rápida
    """
    print("🏥 Scraper FNS - Quick Start")
    print("============================")
    print()
    print("📋 Configuração atual:")
    print("   • Ano: 2025")
    print("   • Mês: Junho (6)")
    print("   • Estado: Santa Catarina")
    print("   • Tipo: Outros Pagamentos")
    print("   • Programa: Farmácia Popular")
    print()
    print("🚀 Iniciando scraping...")
    print()
    
    try:
        # Executar o scraper
        asyncio.run(run())
        print()
        print("✅ Scraping concluído com sucesso!")
        print("📁 Verifique o arquivo CSV na pasta 'data/'")
        
    except KeyboardInterrupt:
        print()
        print("⚠️ Scraping interrompido pelo usuário")
        
    except Exception as e:
        print()
        print(f"❌ Erro durante o scraping: {e}")
        print("📖 Consulte o README.md para solução de problemas")

if __name__ == "__main__":
    main()
