def bisseccao(f, a, b, tol, max_iter):
    # Verifica se há mudança de sinal no intervalo
    if f(a) * f(b) >= 0:
        raise ValueError('f(a) e f(b) devem ter sinais opostos')

    print(f'{"Iter":>4}  {"a":>10}  {"b":>10}  {"c":>10}  {"f(c)":>12}')
    for i in range(1, max_iter + 1):
        c  = (a + b) / 2
        fc = f(c)
        print(f'{i:>4}  {a:>10.6f}  {b:>10.6f}  {c:>10.6f}  {fc:>12.6e}')

        # Verifica a convergência
        if abs(fc) < tol or (b - a) / 2 < tol:
            print(f'Convergência atingida em {i} iterações.')
            return c, i

        # Atualiza o intervalo
        if f(a) * fc < 0:
            b = c
        else:
            a = c

    print('Número máximo de iterações atingido.')
    return (a + b) / 2, max_iter


def falsa_posicao(f, a, b, tol, max_iter):
    if f(a) * f(b) >= 0:
        raise ValueError('f(a) e f(b) devem ter sinais opostos.')
 
    print(f'{"Iter":>4}  {"a":>10}  {"b":>10}  {"c":>10}  {"f(c)":>12}')
    for i in range(1, max_iter + 1):
        # Calcula o ponto de falsa posição
        fa = f(a)
        fb = f(b)
        c  = (a * fb - b * fa) / (fb - fa)
        fc = f(c)
        print(f'{i:>4}  {a:>10.6f}  {b:>10.6f}  {c:>10.6f}  {fc:>12.6e}')
 
        # Verifica a convergência
        if abs(fc) < tol:
            print(f'Convergência atingida em {i} iterações.')
            return c, i
 
        # Atualiza o intervalo
        if fa * fc < 0:
            b = c
        else:
            a = c
 
    print('Número máximo de iterações atingido.')
    return c, max_iter  # Retorna max_iter quando não converge


def ponto_fixo(phi, x0, tol, max_iter):
    print(f'{"Iter":>4}  {"x":>12}  {"phi(x)":>12}  {"|x - phi(x)|":>14}')
    x = x0
    for i in range(1, max_iter + 1):
        x_novo = phi(x)
        erro   = abs(x_novo - x)
        print(f'{i:>4}  {x:>12.8f}  {x_novo:>12.8f}  {erro:>14.4e}')
 
        # Verifica convergência
        if erro < tol:
            print(f'Convergência atingida em {i} iterações.')
            return x_novo, i
 
        x = x_novo
 
    # Se chegou aqui, não convergiu
    print('Número máximo de iterações atingido.')
    return x, max_iter


def newton_raphson(f, x0, tol, max_iter, df=None):
    # Suporta chamada com df: newton_raphson(f, df, x0, tol, max_iter)
    if callable(x0) and not callable(tol):
        df, x0, tol, max_iter = x0, tol, max_iter, df
    print(f'{"Iter":>4}  {"x":>12}  {"f(x)":>12}  {"f\'(x)":>12}  {"dx":>12}')
    x = x0
    for i in range(1, max_iter + 1):
        fx = f(x)
 
        # Cálculo da derivada (analítica ou diferença finita centrada)
        if df is not None:
            dfx = df(x)
        else:
            h   = 1e-8  # passo para diferença finita
            dfx = (f(x + h) - f(x - h)) / (2 * h)  # diferença centrada
 
        # Verifica se a derivada é muito pequena
        if abs(dfx) < 2.2e-16:
            raise ValueError('Derivada muito próxima de zero.')
 
        x_novo = x - fx / dfx
        erro   = abs(x_novo - x)
        print(f'{i:>4}  {x:>12.8f}  {fx:>+12.4e}  {dfx:>+12.4e}  {erro:>12.4e}')
 
        # Verifica convergência
        if abs(fx) < tol or erro < tol:
            print(f'Convergência atingida em {i} iterações.')
            return x_novo, i
 
        x = x_novo
 
    # Se chegou aqui, não convergiu
    print('Número máximo de iterações atingido.')
    return x, max_iter


def secante(f, x0, x1, tol, max_iter):
    print(f'{"Iter":>4}  {"x":>12}  {"f(x)":>12}  {"Erro":>12}')
    x_ant   = x0
    x_atual = x1
    for i in range(1, max_iter + 1):
        f_ant   = f(x_ant)
        f_atual = f(x_atual)
 
        # Verifica se a diferença é muito pequena (evita divisão por zero)
        if abs(f_atual - f_ant) < 2.2e-16:
            raise ValueError('Diferença entre valores muito pequena.')
 
        # Fórmula da secante
        x_prox = x_atual - f_atual * (x_atual - x_ant) / (f_atual - f_ant)
        erro   = abs(x_prox - x_atual)
        print(f'{i:>4}  {x_atual:>12.8f}  {f_atual:>+12.4e}  {erro:>12.4e}')
 
        # Verifica convergência
        if abs(f(x_prox)) < tol or erro < tol:
            print(f'Convergência atingida em {i} iterações.')
            return x_prox, i
 
        # Atualiza para próxima iteração
        x_ant   = x_atual
        x_atual = x_prox
 
    # Se chegou aqui, não convergiu
    print('Número máximo de iterações atingido.')
    return x_atual, max_iter