tarefas = [

    {
        "nome": "classificacao_sentimento",

        "tipo": "classificacao",

        "instrucao": """
Classifique o sentimento como:
POSITIVO, NEGATIVO, NEUTRO ou MISTO.
""",

        "formato_output": """
Responda apenas com a classificação.
""",

        "exemplos_fewshot": [

            {
                "input": "Produto excelente",
                "output": "POSITIVO"
            },

            {
                "input": "Produto horrível",
                "output": "NEGATIVO"
            }
        ],

        "passos_cot": [

            "Identifique palavras positivas",
            "Identifique palavras negativas",
            "Compare os sentimentos",
            "Classifique"
        ],

        "persona": "Você é especialista em análise de sentimentos."
    },

    {
        "nome": "extracao_dados",

        "tipo": "extracao",

        "instrucao": """
Extraia produto, preço e defeito.
""",

        "formato_output": """
Responda em JSON.
""",

        "exemplos_fewshot": [

            {
                "input": "Notebook Dell de R$3500 com tela quebrada",

                "output": """
{
    "produto": "Notebook Dell",
    "preco": "R$3500",
    "defeito": "tela quebrada"
}
"""
            }
        ],

        "passos_cot": [

            "Identifique produto",
            "Identifique preço",
            "Identifique defeito"
        ],

        "persona": "Você é especialista em extração de dados."
    },

    {
        "nome": "sumarizacao_review",

        "tipo": "sumarizacao",

        "instrucao": """
Resuma o texto em até 2 linhas.
""",

        "formato_output": """
Resumo curto.
""",

        "exemplos_fewshot": [

            {
                "input": "Produto chegou rápido e funciona bem.",

                "output": "Cliente satisfeito com entrega e funcionamento."
            }
        ],

        "passos_cot": [

            "Leia o texto",
            "Identifique os pontos principais",
            "Faça resumo curto"
        ],

        "persona": "Você é especialista em resumos."
    }
]