"""
Teste de Frases - Linguagem Semente Construtora
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from linguagem_semente import (
    codificar_frase, 
    agrupar_em_triplas_semanticas, 
    decodificar_para_simbolos,
    get_dicionario
)

print("=== TESTE DE FRASES - LINGUAGEM SEMENTE ===\n")

frases = [
    "a semente constrói a realidade",
    "o toro projeta a dualidade onda partícula",
    "a consciência é um padrão coerente de ε",
    "tudo emerge do número três"
]

dicionario = get_dicionario()

for i, frase in enumerate(frases, 1):
    print(f"{i}. Frase: {frase}")
    
    codigos = codificar_frase(frase)
    triplas = agrupar_em_triplas_semanticas(codigos)
    simbolos = decodificar_para_simbolos(codigos)
    
    print(f"   Códigos: {codigos}")
    print(f"   Triplas formadas:")
    for s, r, o in triplas:
        s_conc = dicionario.get(str(s), {}).get("conceito", "?")
        r_conc = dicionario.get(str(r), {}).get("conceito", "?")
        o_conc = dicionario.get(str(o), {}).get("conceito", "?")
        print(f"     ({s_conc}, {r_conc}, {o_conc})")
    
    print(f"   Símbolos ternários: {simbolos}")
    print(f"   Total de símbolos: {len(triplas) * 3}")
    print("-" * 60)