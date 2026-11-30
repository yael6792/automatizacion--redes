import socket
import time

HOST = "192.168.20.1"  
PORT = 23
PASSWORD = "cisco"    
ENABLE_PASS = "cisco123" 

NEW_HOSTNAME = "R2-LAN"
LAN_INTERFACE = "GigabitEthernet0/1"
LAN_IP_CMD = "ip address 192.168.20.1 255.255.255.0"
DESCRIPTION = "Red LAN - Switch y PC"


def send_cmd(sock, cmd, wait=1.0):
    sock.sendall((cmd + "\n").encode("ascii"))
    time.sleep(wait)
    chunks = []
    sock.settimeout(0.5)
    while True:
        try:
            data = sock.recv(4096)
            if not data:
                break
            chunks.append(data)
        except socket.timeout:
            break
    return b"".join(chunks).decode("utf-8", errors="ignore")


def main():
    output = []
    with socket.create_connection((HOST, PORT), timeout=5) as sock:
        time.sleep(1)
        output.append(send_cmd(sock, PASSWORD, wait=0.8))

        output.append(send_cmd(sock, "enable", wait=0.6))
        output.append(send_cmd(sock, ENABLE_PASS, wait=0.8))

        commands = [
            "terminal length 0",
            "configure terminal",
            f"hostname {NEW_HOSTNAME}",
            f"interface {LAN_INTERFACE}",
            f"description {DESCRIPTION}",
            LAN_IP_CMD,
            "no shutdown",
            "end",
            f"show running-config interface {LAN_INTERFACE}",
            "show ip interface brief",
        ]

        for cmd in commands:
            output.append(send_cmd(sock, cmd, wait=0.8))

        output.append(send_cmd(sock, "exit", wait=0.5))

    print("".join(output))


if __name__ == "__main__":
    main()