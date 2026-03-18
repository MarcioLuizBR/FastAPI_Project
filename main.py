from fastapi import FastAPI

app = FastAPI()

from auth_routers import auth_router
from order_routes import order_router  

app.include_router(auth_router)
app.include_router(order_router)




# PARA RODAR O NOSSO CÓDIGO, EXECUTAR O COMANDO: uvicorn main:app --reload




# Rest APIs
# GET - Ler dados
# POST - Criar dados
# PUT - Atualizar dados
# DELETE - Deletar dados
