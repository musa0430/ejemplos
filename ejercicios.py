# Instalar librerías (solo una vez en la terminal)
# pip install requests beautifulsoup4 pandas openpyxl matplotlib

# Importar librerías
import requests
import pandas as pd
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup

# URL de la página
url = "https://books.toscrape.com/"

# Conectarse a la página
response = requests.get(url)

# Verificar estado de la conexión
print("Código de respuesta:", response.status_code)

if response.status_code == 200:

    # Convertir el HTML en un objeto BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # Mostrar título de la página
    print("Título de la página:", soup.title.text)

    # Buscar todos los libros
    libros = soup.find_all("article", class_="product_pod")

    print("Cantidad de libros encontrados:", len(libros))

    # Lista donde guardaremos los datos
    datos = []

    # Recorrer cada libro
    for libro in libros:

        # Extraer título
        titulo = libro.find("h3").find("a")["title"]

        # Extraer precio
        precio = libro.find("p", class_="price_color").text

        # Eliminar símbolo £ y convertir a número
        precio = precio.replace("£", "").strip()

        # Guardar datos
        datos.append({
            "Titulo": titulo,
            "Precio": float(precio)
        })

    # Crear DataFrame
    df = pd.DataFrame(datos)

    print("\nTabla de datos:")
    print(df)

    # Guardar en Excel
    df.to_excel("PrimerEjemplo.xlsx", index=False)

    print("\nArchivo Excel creado correctamente.")

    # Crear gráfica
    plt.figure(figsize=(12, 6))
    plt.barh(df["Titulo"], df["Precio"])

    plt.xlabel("Precio (£)")
    plt.ylabel("Libros")
    plt.title("Precios de libros - BooksToScrape")

    plt.tight_layout()
    plt.show()

else:
    print("Error al conectar con la página.")