def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    for registro in faixas:
        if registro['codigo'] == codigo:
            return registro
    return None

def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    soma_minutos_restantes = 0
    for faixa in faixas:
        if not faixa['tocada']:
            soma_minutos_restantes += faixa['minutos']
    return soma_minutos_restantes


def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    texto = texto.strip()
    texto = texto.upper()
    if texto == '':
        return 'vazio'
    faixa = localizar(faixas, texto)
    if faixa:
        if faixa['tocada']:
            return 'repetida'
        else:
            faixa['tocada'] = True
    else:
        return 'inexistente'
    return "ok" 


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
# o que distingue é o codigo da faixa: if registro['codigo'] == codigo:
# 2. Total após o primeiro envio e motivo:
# 7 minutos, pq existe uma faixa com codigo D8 e ela dura 2 minutos
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
# ai seria a 1° maré da lista, a de codigo A7, pq ela aparece primeiro e buscar pelo titulo considera quem aparece primeiro a conta seria 6 minutos, pq a faixa de codigo A7 tem duração de 3 minutos
