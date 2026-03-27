"""
Linguagem Semente Construtora - Versão 1.0
Baseada na Teoria da Semente: ε = m/9, 9 símbolos, estrutura ternária
Autor: Rogério Fernandes Mattos
Licença: MIT
"""

import json
import re
import difflib
import os

# ==================== CONFIGURAÇÃO ====================

SIMBOLOS = ['◯', '◔', '◑', '◕', '●', '▲', '▼', '◀', '▶']
INT_TO_SIMBOLO = {i: s for i, s in enumerate(SIMBOLOS)}
SIMBOLO_TO_INT = {s: i for i, s in enumerate(SIMBOLOS)}

def idx_to_simbolos(idx: int) -> str:
    """Converte índice 0-728 em tripla de símbolos"""
    a = idx // 81
    b = (idx // 9) % 9
    c = idx % 9
    return INT_TO_SIMBOLO[a] + INT_TO_SIMBOLO[b] + INT_TO_SIMBOLO[c]

def simbolos_to_idx(simbolos: str) -> int:
    """Converte tripla de símbolos em índice 0-728"""
    if len(simbolos) != 3:
        raise ValueError(f"Deve ter 3 símbolos, tem {len(simbolos)}")
    a = SIMBOLO_TO_INT[simbolos[0]]
    b = SIMBOLO_TO_INT[simbolos[1]]
    c = SIMBOLO_TO_INT[simbolos[2]]
    return a * 81 + b * 9 + c

# ==================== DICIONÁRIO ====================

def carregar_dicionario(caminho=None):
    """Carrega o dicionário de conceitos"""
    if caminho is None:
        caminho = os.path.join(os.path.dirname(__file__), 'dicionario_semente.json')
    with open(caminho, 'r', encoding='utf-8') as f:
        return json.load(f)

_DICIONARIO = None

def get_dicionario():
    global _DICIONARIO
    if _DICIONARIO is None:
        _DICIONARIO = carregar_dicionario()
    return _DICIONARIO

# ==================== ÍNDICES DE RELAÇÕES ====================

def get_indices_relacao():
    dicionario = get_dicionario()
    return [int(k) for k, v in dicionario.items() if v.get("categoria") == "relação"]

# ==================== FUZZY MATCHING ====================

def encontrar_indice(palavra: str, limite: int = 70) -> int:
    """Encontra o índice mais próximo no dicionário usando fuzzy matching"""
    palavra = palavra.lower().strip()
    dicionario = get_dicionario()
    melhor_idx = 0
    melhor_score = 0
    for idx, entry in dicionario.items():
        conceito = entry["conceito"].lower()
        score = difflib.SequenceMatcher(None, palavra, conceito).ratio() * 100
        if "sinonimos" in entry:
            for sin in entry["sinonimos"]:
                score = max(score, difflib.SequenceMatcher(None, palavra, sin.lower()).ratio() * 100)
        if score > melhor_score and score >= limite:
            melhor_score = score
            melhor_idx = int(idx)
    return melhor_idx

def codificar_frase(frase: str) -> list:
    """Codifica uma frase em português para lista de índices"""
    frase_limpa = re.sub(r'[^\w\s]', '', frase.lower())
    palavras = frase_limpa.split()
    return [encontrar_indice(p) for p in palavras]

def agrupar_em_triplas_semanticas(codigos: list) -> list:
    """Agrupa códigos em triplas [sujeito, verbo, objeto] baseado em verbos"""
    indices_relacao = get_indices_relacao()
    triplas = []
    i = 0
    while i < len(codigos):
        if codigos[i] in indices_relacao:
            sujeito = 0
            for j in range(i-1, -1, -1):
                if codigos[j] != 0:
                    sujeito = codigos[j]
                    break
            objeto = 0
            for j in range(i+1, len(codigos)):
                if codigos[j] != 0:
                    objeto = codigos[j]
                    break
            triplas.append((sujeito, codigos[i], objeto))
            i += 1
        else:
            i += 1
    return triplas

def decodificar_para_simbolos(codigos: list) -> list:
    """Decodifica lista de índices para triplas de símbolos"""
    return [idx_to_simbolos(idx) for idx in codigos]

def decodificar_para_conceitos(codigos: list) -> list:
    """Decodifica lista de índices para conceitos em português"""
    dicionario = get_dicionario()
    return [dicionario.get(str(idx), {}).get("conceito", "?") for idx in codigos]

# ==================== EXEMPLO ====================

if __name__ == "__main__":
    frases = [
        "a semente constrói a realidade",
        "o toro projeta a dualidade onda partícula",
        "a consciência é um padrão coerente de ε",
        "tudo emerge do número três"
    ]
    
    print("=== LINGUAGEM SEMENTE ===\n")
    for frase in frases:
        print(f"Frase: {frase}")
        codigos = codificar_frase(frase)
        print(f"Códigos: {codigos}")
        triplas = agrupar_em_triplas_semanticas(codigos)
        print("Triplas (sujeito, relação, objeto):")
        for s, r, o in triplas:
            s_conc = get_dicionario().get(str(s), {}).get("conceito", "?")
            r_conc = get_dicionario().get(str(r), {}).get("conceito", "?")
            o_conc = get_dicionario().get(str(o), {}).get("conceito", "?")
            print(f"  ({s_conc}, {r_conc}, {o_conc})")
        simbolos = decodificar_para_simbolos(codigos)
        print(f"Símbolos: {simbolos}")
        print(f"Total símbolos: {len(triplas) * 3}\n")