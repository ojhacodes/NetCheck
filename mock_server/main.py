import asyncio
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def handle_tcp_client(reader, writer):
    addr = writer.get_extra_info('peername')
    logger.info(f"TCP connection from {addr}")
    
    writer.write(b"NETCHECK_OK\n")
    await writer.drain()
    
    writer.close()
    await writer.wait_closed()
    logger.info(f"TCP connection closed for {addr}")

async def start_tcp_server():
    logger.info("Starting TCP server...")
    try:
        server = await asyncio.start_server(handle_tcp_client, '0.0.0.0', 5050)
        addr = server.sockets[0].getsockname()
        logger.info(f'Serving TCP on {addr}')
        async with server:
            await server.serve_forever()
    except Exception as e:
        logger.error(f"Error starting TCP server: {e}")

class UDPProtocol(asyncio.DatagramProtocol):
    def connection_made(self, transport):
        self.transport = transport

    def datagram_received(self, data, addr):
        logger.info(f"UDP connection from {addr}")
        self.transport.sendto(b"NETCHECK_UDP_OK\n", addr)

async def start_udp_server():
    logger.info("Starting UDP server...")
    try:
        loop = asyncio.get_running_loop()
        transport, protocol = await loop.create_datagram_endpoint(
            lambda: UDPProtocol(),
            local_addr=('0.0.0.0', 5051)
        )
        logger.info('Serving UDP on 0.0.0.0:5051')
        return transport
    except Exception as e:
        logger.error(f"Error starting UDP server: {e}")

tcp_server_task = None
udp_transport = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global tcp_server_task, udp_transport
    logger.info("Lifespan startup...")
    # Startup
    tcp_server_task = asyncio.create_task(start_tcp_server())
    udp_transport = await start_udp_server()
    yield
    # Shutdown
    logger.info("Lifespan shutdown...")
    if tcp_server_task:
        tcp_server_task.cancel()
    if udp_transport:
        udp_transport.close()

app = FastAPI(lifespan=lifespan)

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.get("/status")
async def status():
    return {"status": "running"}

@app.get("/api/test")
async def api_test():
    return {"message": "success"}
