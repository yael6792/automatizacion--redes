import socket
import time

HOST = "192.168.30.1"  
PORT = 23
PASSWORD = "cisco"   
ENABLE_PASS = "cisco123"  

NEW_HOSTNAME = "R3-Core"
LAN1_IF = "GigabitEthernet0/1"
LAN1_IP_CMD = "ip address 192.168.30.1 255.255.255.0"
LAN1_DESC = "Segmento LAN 1"

LAN2_IF = "GigabitEthernet0/2"
LAN2_IP_CMD = "ip address 192.168.40.1 255.255.255.0"
LAN2_DESC = "Segmento LAN 2"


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
            f"interface {LAN1_IF}",
            f"description {LAN1_DESC}",
            LAN1_IP_CMD,
            "no shutdown",
            f"interface {LAN2_IF}",
            f"description {LAN2_DESC}",
            LAN2_IP_CMD,
            "no shutdown",
            "end",
            "show ip interface brief",
            "show ip route",
        ]

        for cmd in commands:
            output.append(send_cmd(sock, cmd, wait=0.8))

        output.append(send_cmd(sock, "exit", wait=0.5))

    print("".join(output))


if __name__ == "__main__":
    main()