import glob 
import os
import skimage.io as io
import numpy as np
import warnings
from tqdm import tqdm

# cargamos el dataset y nos muestra que hay 27000 imágenes en formato .tif
path = './data'
images = glob.glob(f'{path}/*/*.tif')
print(len(images))

# lee la imagen y comprueba que tenga 13 bandas espectrales
def read_ms(img):
    """
    Lee una imagen multiespectral en formato TIFF y verifica que tenga 13 bandas espectrales.

    Parámetros:
    ----------
    img : str
        Ruta al archivo de imagen TIFF.

    Devuelve:
    --------
    numpy.ndarray
        Imagen cargada como array con dimensión (alto, ancho, 13 bandas espectrales).

    Lanza AssertionError si la imagen no tiene 13 bandas.
    """
    ms = io.imread(img)
    assert ms.shape[2] == 13
    return ms

# nos quedamos con las 3 bandas RGB y normalizamos
def get_rgb(ms):
    """
    Extrae y normaliza las bandas RGB de una imagen multiespectral.

    Parámetros:
    ----------
    ms : numpy.ndarray
        Imagen multiespectral con 13 bandas (alto, ancho, 13).

    Devuelve:
    --------
    numpy.ndarray
        Imagen RGB normalizada y convertida a uint8 con valores entre 0 y 255.
        Se utilizan las bandas en los índices 3 (Rojo), 2 (Verde) y 1 (Azul).
        La normalización divide por 4000 y limita valores fuera del rango [0,1].
    """
    return (255 * (ms[...,(3,2,1)] / 4000).clip(0,1)).astype(np.uint8)

dest_folder = f'{path}/results'

# Crear la carpeta results si no existe
os.makedirs(dest_folder, exist_ok=True)

# guardamos el resultado
def save_png(name, img, sep="/"):
    """
    Guarda una imagen como archivo PNG en la carpeta de resultados.

    Parámetros:
    ----------
    name : str
        Ruta original de la imagen para extraer el nombre base.
    img : numpy.ndarray
        Imagen a guardar (generalmente RGB normalizada).
    sep : str, opcional
        Separador para dividir la ruta (por defecto '/').

    Devuelve:
    --------
    str
        Ruta completa del archivo PNG guardado.
    """
    img_name = name.split(sep)[-1][:-4]
    file_path = f'{dest_folder}/{img_name}.png'
    io.imsave(file_path, img)
    return file_path

 
# imagen por imagen vamos haciendo el procesado
def main():
    # ignoramos las quejas de imágenes con bajo contraste
    warnings.simplefilter("ignore") 
    """
    Procesa todas las imágenes multiespectrales en la carpeta `./data` y subcarpetas.

    Para cada imagen:
    - Lee la imagen y verifica que tenga 13 bandas espectrales.
    - Extrae y normaliza las bandas RGB.
    - Guarda la imagen resultante en formato PNG en la carpeta `./data/results`.
    - Muestra una barra de progreso durante el procesamiento.

    Además:
    - Crea la carpeta `results` si no existe.
    - Ignora advertencias relacionadas con bajo contraste para evitar saturar la salida.
        """
    for img in tqdm(images):
        ms = read_ms(img)
        rgb = get_rgb(ms)
        save_png(img, rgb)


if __name__ == "__main__":
    main()

# ------ Mismo ejemplo pero usando multiprocesado para acelerar el proceso -------
# se puede usar el process para todos los cores de la cpu o el thread para solo los hilos
import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures import ThreadPoolExecutor

# llamamos a los métodos anteriores excepto el main que haremos el procesado usando multiproceso
def generate_rgb(img):    
    ms = read_ms(img)
    rgb = get_rgb(ms)
    save_png(img, rgb)


num_cores = multiprocessing.cpu_count()
#with ThreadPoolExecutor() as executor:
with ProcessPoolExecutor(max_workers=num_cores) as pool:
    with tqdm(total=len(images)) as progress:
        futures = []
        for img in images:
            future = pool.submit(generate_rgb, img)
            future.add_done_callback(lambda p: progress.update())
            futures.append(future)

        for future in futures:
            future.result()