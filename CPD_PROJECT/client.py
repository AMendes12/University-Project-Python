"""
@file client.py

@brief Cliente RPC para comunicação com o servidor.

Este módulo implementa um cliente RPC baseado em:
- sockets TCP
- mensagens JSON

O cliente permite executar remotamente:
- procura de números primos
- Game of Life
- listagem de métodos disponíveis

A comunicação é realizada através de pedidos
JSON enviados para o servidor.
"""

import socket
import json


def rpc_call(
        method,
        params,
        host="127.0.0.1",
        port=6000
):
    """
    @brief Executa uma chamada RPC remota.

    Esta função:
    - cria um socket TCP
    - estabelece ligação ao servidor
    - envia um pedido JSON
    - recebe a resposta
    - devolve o resultado

    @param method Nome do método remoto.
    @param params Dicionário com parâmetros.
    @param host Endereço IP do servidor.
    @param port Porto TCP do servidor.

    @return Resultado devolvido pelo servidor.

    @throws RuntimeError Caso o servidor devolva erro.
    """

    # criar pedido RPC
    req = {
        "method": method,
        "params": params
    }

    # criar socket TCP
    s = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    # ligar ao servidor
    s.connect((host, port))

    # converter pedido para JSON e enviar
    s.sendall(
        json.dumps(req).encode()
    )

    # receber resposta do servidor
    data = s.recv(65536).decode()

    # fechar socket
    s.close()

    # converter JSON para dicionário Python
    resp = json.loads(data)

    # verificar erros
    if "error" in resp:
        raise RuntimeError(resp["error"])

    return resp["result"]


def main():
    """
    @brief Função principal do cliente RPC.

    Esta função apresenta um menu interativo
    que permite ao utilizador executar chamadas
    remotas para o servidor.

    Métodos disponíveis:
    - find_max_prime
    - find_max_prime_parallel
    - is_prime
    - game_of_life
    - game_of_life_parallel
    - list_methods

    @return None
    """

    while True:

        print("\nMétodos disponíveis:")
        print("find_max_prime")
        print("find_max_prime_parallel")
        print("is_prime")
        print("game_of_life")
        print("game_of_life_parallel")
        print("list_methods")
        print("quit")

        cmd = input("> ").strip()

        # ---------------------------------
        # SAIR
        # ---------------------------------

        if cmd == "quit":
            break

        # ---------------------------------
        # PRIMOS SEQUENCIAL
        # ---------------------------------

        elif cmd == "find_max_prime":

            timeout = int(
                input("timeout (s): ")
            )

            result = rpc_call(
                "find_max_prime",
                {
                    "timeout": timeout
                }
            )

            print(result)

        # ---------------------------------
        # PRIMOS PARALELO
        # ---------------------------------

        elif cmd == "find_max_prime_parallel":

            timeout = int(
                input("timeout (s): ")
            )

            workers = int(
                input("workers: ")
            )

            result = rpc_call(
                "find_max_prime_parallel",
                {
                    "timeout": timeout,
                    "workers": workers
                }
            )

            print(result)

        # ---------------------------------
        # VERIFICAR PRIMO
        # ---------------------------------

        elif cmd == "is_prime":

            n = int(
                input("n: ")
            )

            result = rpc_call(
                "is_prime",
                {
                    "n": n
                }
            )

            print(result)

        # ---------------------------------
        # GAME OF LIFE SEQUENCIAL
        # ---------------------------------

        elif cmd == "game_of_life":

            # padrão inicial simples
            grid = [
                [0, 1, 0],
                [0, 1, 0],
                [0, 1, 0],
            ]

            generations = int(
                input("generations: ")
            )

            result = rpc_call(
                "game_of_life",
                {
                    "grid": grid,
                    "generations": generations
                }
            )

            print("\nResultado:")

            for row in result:
                print(row)

        # ---------------------------------
        # GAME OF LIFE PARALELO
        # ---------------------------------

        elif cmd == "game_of_life_parallel":

            # padrão inicial simples
            grid = [
                [0, 1, 0],
                [0, 1, 0],
                [0, 1, 0],
            ]

            generations = int(
                input("generations: ")
            )

            workers = int(
                input("workers: ")
            )

            result = rpc_call(
                "game_of_life_parallel",
                {
                    "grid": grid,
                    "generations": generations,
                    "workers": workers
                }
            )

            print("\nResultado:")

            for row in result:
                print(row)

        # ---------------------------------
        # LISTAR MÉTODOS
        # ---------------------------------

        elif cmd == "list_methods":

            methods = rpc_call(
                "list_methods",
                {}
            )

            print()

            for name, info in methods.items():

                params = ", ".join(
                    info["params"]
                )

                print(f"{name}({params})")
                print(
                    f"  -> {info['description']}"
                )
                print()

        # ---------------------------------
        # COMANDO INVÁLIDO
        # ---------------------------------

        else:
            print("Comando desconhecido.")


if __name__ == "__main__":
    """
    @brief Ponto de entrada do cliente RPC.
    """

    main()