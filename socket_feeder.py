import socket
import sys

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(('127.0.0.1', 9999))
server.listen(1)

print("Listening for Spark on 127.0.0.1:9999... Run your spark-submit now!")
conn, addr = server.accept()
print(f"Spark connected from {addr}! Type or paste JSON rows below and press Enter:")

try:
    for line in sys.stdin:
        conn.sendall(line.encode('utf-8'))
except KeyboardInterrupt:
    pass
finally:
    conn.close()
    server.close()
