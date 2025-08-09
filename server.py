# server.py (corrigido para Python 3.11+)
import asyncio
import websockets
import json

CONNECTED_CLIENTS = set()

async def broadcast(message):
    """Envia uma mensagem para todos os clientes conectados."""
    if CONNECTED_CLIENTS:
        # asyncio.gather é a forma moderna de executar múltiplas corrotinas concorrentemente.
        # O '*' desempacota a lista, passando cada corrotina como um argumento separado para gather.
        await asyncio.gather(*[client.send(message) for client in CONNECTED_CLIENTS])

async def chat_handler(websocket):
    """
    Lida com cada conexão WebSocket individualmente.
    """
    CONNECTED_CLIENTS.add(websocket)
    try:
        await websocket.send(json.dumps({"type": "info", "message": "Bem-vindo ao chat!"}))
        await broadcast(json.dumps({"type": "info", "message": f"Um novo usuário se conectou. Total: {len(CONNECTED_CLIENTS)}"}))

        async for message in websocket:
            print(f"Mensagem recebida: {message}")
            await broadcast(message)
    except websockets.exceptions.ConnectionClosed:
        print("Um cliente se desconectou.")
    finally:
        CONNECTED_CLIENTS.remove(websocket)
        await broadcast(json.dumps({"type": "info", "message": f"Um usuário saiu. Total: {len(CONNECTED_CLIENTS)}"}))

async def main():
    """Função principal que inicia o servidor WebSocket."""
    async with websockets.serve(chat_handler, "localhost", 8765):
        print("Servidor de Chat WebSocket rodando na porta 8765...")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())