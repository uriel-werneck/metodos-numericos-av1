import pandas as pd
 

def exibir_resultados(f, raiz, iter, tol):
    imagem        = f(raiz)
    erro_absoluto = abs(imagem)
 
    df_resultado = pd.DataFrame({
        "Parâmetro": [
            "Raiz aproximada",
            "f(raiz)",
            "Erro absoluto |f(x)|",
            "Número de iterações",
            "Tolerância utilizada",
        ],
        "Valor": [
            f"{raiz:.10f}",
            f"{imagem:.4e}",
            f"{erro_absoluto:.4e}",
            str(iter),
            f"{tol:.1e}",
        ],
    })
 
    print("\n========== RESULTADOS FINAIS ==========")
    print(df_resultado.to_string(index=False))
    print("========================================")