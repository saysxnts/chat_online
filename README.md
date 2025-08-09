# Chat em Tempo Real com Python e WebSockets

![Status](https://img.shields.io/badge/status-conclu%C3%ADdo-brightgreen)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![WebSockets](https://img.shields.io/badge/WebSockets-000000?style=for-the-badge&logo=websockets&logoColor=white)
![AsyncIO](https://img.shields.io/badge/AsyncIO-8A2BE2?style=for-the-badge)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

## 📖 Sobre o Projeto

Este é um projeto avançado que demonstra a criação de uma aplicação de chat em tempo real. Diferente do modelo tradicional de requisição-resposta do HTTP, esta aplicação utiliza o protocolo **WebSocket** para estabelecer uma conexão persistente и bidirecional entre o servidor (backend em Python) e múltiplos clientes (frontend em HTML/JS).

O objetivo é explorar a programação assíncrona com `asyncio` e o gerenciamento de conexões concorrentes, habilidades essenciais para o desenvolvimento de aplicações web modernas e interativas.

---

## 🎬 Demonstração

É altamente recomendado gravar um GIF mostrando duas janelas de navegador conversando em tempo real para demonstrar a funcionalidade principal do projeto.

*(Dica: Use ferramentas como [ScreenToGif](https://www.screentogif.com/) ou [LiceCap](https://www.cockos.com/licecap/) e substitua a imagem abaixo.)*

![Gif de demonstração do chat](./chat-demo.gif)

---

## ✨ Funcionalidades

- **Comunicação Bidirecional em Tempo Real:** O servidor pode enviar mensagens aos clientes a qualquer momento, sem uma requisição prévia.
- **Múltiplos Clientes Conectados:** O servidor gerencia um conjunto de clientes conectados simultaneamente.
- **Broadcast de Mensagens:** Uma mensagem enviada por um cliente é retransmitida para todos os outros clientes conectados na sala.
- **Notificações de Status:** Mensagens de sistema informam quando um usuário entra ou sai do chat.
- **Interface Simples e Moderna:** Um frontend limpo e funcional construído com HTML, CSS e JavaScript puros.

---

## 🏗️ Arquitetura do Projeto

O projeto é composto por duas partes principais:

### **Backend (`server.py`)**
- Desenvolvido em **Python** com a biblioteca **`websockets`**.
- Utiliza **`asyncio`** para lidar com operações de I/O de forma não-bloqueante, permitindo alta concorrência.
- Responsável por aceitar conexões, manter um registro dos clientes ativos e retransmitir as mensagens.

### **Frontend (`index.html`)**
- Construído com **HTML5, CSS3 e JavaScript (ES6+)**.
- Usa a **API nativa `WebSocket`** do navegador para estabelecer a conexão com o servidor.
- Responsável por renderizar as mensagens recebidas e enviar as mensagens digitadas pelo usuário.

---

## 🚀 Como Rodar o Projeto

### **Pré-requisitos**

- **Python 3.7+**
- **pip** (gerenciador de pacotes do Python)

### **Instalação e Execução**

1.  **Clone o repositório**:
    ```bash
    git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)
    ```

2.  **Navegue até a pasta do projeto**:
    ```bash
    cd chat_realtime_python
    ```

3.  **Instale a dependência `websockets`**:
    ```bash
    pip install websockets
    ```

4.  **Inicie o servidor Python**:
    - Em um terminal, execute o seguinte comando:
    ```bash
    python server.py
    ```
    - Você verá a mensagem: `Servidor de Chat WebSocket rodando na porta 8765...`

5.  **Abra o Cliente no Navegador**:
    - Encontre o arquivo `index.html` na pasta do projeto e abra-o diretamente no seu navegador.

6.  **Teste o Tempo Real**:
    - Para ver a mágica acontecer, abra o mesmo arquivo `index.html` em uma **segunda aba ou janela do navegador**.
    - Coloque as duas janelas lado a lado. As mensagens enviadas em uma devem aparecer instantaneamente na outra.

---

## ✒️ Autor

**Guilherme**
