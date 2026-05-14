def montar_prompt(instrucao, contexto, input_dados, formato_output):

    if not instrucao or not input_dados:
        raise ValueError("Prompt inválido")

    prompt = f"""
INSTRUÇÃO:
{instrucao}

CONTEXTO:
{contexto}

ENTRADA:
{input_dados}

FORMATO DA RESPOSTA:
{formato_output}
"""

    return prompt


def adicionar_exemplos(prompt, exemplos):

    texto = ""

    for ex in exemplos:

        texto += f"""
Input:
{ex['input']}

Output:
{ex['output']}
"""

    return texto + "\n" + prompt


def adicionar_cot(prompt, passos):

    passos_texto = "\n".join(passos)

    return f"""
Resolva passo a passo:

{passos_texto}

{prompt}
"""