import numpy as np
import matplotlib.pyplot as plt


# define as funções
def f(x):
    return (np.exp(-x**2) - np.cos(x))

def g(x):
    return x**3 - x - 1


# define valores para x
a, b = 0, 2
x = np.linspace(a, b, 400)


# calcula os valores de f(x) e g(x)
f1 = f(x)
f2 = g(x)


graph_info = [
    (f1, r'$f_1(x) = e^{-x^2} - \cos(x)$', '#3266ad', 'grafico_f1.png'),
    (f2, r'$f_2(x) = x^3 - x - 1$',         '#c94f3a', 'grafico_f2.png'),
]


for func, label, color, name in graph_info:
    plt.figure()
    plt.plot(x, func, color=color, label=label)
    plt.axhline(0, color='black', linewidth=0.8, linestyle='--', alpha=0.5)
    plt.axvline(a, b, alpha=0.06, color=color)  # y-axis
    plt.xlim(a, b)
    plt.xlabel('x', fontsize=12)
    plt.ylabel('f(x)', fontsize=12)
    plt.legend(fontsize=11)
    plt.title(label)
    plt.grid(True, linewidth=0.5, alpha=0.4)
    plt.show()