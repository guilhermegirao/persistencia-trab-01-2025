import httpx

URL = "http://127.0.0.1:8000"


def main():
  id_base = 52
  produto = {
    "id": id_base,
    "nome": "Chocolate Batom",
    "categoria": "Doces",
    "preco": 2.50,
  }

  # print("\nPOST /produtos")
  print(httpx.post(f"{URL}/produtos", json=produto).json())

  # print("\nGET /produtos")
  print(httpx.get(f"{URL}/produtos").json())

  # print(f"\nGET /produtos/{id_base}")
  print(httpx.get(f"{URL}/produtos/{id_base}").json())

  # print(f"\nPUT /produtos/{id_base}")
  # produto["nome"] = "Batom Chocolate Branco"
  # produto["preco"] = 3.0
  # print(httpx.put(f"{URL}/produtos/{id_base}", json=produto).json())

  # print(f"\nGET /produtos/{id_base} - depois do update")
  # print(httpx.get(f"{URL}/produtos/{id_base}").json())

  # print(f"\nDELETE /produtos/{id_base}")
  # print(httpx.delete(f"{URL}/produtos/{id_base}").json())

  print("\nGET /produtos/maior-preco")
  print(httpx.get(f"{URL}/produtos/maior-preco").json())

  print("\nGET /produtos/menor-preco")
  print(httpx.get(f"{URL}/produtos/menor-preco").json())

  print("\nGET /produtos/preco-medio")
  print(httpx.get(f"{URL}/produtos/preco-medio").json())

  print("\nGET /produtos/preco-acima-media")
  print(httpx.get(f"{URL}/produtos/preco-acima-media").json())

  print("\nGET /produtos/preco-abaixo-media")
  print(httpx.get(f"{URL}/produtos/preco-abaixo-media").json())


if __name__ == "__main__":
  main()
