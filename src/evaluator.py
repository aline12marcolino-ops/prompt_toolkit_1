from collections import Counter


def contar_tokens(texto):

    return len(texto.split())


def medir_acuracia(resposta, esperado):

    resposta = str(resposta).lower()
    esperado = str(esperado).lower()

    return esperado in resposta


def medir_consistencia(respostas):

    contador = Counter(respostas)

    mais_comum = contador.most_common(1)[0][1]

    return mais_comum / len(respostas)