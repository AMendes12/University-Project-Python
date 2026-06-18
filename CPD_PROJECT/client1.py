import socket
import json

def rpc_call(method, params, host="127.0.0.1", port=6000):
    req = {
        "method": method,
        "params": params
    }

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, port))
    s.sendall(json.dumps(req).encode())

    data = s.recv(65536).decode()
    s.close()

    resp = json.loads(data)
    if "error" in resp:
        raise RuntimeError(resp["error"])
    return resp["result"]

def main():
    while True:
        print("\nMétodos disponíveis: find_max_prime, is_prime, game_of_life, list_methods, quit")
        cmd = input("> ").strip()
        if cmd == "quit":
            break
        elif cmd == "find_max_prime":
            timeout = int(input("timeout (s): "))
            print(rpc_call("find_max_prime", {"timeout": timeout}))
        elif cmd == "is_prime":
            n = int(input("n: "))
            print(rpc_call("is_prime", {"n": n}))
        elif cmd == "game_of_life":
            # exemplo simples: grelha pequena hardcoded
            grid = [
                [0,1,0],
                [0,1,0],
                [0,1,0],
            ]
            generations = int(input("generations: "))
            result = rpc_call("game_of_life", {"grid": grid, "generations": generations})
            for row in result:
                print(row)
        elif cmd == "list_methods":
            methods = rpc_call("list_methods", {})
            for name, info in methods.items():
                print(f"{name}({', '.join(info['params'])}) - {info['description']}")
        else:
            print("Comando desconhecido.")

if __name__ == "__main__":
    main()