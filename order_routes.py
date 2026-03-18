from fastapi import APIRouter


order_router = APIRouter(prefix="/pedidos", tags=["pedidos"])

@order_router.get("/")
async def pedidos():
    """
    Essa é a Rota padrao de pedidos. Ela pode ser usada para verificar se o usuário tem acesso aos pedidos ou não.
    """
    return {"mensagem": "Você acessou a rota de pedidos"}