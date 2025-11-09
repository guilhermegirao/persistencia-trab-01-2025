from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.models.produto import Produto
from app.services import produto as produto_service

app = FastAPI()


@app.post("/produtos")
def criar_produto(prod: Produto):
  criado = produto_service.create_product(prod)
  if criado is None:
    raise HTTPException(status_code=400, detail="ID já existente")
  return {"mensagem": "Produto criado com sucesso!", "produto": criado}


@app.get("/produtos")
def listar_produtos():
  return produto_service.get_all_produtos()


@app.put("/produtos/{id}")
def atualizar_produto(id: int, prod: Produto):
  atualizado = produto_service.update_product(id, prod)
  if atualizado is None:
    raise HTTPException(status_code=404, detail="Produto não encontrado")
  return {"mensagem": "Produto atualizado!", "produto": atualizado}


@app.delete("/produtos/{id}")
def deletar_produto(id: int):
  success = produto_service.delete_product(id)
  if not success:
    raise HTTPException(status_code=404, detail="Produto não encontrado")
  return {"mensagem": "Produto excluído com sucesso!"}


@app.get("/produtos/maior-preco")
def produto_maior_preco():
  produto = produto_service.get_higher_price_produto()
  if produto is None:
    raise HTTPException(status_code=404, detail="Nenhum produto encontrado")
  return produto


@app.get("/produtos/menor-preco")
def produto_menor_preco():
  produto = produto_service.get_lower_price_produto()
  if produto is None:
    raise HTTPException(status_code=404, detail="Nenhum produto encontrado")
  return produto


@app.get("/produtos/preco-medio")
def media_precos():
  return {"average_price": f"{produto_service.get_average_price():.2f}"}


@app.get("/produtos/preco-acima-media")
def produtos_acima_media():
  return produto_service.get_produtos_above_average()


@app.get("/produtos/preco-abaixo-media")
def produtos_abaixo_media():
  return produto_service.get_produtos_below_average()


@app.get("/produtos/{id}")
def obter_produto(id: int):
  produto = produto_service.get_produto(id)
  if produto is None:
    raise HTTPException(status_code=404, detail="Produto não encontrado")
  return produto


app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def root():
  return FileResponse("static/index.html")
