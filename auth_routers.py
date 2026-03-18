from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/")
async def autentificar():
    """
    Essa é a Rota padrao de autentificação. Ela pode ser usada para verificar se o usuário está autenticado ou não.
    """
    
    return {"mensagem": "Você acessou a rota de autentificação", "autentificado": False}