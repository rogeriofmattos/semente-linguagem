"""
Teste com Parágrafo - Linguagem Semente Construtora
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

print("=== TESTE COM PARÁGRAFO - LINGUAGEM SEMENTE ===\n")

paragrafo = (
    "A Teoria da Semente Construtora propõe que o número 3 é o bloco fundamental de construção da realidade. "
    "Tudo o que existe — partículas, átomos, moléculas, constantes físicas, formas geométricas, estruturas matemáticas "
    "e até mesmo a consciência — pode ser expresso por uma única equação: N = (3-1)^(9k - c/3 - 1 + ε), "
    "onde k é o ciclo, c é o construtor e ε = m/9 é a informação quântica. "
    "A estrutura subjacente é um toro T² com período 27, onde os pares (k, c) formam um espaço de 729 estados fundamentais, "
    "cada um com 9 modos internos."
)

print("Parágrafo original:")
print(paragrafo)
print("\n" + "="*80 + "\n")

codigos = codificar_frase(paragrafo)
triplas = agrupar_em_triplas_semanticas(codigos)
simbolos = decodificar_para_simbolos(codigos)

print(f"Total de palavras no parágrafo (aprox.): {len(paragrafo.split())}")
print(f"Total de códigos gerados: {len(codigos)}")
print(f"Total de triplas formadas: {len(triplas)}")
print(f"Total de símbolos ternários: {len(triplas) * 3}")

print("\nPrimeiras 8 triplas (para visualização):")
dicionario = get_dicionario()
for i, (s, r, o) in enumerate(triplas[:8]):
    s_conc = dicionario.get(str(s), {}).get("conceito", "?")
    r_conc = dicionario.get(str(r), {}).get("conceito", "?")
    o_conc = dicionario.get(str(o), {}).get("conceito", "?")
    print(f"  {i+1:2d}: ({s_conc}, {r_conc}, {o_conc})")

print("\nPrimeiros 30 símbolos ternários:")
print(" ".join(simbolos[:30]) + " ...")