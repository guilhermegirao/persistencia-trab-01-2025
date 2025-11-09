import pandas as pd
from app.models.produto import Produto
from threading import Lock

PRODUTOS_PATH = "store/produtos.csv"

lock = Lock()


def read_csv():
  produtos_df = pd.read_csv(PRODUTOS_PATH)
  produtos_df["preco"] = pd.to_numeric(produtos_df["preco"], errors="coerce")
  return produtos_df


def write_csv(df):
  df.to_csv(PRODUTOS_PATH, index=False)


produtos_df = read_csv()


def get_all_produtos():
  return produtos_df.to_dict(orient="records")


def get_produto(id: int):
  produto_df = produtos_df[produtos_df["id"] == id]
  if produto_df.empty:
    return None
  return produto_df.to_dict(orient="records")[0]


def create_product(produto: Produto):
  global produtos_df

  with lock:
    existing_produto = get_produto(produto.id)

    if existing_produto is not None:
      return None

    produtos_df = pd.concat(
      [produtos_df, pd.DataFrame([produto.dict()])], ignore_index=True
    )
    write_csv(produtos_df)

  return produto


def update_product(id: int, produto: Produto):
  global produtos_df

  with lock:
    idx = produtos_df.index[produtos_df["id"] == id]

    if idx.empty:
      return None

    produtos_df.loc[idx, ["nome", "categoria", "preco"]] = [
      produto.nome,
      produto.categoria,
      produto.preco,
    ]
    write_csv(produtos_df)

  return produto


def delete_product(id: int):
  global produtos_df

  with lock:
    idx = produtos_df.index[produtos_df["id"] == id]

    if idx.empty:
      return False

    produtos_df = produtos_df.drop(idx).reset_index(drop=True)
    write_csv(produtos_df)

  return True


def get_higher_price_produto():
  if produtos_df.empty:
    return None
  produto = produtos_df.loc[produtos_df["preco"].idxmax()]
  return produto.to_dict()


def get_lower_price_produto():
  if produtos_df.empty:
    return None
  produto = produtos_df.loc[produtos_df["preco"].idxmin()]
  return produto.to_dict()


def get_average_price():
  if produtos_df.empty:
    return 0.0
  return produtos_df["preco"].mean()


def get_produtos_above_average():
  average_price = get_average_price()
  produtos_acima = produtos_df[produtos_df["preco"] >= average_price]
  return produtos_acima.to_dict(orient="records")


def get_produtos_below_average():
  average_price = get_average_price()
  produtos_abaixo = produtos_df[produtos_df["preco"] < average_price]
  return produtos_abaixo.to_dict(orient="records")
