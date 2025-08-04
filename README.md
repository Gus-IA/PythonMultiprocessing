# 🌍 Procesamiento de Imágenes Multiespectrales `.tif`

Este repositorio contiene un script en Python para procesar imágenes multiespectrales en formato `.tif`, extrayendo y normalizando las bandas RGB (Rojo, Verde y Azul), y guardando el resultado como imágenes `.png`. 

Ideal para trabajar con datasets como Sentinel-2 u otros sensores multiespectrales con 13 bandas.


## 🧠 Funcionalidades

- 📂 Carga automática de imágenes `.tif` desde subdirectorios en `./data`
- ✅ Verificación de imágenes con 13 bandas espectrales
- 🌈 Extracción y normalización de las bandas RGB
- 💾 Exportación de imágenes procesadas como `.png`
- ⚡ Procesamiento paralelo con múltiples núcleos para mayor velocidad
- 📊 Barra de progreso con `tqdm`


### Instalación de dependencias

Para instalar las dependencias necesarias, puedes usar el siguiente comando:

```bash
pip install -r requirements.txt

🧑‍💻 Autor

Desarrollado por Gus como parte de su aprendizaje en Python e IA.
