from urllib.request import urlopen, Request
from urllib.parse import urlparse
from bs4 import BeautifulSoup
import requests
import os
import subprocess
import shutil
import uuid

class ComicDownloader:
    def __init__(self, url):
        random_name     = str(uuid.uuid4())
        self.url        = url
        self.soup       = self.__load_bs(url)
        self.comic_name = self.__get_comic_name(self.soup)
        self.temp_folder = f"media/{random_name}"
        os.makedirs(self.temp_folder, exist_ok=True)

    def __get_comic_name(self, soup):
        return soup.find_all("div", {"class": "pull-left"})[0].find('a').text
    
    def __load_bs(self, url):
        """Carga y parsea una página web con BeautifulSoup."""
        headers = {"User-Agent": "Mozilla/5.0"}
        request_site = Request(url, headers=headers)
        html_bytes = urlopen(request_site).read()
        html = html_bytes.decode("utf-8")
        return BeautifulSoup(html, 'html.parser')

    def len_comic(self):
        """Obtiene la cantidad de páginas del cómic."""
        select = self.soup.find('select', {'id': 'page-list'})
        options = select.find_all('option') if select else []
        return len(options)

    def get_path(self):
        """Obtiene la URL base donde están alojadas las imágenes del cómic."""
        elemento = self.soup.find('img', {'class': 'scan-page'})
        return os.path.dirname(elemento.get("src")) if elemento else None

    def download_image(self, url):
        """Descarga una imagen en la carpeta temporal."""

        headers = {"User-Agent": "Mozilla/5.0"}
        nombre_archivo = os.path.basename(urlparse(url).path)
        ruta_completa = os.path.join(self.temp_folder, nombre_archivo)

        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            with open(ruta_completa, "wb") as f:
                f.write(response.content)
            print(f"Imagen descargada exitosamente: {ruta_completa}")
        else:
            print(f"Error al descargar la imagen: {response.status_code}")

    def create_cbr(self, output_name="comic"):
        """Convierte una carpeta con imágenes en un archivo CBR."""
        #if not os.path.isdir(self.temp_folder):
        #    print("Error: La carpeta no existe.")
        #    return

        os.makedirs(f"{self.temp_folder}", exist_ok=True)  # Crea la carpeta si no existe

        rar_file = f"{self.temp_folder}/{output_name}.rar"
        cbr_file = f"{self.temp_folder}/{self.comic_name}.cbr"

        if shutil.which("rar") is None:
            print("Error: No se encontró el comando 'rar'. Instala WinRAR o RAR.")
            return

        try:
            subprocess.run(["rar", "a", "-ep1", rar_file, f"{self.temp_folder}/*"], check=True)
            os.rename(rar_file, cbr_file)
            print(f"CBR creado exitosamente: {cbr_file}")
        except subprocess.CalledProcessError as e:
            print(f"Error al comprimir las imágenes: {e}")
    
    def get_images_from_comic(self):
        soup = self.load_bs(self.url)
        path = self.get_path(soup).strip()
        lencomic = self.len_comic(soup) + 1
        list_pages = []

        for page in range(1,lencomic):
            list_pages.append(path + '/' +(f"{page:02d}")+'.jpg')

        for page in list_pages:
            self.download_image(page)
        
        return list_pages

# Ejemplo de uso:
#if __name__ == "__main__":
#    comic = ComicDownloader("https://readcomicsonline.ru/comic/archie-2015/1")
#    print(f"Páginas en el cómic: {comic.len_comic()}")
#    print(f"URL base de imágenes: {comic.get_path()}")
