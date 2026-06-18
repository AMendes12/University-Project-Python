"""
@file servidor.py

@brief Servidor RPC baseado em sockets TCP.

Este módulo implementa um servidor RPC que:
- recebe pedidos JSON
- executa métodos remotamente
- devolve respostas JSON
- suporta múltiplos clientes

O servidor disponibiliza operações relacionadas com:
- números primos
- Game of Life
- versões sequenciais e paralelas
"""

import socket
import json
import threading

from primos import (
    find_max_prime_sequential,
    find_max_prime_parallel,
    is_prime
)

from gameOfLife import (
    game_of_life_sequential,
    game_of_life_parallel
)


def list_methods():
    """
    @brief Lista os métodos RPC disponíveis.

    Esta função devolve:
    - nome dos métodos
    - parâmetros necessários
    - descrição das operações

    @return Dicionário com informação dos métodos.
    """

    return {

        "find_max_prime": {
            "params": ["timeout"],
            "description":
                "Procura o maior número primo "
                "em 'timeout' segundos "
                "(versão sequencial)."
        },

        "find_max_prime_parallel": {
            "params": ["timeout", "workers"],
            "description":
                "Procura o maior número primo "
                "usando múltiplos workers."
        },

        "is_prime": {
            "params": ["n"],
            "description":
                "Verifica se n é primo."
        },

        "game_of_life": {
            "params": ["grid", "generations"],
            "description":
                "Simula o Game of Life "
                "sequencialmente."
        },

        "game_of_life_parallel": {
            "params": [
                "grid",
                "generations",
                "workers"
            ],
            "description":
                "Simula o Game of Life "
                "usando múltiplos workers."
        },

        "list_methods": {
            "params": [],
            "description":
                "Lista os métodos disponíveis."
        }
    }


def validate_timeout(params):
    """
    @brief Valida o parâmetro timeout.

    O timeout:
    - deve existir
    - deve ser inteiro
    - deve ser maior que 0

    @param params Dicionário de parâmetros.

    @return Valor do timeout validado.

    @throws ValueError Caso o valor seja inválido.
    """

    if "timeout" not in params:
        raise ValueError(
            "Parâmetro 'timeout' em falta."
        )

    timeout = params["timeout"]

    if not isinstance(timeout, int):
        raise ValueError(
            "'timeout' deve ser inteiro."
        )

    if timeout <= 0:
        raise ValueError(
            "'timeout' deve ser maior que 0."
        )

    return timeout


def validate_workers(params):
    """
    @brief Valida o número de workers.

    O número de workers:
    - deve existir
    - deve ser inteiro
    - deve ser maior que 0

    @param params Dicionário de parâmetros.

    @return Número de workers validado.

    @throws ValueError Caso o valor seja inválido.
    """

    if "workers" not in params:
        raise ValueError(
            "Parâmetro 'workers' em falta."
        )

    workers = params["workers"]

    if not isinstance(workers, int):
        raise ValueError(
            "'workers' deve ser inteiro."
        )

    if workers <= 0:
        raise ValueError(
            "'workers' deve ser maior que 0."
        )

    return workers


def validate_n(params):
    """
    @brief Valida o número n.

    O número:
    - deve existir
    - deve ser inteiro
    - não pode ser negativo

    @param params Dicionário de parâmetros.

    @return Número validado.

    @throws ValueError Caso o valor seja inválido.
    """

    if "n" not in params:
        raise ValueError(
            "Parâmetro 'n' em falta."
        )

    n = params["n"]

    if not isinstance(n, int):
        raise ValueError(
            "'n' deve ser inteiro."
        )

    if n < 0:
        raise ValueError(
            "'n' não pode ser negativo."
        )

    return n


def validate_generations(params):
    """
    @brief Valida o número de gerações.

    O número de gerações:
    - deve existir
    - deve ser inteiro
    - não pode ser negativo

    @param params Dicionário de parâmetros.

    @return Número de gerações validado.

    @throws ValueError Caso o valor seja inválido.
    """

    if "generations" not in params:
        raise ValueError(
            "Parâmetro 'generations' em falta."
        )

    generations = params["generations"]

    if not isinstance(generations, int):
        raise ValueError(
            "'generations' deve ser inteiro."
        )

    if generations < 0:
        raise ValueError(
            "'generations' não pode ser negativo."
        )

    return generations


