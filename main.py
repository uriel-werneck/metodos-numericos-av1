import numpy as np
from display import exibir_resultados
from metodos import bisseccao, falsa_posicao, ponto_fixo, newton_raphson, secante
 

# ── Definição das funções ──────────────────────────────────────────────────────
f   = lambda x: np.exp(-x**2) - np.cos(x)
# f = lambda x: x**3 - x - 1


# ── Dados iniciais — Função 1 ──────────────────────────────────────────────────
a        = 1      # Extremidade esquerda
b        = 2      # Extremidade direita
tol      = 1e-4   # Tolerância para a primeira função
max_iter = 100    # Máximo de iterações
phi      = lambda x: np.cos(x) - np.exp(-x**2) + x  # Função phi (para MPF)
# df     = lambda x: -2*x * np.exp(-x**2) + np.sin(x) # Derivada (para newton)
x0       = 1.5    # Chute inicial (para MPF e de newton)
# x0    = 1       # Chute inicial (para método da secante)
x1       = 2      # Chute inicial (para método da secante)


# ── Dados iniciais — Função 2 ──────────────────────────────────────────────────
# a = 1; b = 2; tol = 1e-6; max_iter = 100
# phi = lambda x: (x + 1)**(1/3)   # Função phi (para MPF)
df  = lambda x: 3*x**2 - 1         # Derivada da função (para método de newton)
# x0 = 1    # Chute inicial (para MPF)
# x0 = 0    # Chute inicial (para método de newton e da secante)
# x1 = 0.5  # Chute inicial (para método da secante)


# ── Execução ───────────────────────────────────────────────────────────────────
print("Bisecção");        raiz, iter = bisseccao(f, a, b, tol, max_iter)
# print("Falsa Posição");   raiz, iter = falsa_posicao(f, a, b, tol, max_iter)
# print("Ponto Fixo");      raiz, iter = ponto_fixo(phi, x0, tol, max_iter)
# print("Newton-Raphson");  raiz, iter = newton_raphson(f, df, x0, tol, max_iter)
# print("Secante");         raiz, iter = secante(f, x0, x1, tol, max_iter)


# Executa o código
if __name__ == "__main__":
    exibir_resultados(f, raiz, iter, tol)