# MyHackTool-Py

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge" alt="Status: in development">
  <img src="https://img.shields.io/badge/License-GPL--3.0-green?style=for-the-badge" alt="License: GPL-3.0">
</p>

**MyHackTool-Py** é um projeto pessoal desenvolvido em Python com o objetivo de reunir diferentes ferramentas num único ambiente de terminal, servindo como apoio ao estudo de **pentest, redes e cibersegurança**.

A ideia do projeto é disponibilizar ferramentas para explorar conceitos usados no dia a dia de um profissional de segurança: descoberta de dispositivos numa rede, reconhecimento de domínios e subdomínios, monitorização de tráfego e interação com bases de dados MySQL. O projeto está em desenvolvimento e algumas funcionalidades ainda podem estar incompletas ou indisponíveis.

> **Filosofia do projeto:** o hacking não depende apenas da máquina ou das ferramentas, mas também do conhecimento e da capacidade de análise de quem as utiliza.

## Funcionalidades e módulos

As ferramentas estão organizadas em módulos dentro da pasta `libs/`.

| Módulo | Descrição |
|---|---|
| `ip_search.py` | Ferramenta de descoberta de endereços IP numa rede. |
| `monitor_rede.py` | Módulo de monitorização de rede, relacionado com técnicas de Man-in-the-Middle (MITM). Deve ser utilizado apenas em laboratório próprio ou com autorização explícita. |
| `myhacktoolkit.py` | Reconhecimento DNS, enumeração de domínios/subdomínios e descoberta de diretórios web. |
| `mysql_cmd.py` | Prompt de comandos para interação com uma base de dados MySQL. |
| `wifi_crack.py` | Módulo experimental relacionado com auditoria de palavras-passe Wi-Fi. Utilize apenas em redes próprias ou em ambientes onde exista autorização explícita. |

O projeto também contém ficheiros auxiliares, como listas de palavras (*wordlists*) e `descricacao.json`, utilizado para guardar descrições dos módulos.

## Interface de terminal

O ponto de entrada do projeto é o ficheiro `run.py`. A aplicação apresenta uma interface interativa com o seguinte prompt:

```text
r00t@h3rc4le5=>
```

O comando `help` apresenta a ajuda e as ferramentas reconhecidas pelo menu. A interface e o sistema de carregamento dos módulos ainda estão em desenvolvimento; por isso, nem todas as opções descritas ou identificadas no projeto estão necessariamente prontas para utilização.

## Estrutura do projeto

```text
MyHackTool-Py/
├── libs/
│   ├── common.txt
│   ├── descricacao.json
│   ├── ip_search.py
│   ├── monitor_rede.py
│   ├── myhacktoolkit.py
│   ├── mysql_cmd.py
│   ├── subdomains-10000.txt
│   └── wifi_crack.py
├── run.py
├── requere.txt
├── README.md
└── LICENSE
```

- `run.py`: inicialização, menu e encaminhamento das opções.
- `libs/`: módulos e recursos utilizados pelas ferramentas.
- `descricacao.json`: descrições associadas aos módulos.
- `common.txt` e `subdomains-10000.txt`: wordlists utilizadas por funcionalidades de reconhecimento.
- `requere.txt`: lista atual de dependências Python.

## Images
![Tela inicial](img/img2.jpg)
![Tela de help](img/img3.jpg)

## Requisitos

- Python 3 instalado.
- Sistema Windows é o ambiente inicialmente visado pelo projeto.
- Dependências indicadas no ficheiro `requere.txt`.

## Instalação

1. Clonar o repositório:

   ```bash
   git clone https://github.com/Johny-py778/myhacktool.git
   cd myhacktool
   ```

2. Instalar as dependências:

   ```bash
   python -m pip install -r requere.txt
   ```

3. Iniciar o programa:

   ```bash
   python run.py
   ```

4. Quando a interface estiver aberta, escrever `help` para consultar o menu de ajuda.

> Nota: o projeto encontra-se em desenvolvimento. A instalação das dependências não garante que todos os módulos estejam funcionais em todas as versões do Windows ou do Python.

## Desenvolvimento

O MyHackTool-Py é um projeto pessoal em evolução. A intenção é reunir ferramentas independentes numa interface comum e, futuramente, permitir ampliar o conjunto de funcionalidades e integrar outras ferramentas.

Contribuições, sugestões e relatos de problemas são bem-vindos. Antes de reportar um erro, indique o sistema operativo, a versão do Python, o módulo utilizado e a mensagem de erro apresentada.

## Uso responsável e aviso legal

O MyHackTool-Py destina-se a **estudo, experimentação em laboratório e auditorias de segurança devidamente autorizadas**. Algumas funcionalidades podem realizar operações intrusivas ou afetar equipamentos, redes e serviços.

- Utilize as ferramentas apenas em sistemas seus ou para os quais tenha autorização explícita.
- Não execute testes contra redes, dispositivos, domínios ou serviços de terceiros sem autorização.
- Faça os testes num ambiente controlado sempre que possível.
- O utilizador é responsável por cumprir as leis e regulamentos aplicáveis.

O autor não se responsabiliza por danos, interrupções, perda de dados ou utilização indevida decorrentes deste software. O projeto é fornecido **"como está"**, sem garantias.

## Licença

Este projeto está disponibilizado sob a **GNU General Public License v3.0 (GPL-3.0)**. Consulte o ficheiro [`LICENSE`](LICENSE) para conhecer os termos completos.

---

<p align="center">Projeto pessoal de <strong>Johny Test</strong> · MyHackTool-Py</p>
