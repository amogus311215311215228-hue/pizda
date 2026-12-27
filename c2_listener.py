import socket, threading, sys

def handle(conn, addr):
    print(f"[+] {addr}")
    try:
        while True:
            cmd = input(f"{addr}> ")
            if not cmd:
                continue
            conn.sendall((cmd + "\n").encode())
            data = conn.recv(8192)
            if not data:
                break
            print(data.decode("utf-8", errors="ignore"), end="")
    except Exception as e:
        print(f"[-] {addr}: {e}")
    finally:
        conn.close()

def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 4444
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("0.0.0.0", port))
    s.listen(10)
    print(f"[*] listening :{port}")
    while True:
        conn, addr = s.accept()
        threading.Thread(target=handle, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    main()