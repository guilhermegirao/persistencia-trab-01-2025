# Trabalho 01 - Persistência de Software

## Equipe:
  - Guilherme Girão Alves (494336)
  - Matheus Narcizio (494693)

## Instruções

Após configurar o ambiente venv e instalar as dependências do `requirements.txt`, com o comando `pip install -r requirements.txt`, rode o comando abaixo para rodar o servidor:

```bash
uvicorn main:app --reload
```

O servidor estará em `127.0.0.1:8000`.

## Front-end

Ao visitar no endereço acima, um front-end será exibido para visualizar e manipular os dados:

![Imagem do front-end](/docs/images/image-01.png)

## Back-end

O back-end possui as seguintes rotas disponíveis:

- POST /produtos
  - Cria um novo produto.
  - Body: objeto JSON com o model de `Produto`.
  - Retorna: 200 com {"mensagem","produto"} em caso de sucesso, 400 se o ID já existir.

- GET /produtos
  - Lista todos os produtos.
  - Retorna: 200 com array de produtos.

- GET /produtos/{id}
  - Obtém produto por id.
  - Retorna: 200 com objeto do produto ou 404 se não existir.

- PUT /produtos/{id}
  - Atualiza o produto com o id informado.
  - Body: mesmo model de `Produto`.
  - Retorna: 200 com {"mensagem","produto"} em caso de sucesso, 404 se não encontrado.

- DELETE /produtos/{id}
  - Remove o produto com o id informado.
  - Retorna: 200 com {"mensagem"} em caso de sucesso, 404 se não encontrado.

- GET /produtos/maior-preco
  - Retorna: produto com maior preço.

- GET /produtos/menor-preco
  - Retorna: produto com menor preço.

- GET /produtos/preco-medio
  - Retorna: {"average_price": "xx.xx"}.

- GET /produtos/preco-acima-media
  - Retorna: lista de produtos com preço >= média.

- GET /produtos/preco-abaixo-media
  - Retorna: lista de produtos com preço < média.