def validate_grid(params):
    """
    @brief Valida a grelha do Game of Life.

    A grelha:
    - deve existir
    - deve ser lista
    - não pode estar vazia
    - todas as linhas devem ter o mesmo tamanho
    - apenas pode conter 0 ou 1

    @param params Dicionário de parâmetros.

    @return Grelha validada.

    @throws ValueError Caso a grelha seja inválida.
    """

    if "grid" not in params:
        raise ValueError(
            "Parâmetro 'grid' em falta."
        )

    grid = params["grid"]

    if not isinstance(grid, list):
        raise ValueError(
            "'grid' deve ser uma lista."
        )

    if len(grid) == 0:
        raise ValueError(
            "'grid' não pode estar vazia."
        )

    row_size = len(grid[0])

    for row in grid:

        if not isinstance(row, list):
            raise ValueError(
                "Cada linha da grid deve ser uma lista."
            )

        if len(row) != row_size:
            raise ValueError(
                "Todas as linhas devem ter "
                "o mesmo tamanho."
            )

        for cell in row:

            if cell not in (0, 1):
                raise ValueError(
                    "A grid só pode conter 0 ou 1."
                )

    return grid


"""
@brief Tabela de métodos RPC disponíveis.

Cada entrada associa:
- nome do método RPC
- função correspondente
"""
METHODS = {

    # ---------------------------------
    # PRIMOS SEQUENCIAL
    # ---------------------------------

    "find_max_prime":
        lambda params: find_max_prime_sequential(
            validate_timeout(params)
        ),

    # ---------------------------------
    # PRIMOS PARALELO
    # ---------------------------------

    "find_max_prime_parallel":
        lambda params: find_max_prime_parallel(
            validate_timeout(params),
            validate_workers(params)
        ),

    # ---------------------------------
    # IS PRIME
    # ---------------------------------

    "is_prime":
        lambda params: is_prime(
            validate_n(params)
        ),

    # ---------------------------------
    # GAME OF LIFE SEQUENCIAL
    # ---------------------------------

    "game_of_life":
        lambda params: game_of_life_sequential(
            validate_grid(params),
            validate_generations(params)
        ),

    # ---------------------------------
    # GAME OF LIFE PARALELO
    # ---------------------------------

    "game_of_life_parallel":
        lambda params: game_of_life_parallel(
            validate_grid(params),
            validate_generations(params),
            validate_workers(params)
        ),

    # ---------------------------------
    # LIST METHODS
    # ---------------------------------

    "list_methods":
        lambda params: list_methods(),
}


def handle_client(conn, addr):
    """
    @brief Processa pedidos de um cliente.

    Esta função:
    - recebe dados do socket
    - interpreta JSON
    - executa método RPC
    - devolve resposta JSON

    Cada cliente é tratado numa thread separada.

    @param conn Socket do cliente.
    @param addr Endereço do cliente.

    @return None
    """

    try:

        # receber pedido
        data = conn.recv(65536).decode()

        if not data:
            return

        try:

            # converter JSON para dicionário
            req = json.loads(data)

            method = req.get("method")

            params = req.get("params", {})

            # verificar método
            if method not in METHODS:

                resp = {
                    "error":
                        f"Método desconhecido: {method}"
                }

            else:

                # executar método RPC
                result = METHODS[method](params)

                resp = {
                    "result": result
                }

        except Exception as e:

            # devolver erro
            resp = {
                "error": str(e)
            }

        # enviar resposta JSON
        conn.sendall(
            json.dumps(resp).encode()
        )

    finally:

        # fechar ligação
        conn.close()


def start_server(
        host="127.0.0.1",
        port=6000
):
    """
    @brief Inicia o servidor RPC.

    O servidor:
    - cria socket TCP
    - fica à escuta
    - aceita clientes
    - cria uma thread por cliente

    @param host Endereço IP do servidor.
    @param port Porto TCP do servidor.

    @return None
    """

    # criar socket TCP
    s = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    # associar socket ao endereço
    s.bind((host, port))

    # ativar modo servidor
    s.listen(5)

    print(
        f"Servidor RPC à escuta "
        f"em {host}:{port}..."
    )

    # aceitar clientes continuamente
    while True:

        conn, addr = s.accept()

        # criar thread para cliente
        t = threading.Thread(
            target=handle_client,
            args=(conn, addr),
            daemon=True
        )

        t.start()


if __name__ == "__main__":
    """
    @brief Ponto de entrada do servidor RPC.
    """

    start_server()