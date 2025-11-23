#!/usr/bin/env python3
# scanner.py - scanner TCP simples para fins educacionais

import socket
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed

def scan_port(host, port, timeout=0.5):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((host, port))
        s.close()
        return port, (result == 0)
    except:
        return port, False

def main():
    parser = argparse.ArgumentParser(description="Port Scanner Simples")
    parser.add_argument("host", help="IP ou hostname do alvo")
    parser.add_argument("--start", "-s", type=int, default=1)
    parser.add_argument("--end", "-e", type=int, default=1024)
    parser.add_argument("--workers", "-w", type=int, default=100)

    args = parser.parse_args()
    host = args.host

    print(f"Escaneando {host} de {args.start} a {args.end}...")

    open_ports = []
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = [executor.submit(scan_port, host, port) for port in range(args.start, args.end + 1)]
        for f in as_completed(futures):
            port, is_open = f.result()
            if is_open:
                print(f"[ABERTA] Porta {port}")
                open_ports.append(port)

    if open_ports:
        print("\nPortas abertas encontradas:", open_ports)
    else:
        print("\nNenhuma porta aberta encontrada.")

if __name__ == "__main__":
    main()
