from os import path
import subprocess as sb
import os
import json

os.system("cls")
os.system("echo off")
print("Team : Antickers")
print("status: em desenvolvimento")
print("""
  _       _                  _____           _   
 | | ___ | |__  _ __  _   _ |_   _|___  ___ | |_ 
 | |/ _ \| '_ \| '_ \| | | |  | | / _ \/ __|| __|
 | | (_) | | | | | | | |_| |  | ||  __/\__ \| |_ 
 |_|\___/|_| |_|_| |_|\__, |  |_| \___||___/ \__|
                      |___/                      
""")
print("O script foi iniciado!")

BASE_DIR = path.dirname(__file__)
LIB_DIR = path.join(BASE_DIR,"libs")
DESC_JSON_LIBS = path.join(LIB_DIR,"descricacao.json")
LIBS = {} # { lib-X: [dir,desc]}

def search_libs ():
    tool = []
    x = 1
    for lib in os.listdir(LIB_DIR):
        json_data = ""
        dir = ""
        with open(DESC_JSON_LIBS,"r") as json_file:
        
            json_data = json.load(json_file)
        
        if ".json" not in lib and ".txt" not in lib and "__" not in lib : tool.append(path.join(LIB_DIR,lib));dir =lib

        for data_j in json_data:
            for d in data_j:
                if d in lib :
                    tool.append(data_j[d])
        
        if dir: tool.append(f"type: {dir} for entry in menu that tool")
        
        if tool:LIBS["lib-"+str(x)] = tool; x += 1
        tool = []
       

def executar_myhacktoolkit(target,type:str = "sub",wordlist=None):
    ok = False
    cmd = cmd = "{LIBS['lib-3'][0]} --sub{target}" if target else None
    if type == "sub" and not wordlist:cmd = f"{LIBS['lib-3'][0]} --sub{target}"; ok= True
    elif type == "dir" and not wordlist:cmd = f"{LIBS['lib-3'][0]} --dir {target}"; ok= True
    if type == "sub" and  wordlist:cmd = f"{LIBS['lib-3'][0]} --sub -W {wordlist} {target}"; ok= True
    if type == "dir" and  wordlist:cmd = f"{LIBS['lib-3'][0]} --dir -W {wordlist} {target}"; ok= True
    if type == "help":cmd = f"{LIBS['lib-3'][0]} -h"
   
    if cmd:os.system(cmd)

def executar_monitoramento(ip_alvo,ip_gateway):
    from libs.monitor_rede import main
    main(ip_alvo,ip_gateway)

def execute_mysql_cmd():
    from libs.mysql_cmd import main
    sethost = input("HostUpdat => ") 
    setuser = input("UserUpdat => ")  
    setpws = input("PasswordUpdat => ")
    setdb = input("DatabaseUpdat => ") 
    main (sethost, setuser,setpws,setdb)


def menu_help():
    print("="*40)
    text_intro = \
"""
The MyhackTool é uma ferramenta de support a estudos de penteste um conjunto de ferramentas
que vai te ensinar como funciona o hacking no dia-a-dia, coom deteção de ips em uma rede
fiching de dominios e sub-dominuis, prompt de commando pra mysql e brevemente funções q te permitiram baixar 
outras ferramentas.
O Myhacktool foi desenvolvido especialmente pra utilizadores de windows pra demostrar q o hacking 
não depende da maquina mais sim do humano por tras dela

Um porjeto pessoal de johny test johnytesst751@gmail.com

"""
    print(text_intro)
    print("TOOLs deponiveis")
    for lib in LIBS:
        dir, descri,execute = LIBS[lib]
        print(dir+ "-"*20+descri)
        print(f"\n {execute}")

def execute_tool(tool):
    
    #LIB-1
    if  tool == "lib-1":print("[-]that is stopet in moment ")
    
    #LIB-2
    elif  tool == "lib-2":
        ip_alvo = input("[*] SetIp vitima ")
        ip_gateway = input("[*] SetIp gateway ")
        if ip_alvo and ip_gateway: executar_monitoramento(ip_alvo,ip_gateway)
    
    #LIB-3
    elif  tool == "lib-3":
        target = input("[*] SetTarget start with(http:// or https://) ")
        type_fiching = input("[*] SetType (sub or dir) ")
        wordlist_dir = input("[*] SetWordList give the ")

def main():
    print("type help for help")
    while True:
        cmd = input("r00t@h3rc4le5=> ")
        if "help" in cmd: menu_help()
        search_tool = False
        for lib in LIBS:
            if cmd in LIBS[lib]:
                search_tool = True
                execute_tool(lib)
            else:
                search_tool = False
search_libs()
main()
