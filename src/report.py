import pandas as pd


def gerar_tabela(resultados):

    df = pd.DataFrame(resultados)

    print(df)

    df.to_csv(
        "output/resultados.csv",
        index=False
    )

    return df