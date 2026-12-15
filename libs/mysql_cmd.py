import mysql.connector as connector
from mysql.connector import Error

commit_expresion = ["insert", "update","delete","replace"]

print("WELLCOME TO Mysql-Command-Line or Mycmd")

def menu_hhelp():
  print("""

Mysql command-line

use for remote access to your mysql database 

digit any query in line comande and de mysql command-line try in you database

example:
SELECT * FROM  user LMIT 5 WHERE name LIKE 'j'

coloque:

ch-fetch = change to other fecth  exemplo § one
ch-info = change the information to mysqlconnection

""")
  
def conectar(host, user,password,database):
    if (
    not host or
    not user or
    not password or 
    not database

    ): print("[+] Erro: informações em falta")
    try:
       con = connector.connect(
            host = host,
            user = user,
            password = password,
            database = database
       )
       cur = con.cursor()
       return (con,cur),"ok"
    except Error as erro:
      return (None,None),"Erro em"+str(erro).strip()

    return (con,cur),"ok"

def normalize_commit(query):
        
  commit = False

  for expresions in commit_expresion:
    if expresions in query:commit = True
  
  return commit

def execute (query,params:list = [], fetch:list = "all",con=None,cur=None):

  if not con and  not cur:print("[-] Nenhuma conexao estabelicida");return False
  try:
    if normalize_commit(query):
      
      cur.execute(query, params = params)
      con.commit()
      return "Executado com sucesso"
  
    else:

      cur.execute(query, params = params)
      return cur.fetchone() if fetch == "one" else cur.fetchall() 
    
  except Exception as e:
    print(f"[-] Error em: {e}") 

def update_info(host, user,password,database):
  print("[*] Insert new values or stap down")
  sethost = input("HostUpdat => ") or host
  setuser = input("UserUpdat => ") or user 
  setpws = input("PasswordUpdat => ") or password
  setdb = input("DatabaseUpdat => ") or database
  return (sethost, setuser,setpws,setdb)

def main(host, user,password,database):

  con,cur = None,None
  connection_attrib,status = conectar(host, user,password,database)
  if status == "ok": con, cur = connection_attrib
  else:print(f"[-] {status}");return 0
  count_line = 1 
  result = ""

  while True:
    if not con.is_connected():break
    try:

      query = input(f"[{count_line}] root@{user}=> ")
      
      if "help" in query: menu_hhelp()
      elif "ch-fetch" in query:
        new_query, type_fetch = query.split("ch-fetch")
        result = execute(new_query,[],type_fetch,con,cur)
      elif "ch-info" in query: host, user,password,database = update_info(host, user,password,database)
      else:
        result = execute(query,[],"all",con,cur)
      if result: print(result)
      else:print("[-] query vazinha")
      count_line += 1

    except KeyboardInterrupt:
      print("[+] Saindo")
      break

# main("localhost","root","","bazar")