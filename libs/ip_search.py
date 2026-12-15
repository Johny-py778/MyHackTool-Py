from scapy.all import ARP, Ether, srp



def detetar_ips_arp(ip):
    from scapy.all import srp, Ether
    resposta, _ = srp(Ether(dst="ff:ff:ff:ff:ff:ff")/ARP(pdst=ip), timeout=2, verbose=False)
    for _, rcv in resposta:
        return rcv[Ether].src
    return None

def run_detetion(intervalo_ip):
    # por enquato so pra ips da classe c
    first_ip = intervalo_ip.split("/")[0]
    groups= first_ip.split(".")
    groups123 = groups[0]+"."+groups[1]+"."+groups[2]
    print(f"Gateway ip {groups123+".1"}")
    ips = []
    for i in range(100,120):
        detected = groups123+"."+str(i)
        result = detetar_ips_arp(detected)
        print(detected)
        print(result)
        if result: ips.append(detected)
    return ips
 

if __name__ == "__main__":
    rede_alvo = "192.168.0.1/24"
    ativos = run_detetion(rede_alvo)

    print("IP\t\t\tEndereço MAC")
    print("-" * 45)
    for d in ativos:
        print(f"{d['ip']}\t\t{d['mac']}")

    print(f"\nTotal de dispositivos encontrados: {len(ativos)}")