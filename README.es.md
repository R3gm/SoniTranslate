# Recall.ai: API para transcribir reuniones

Si buscas una API para transcribir reuniones, mira [Recall.ai](https://www.recall.ai/product/meeting-transcription-api?utm_source=github&utm_medium=sponsorship&utm_campaign=r3gm-sonitranslate), una API que graba reuniones de Zoom, Google Meet, Microsoft Teams, presenciales y más.

<h1 align="center">🎥 SoniTranslate 🈷️</h1>

<p align="center"><a href="README.md">English</a> · <strong>Español</strong></p>

## 🎬 Traducción de videos con audio sincronizado 🌐

SoniTranslate es una aplicación web potente y fácil de usar que te permite traducir videos a distintos idiomas. Este repositorio contiene el código de la interfaz web de SoniTranslate, construida con la biblioteca Gradio para ofrecer una experiencia fluida e interactiva.

| Descripción | Enlace |
| ----------- | ---- |
| 📙 Notebook de Colab | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/R3gm/SoniTranslate/blob/main/SoniTranslate_Colab.ipynb) |
| 🎉 Repositorio | [![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-black?style=flat-square&logo=github)](https://github.com/R3gm/SoniTranslate/) |
| 🚀 Demo en línea | [![Hugging Face Spaces](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Spaces-blue)](https://huggingface.co/spaces/r3gm/video_dubbing_sonitr_demo) |

## La interfaz web de SoniTranslate, que funciona en el navegador y está hecha con la biblioteca Gradio
![image](https://github.com/R3gm/SoniTranslate/assets/114810545/0d71fbf4-e9f0-4f8f-944e-8f3f1ea6a019)

## Cómo usar el proyecto: guía en video

Para entender bien el proyecto, te recomendamos este video tutorial de [DEV-MalletteS](https://github.com/DEV-MalletteS). Puedes verlo en YouTube haciendo clic en la miniatura:

[![Ver el video](https://img.youtube.com/vi/SmGkFaSzq_Q/0.jpg)](https://www.youtube.com/watch?v=SmGkFaSzq_Q)


## Idiomas disponibles para traducir

| Código | Idioma |
|--------|--------|
| en | Inglés |
| fr | Francés |
| de | Alemán |
| es | Español |
| it | Italiano |
| ja | Japonés |
| nl | Neerlandés |
| uk | Ucraniano |
| pt | Portugués |
| ar | Árabe |
| zh | Chino simplificado |
| zh-TW | Chino tradicional |
| cs | Checo |
| da | Danés |
| fi | Finés |
| el | Griego |
| he | Hebreo |
| hu | Húngaro |
| ko | Coreano |
| fa | Persa |
| pl | Polaco |
| ru | Ruso |
| tr | Turco |
| ur | Urdu |
| hi | Hindi |
| vi | Vietnamita |
| id | Indonesio |
| bn | Bengalí |
| te | Telugu |
| mr | Maratí |
| ta | Tamil |
| jw (o jv) | Javanés |
| ca | Catalán |
| ne | Nepalí |
| th | Tailandés |
| sv | Sueco |
| am | Amárico |
| cy | Galés |
| hr | Croata |
| is | Islandés |
| ka | Georgiano |
| km | Jemer |
| sk | Eslovaco |
| sq | Albanés |
| sr | Serbio |
| az | Azerí |
| bg | Búlgaro |
| gl | Gallego |
| gu | Guyaratí |
| kk | Kazajo |
| kn | Canarés |
| lt | Lituano |
| lv | Letón |
| ml | Malayalam |
| ro | Rumano |
| si | Cingalés |
| su | Sundanés |
| et | Estonio |
| mk | Macedonio |
| sw | Suajili |
| af | Afrikáans |
| bs | Bosnio |
| la | Latín |
| my | Birmano |
| no | Noruego |
| as | Asamés |
| eu | Euskera |
| ha | Hausa |
| ht | Criollo haitiano |
| hy | Armenio |
| lo | Lao |
| mg | Malgache |
| mn | Mongol |
| mt | Maltés |
| pa | Panyabí |
| ps | Pastún |
| sl | Esloveno |
| sn | Shona |
| so | Somalí |
| tg | Tayiko |
| tk | Turcomano |
| tt | Tártaro |
| uz | Uzbeko |
| yo | Yoruba |

### Sin transcripción

| Código | Idioma |
|--------|--------|
| ay | Aimara |
| bm | Bambara |
| ceb | Cebuano |
| ny | Chichewa |
| dv | Divehi |
| doi | Dogri |
| ee | Ewe |
| gn | Guaraní |
| ilo | Ilocano |
| rw | Kinyarwanda |
| kri | Krio |
| ku | Kurdo |
| ky | Kirguís |
| lg | Luganda |
| mai | Maithili |
| or | Oriya |
| om | Oromo |
| qu | Quechua |
| sm | Samoano |
| ti | Tigriña |
| ts | Tsonga |
| ak | Akan |
| ug | Uigur |

## Ejemplo

### Audio original

https://github.com/R3gm/SoniTranslate/assets/114810545/db9e78c0-b228-4e81-9704-e62d5cc407a3



### Audio traducido

https://github.com/R3gm/SoniTranslate/assets/114810545/6a8ddc65-a46f-4653-9726-6df2615f0ef9


## Usar en Colab

Para ejecutar SoniTranslate en Colab: [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/R3gm/SoniTranslate/blob/main/SoniTranslate_Colab.ipynb)

## Instalar en tu equipo (instalación probada en Linux)

### Antes de empezar

Antes de instalar y usar SoniTranslate, tienes que hacer algunas cosas:

1. Instala los drivers de NVIDIA para CUDA 11.8.0. NVIDIA CUDA es una plataforma de computación paralela y un modelo de programación que permite usar la potencia de las tarjetas gráficas (GPU) de NVIDIA para acelerar tareas que exigen mucho cálculo. Encuentras los drivers [aquí](https://developer.nvidia.com/cuda-toolkit-archive); sigue las instrucciones del sitio para descargarlos e instalarlos.
2. Acepta el acuerdo de licencia para usar Pyannote. Necesitas una cuenta en Hugging Face y `aceptar la licencia para usar los modelos`: https://huggingface.co/pyannote/speaker-diarization y https://huggingface.co/pyannote/segmentation
3. Crea un [token de Hugging Face](https://huggingface.co/settings/tokens). Hugging Face es una plataforma de procesamiento de lenguaje natural que da acceso a modelos y herramientas de última generación. Necesitas el token para que SoniTranslate pueda descargar algunos modelos automáticamente; sigue las instrucciones del sitio de Hugging Face para crearlo. Al crear el nuevo Access Token, asegúrate de marcar "Read access to contents of all public gated repos you can access".
4. Instala [Anaconda](https://www.anaconda.com/) o [Miniconda](https://docs.anaconda.com/free/miniconda/miniconda-install/). Anaconda es una distribución libre y de código abierto de Python y R. Incluye un gestor de paquetes llamado conda que facilita instalar y administrar entornos y paquetes de Python. Sigue las instrucciones del sitio de Anaconda para descargarlo e instalarlo en tu sistema.
5. Instala Git en tu sistema. Git es un sistema de control de versiones que te ayuda a seguir los cambios de tu código y a colaborar con otros desarrolladores. Puedes instalarlo con Anaconda ejecutando `conda install -c anaconda git -y` en la terminal (hazlo después del paso 1 de la sección siguiente). Si tienes problemas para instalar Git con Anaconda, usa este enlace:
   - [Git para Linux](https://git-scm.com/download/linux)

Cuando termines estos pasos, ya puedes instalar SoniTranslate.

### Primeros pasos

Para instalar SoniTranslate, sigue estos pasos:

1. Crea un entorno de Anaconda para SoniTranslate y actívalo:

```
conda create -n sonitr python=3.10 -y
conda activate sonitr
python -m pip install pip==23.1.2 Setuptools==80.6.0
conda install pytorch==2.5.1 torchvision==0.20.1 torchaudio==2.5.1 pytorch-cuda=11.8 -c pytorch -c nvidia
```

2. Clona este repositorio de GitHub y entra en la carpeta:
```
git clone https://github.com/r3gm/SoniTranslate.git
cd SoniTranslate
```

3. Instala los paquetes necesarios:

```
pip install -r requirements_base.txt -v
pip install -r requirements_extra.txt -v
pip install onnxruntime-gpu
```

4. Instala [ffmpeg](https://ffmpeg.org/download.html). FFmpeg es un proyecto de software libre que ofrece bibliotecas y programas para trabajar con contenido multimedia; lo necesitas para procesar los archivos de audio y video. Puedes instalarlo con Anaconda ejecutando `conda install -y ffmpeg` en la terminal (recomendado). Si tienes problemas para instalarlo con Anaconda, usa este enlace: (https://ffmpeg.org/ffmpeg.html). Una vez instalado, comprueba que esté en el PATH ejecutando `ffmpeg -h` en la terminal. Si no aparece ningún error, está todo listo.

5. Instalación opcional:

Después de instalar FFmpeg, puedes instalar estos paquetes opcionales.


[Piper TTS](https://github.com/rhasspy/piper) es un sistema de texto a voz neuronal, rápido y local, que suena muy bien y está optimizado para la Raspberry Pi 4. Se usa en muchos proyectos. Sus voces se entrenan con VITS y se exportan a onnxruntime.

```
pip install -q piper-tts==1.2.0
```

[Coqui XTTS](https://github.com/coqui-ai/TTS) es un modelo de texto a voz (TTS) que genera voces realistas en distintos idiomas. Puede clonar una voz a partir de un audio corto, ¡e incluso hacerla hablar en otro idioma! Es como tener un imitador de voces personal para cualquier texto.

```
pip install -q -r requirements_xtts.txt
pip install -q TTS==0.21.1  --no-deps
```


### Ejecutar SoniTranslate

Para ejecutar SoniTranslate en tu equipo, asegúrate de que el entorno de conda `sonitr` esté activo:

```
conda activate sonitr
```

Guarda tu token de Hugging Face como variable de entorno en Linux:

```
export YOUR_HF_TOKEN="YOUR_HUGGING_FACE_TOKEN"
```

Después entra en la carpeta `SoniTranslate` y ejecuta `app_rvc.py`:

```
python app_rvc.py
```
Cuando la terminal muestre la `local URL` `http://127.0.0.1:7860`, abre esa dirección en el navegador para entrar a la interfaz de SoniTranslate.

### Detener y cerrar SoniTranslate

En la mayoría de los entornos, puedes detenerlo con Ctrl+C en la terminal donde ejecutaste `app_rvc.py`. Eso interrumpe el programa y cierra la aplicación de Gradio.
Para desactivar el entorno de conda, usa este comando:

```
conda deactivate
```

Así se desactiva el entorno `sonitr` y vuelves al entorno base o al Python global.

### Empezar de cero

Si necesitas empezar de cero, borra la carpeta `SoniTranslate` y elimina el entorno de conda `sonitr` con estos comandos:

```
conda deactivate
conda env remove -n sonitr
```

Con el entorno `sonitr` eliminado, puedes hacer una instalación limpia.

### Notas

- También puedes guardar tu token de Hugging Face como variable de entorno permanente con:

```
conda activate sonitr
conda env config vars set YOUR_HF_TOKEN="YOUR_HUGGING_FACE_TOKEN_HERE"
conda deactivate
```

- Para usar la API de GPT de OpenAI para traducir, generar voz o transcribir, guarda tu clave de API de OpenAI como variable de entorno, entre comillas:

```
conda activate sonitr
conda env config vars set OPENAI_API_KEY="your-api-key-here"
conda deactivate
```

## Argumentos de línea de comandos

El script `app_rvc.py` acepta argumentos para ajustar su comportamiento. Esta es una guía breve:

| Argumento | Predeterminado | Valor | Descripción |
|------------------|---------|-------|-------------|
| --theme          | Taithrah/Minimal | Texto | Define el tema de la interfaz. Los temas están en la [galería de temas](https://huggingface.co/spaces/gradio/theme-gallery). |
| --language       | english | Texto | Elige el idioma de la interfaz. Opciones: afrikaans, arabic, azerbaijani, chinese_zh_cn, english, french, german, hindi, indonesian, italian, japanese, korean, marathi, persian, polish, portuguese, russian, spanish, swedish, turkish, ukrainian, vietnamese. |
| --verbosity_level| info    | Texto | Define el nivel de detalle del registro: debug, info, warning, error o critical. |
| --public_url     |    | Booleano | Activa un enlace público. |
| --cpu_mode     |    | Booleano | Activa el modo CPU, para usar el programa sin aceleración por GPU. |
| --logs_in_gui    |    | Booleano | Muestra las operaciones realizadas en Logs (obsoleto). |

Ejemplo de uso:
```
python app_rvc.py --theme aliabid94/new-theme --language french
```
Este comando usa un tema personalizado y elige el francés como idioma de la interfaz.
Puedes ajustar estos argumentos según lo que prefieras y necesites.

## 📖 Novedades

🔥 2024/18/05: detalles de la nueva actualización
   - Nueva opción de reducción de superposición (Overlap Reduction)
   - Integración de la clave de API de OpenAI para transcribir, traducir y generar voz
   - Más tipos de salida: subtítulos por hablante, audio de sonido separado y video solo con subtítulos
   - Acceso a una versión de Whisper con mejor rendimiento para transcribir voz, en la [página de Whisper en Hugging Face](https://huggingface.co/models?pipeline_tag=automatic-speech-recognition&sort=trending&search=whisper). Copia el ID del repositorio y pégalo en la sección 'Whisper ASR model' de 'Advanced Settings'; por ejemplo, `kotoba-tech/kotoba-whisper-v1.1` para transcribir japonés, [disponible aquí](https://huggingface.co/kotoba-tech/kotoba-whisper-v1.1)
   - Compatibilidad con subtítulos ASS y procesamiento por lotes con subtítulos
   - Mejora de la voz antes de transcribir
   - Modo CPU con `app_rvc.py --cpu_mode`
   - El TTS ahora admite hasta 12 hablantes
   - Integración de OpenVoiceV2 para imitar voces
   - De PDF a videolibro (muestra las imágenes del PDF)
   - Interfaz traducida al persa y al afrikáans
   - **Nuevos idiomas**:
     - **Compatibilidad completa**: estonio, macedonio, malayo, suajili, afrikáans, bosnio, latín, birmano, noruego, chino tradicional, asamés, euskera, hausa, criollo haitiano, armenio, lao, malgache, mongol, maltés, panyabí, pastún, esloveno, shona, somalí, tayiko, turcomano, tártaro, uzbeko y yoruba
     - **Sin transcripción**: aimara, bambara, cebuano, chichewa, divehi, dogri, ewe, guaraní, ilocano, kinyarwanda, krio, kurdo, kirguís, luganda, maithili, oriya, oromo, quechua, samoano, tigriña, tsonga, akan y uigur

🔥 2024/03/02: Se conservan los nombres de archivo en la salida. Ahora se pueden enviar varios archivos a la vez, indicando sus rutas, carpetas o URL separadas por comas. Procesamiento de una lista de reproducción completa de YouTube. Sobre los [sitios compatibles](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md), ten en cuenta que no todos funcionan igual de bien. Nueva opción para desactivar la diarización. Subtítulos suaves (soft subtitles). Formatos de salida (MP3, MP4, MKV, WAV y OGG), y arreglos en la lectura de archivos y en la diarización.

🔥 2024/02/22: Se agregó freevc para imitar voces, se arregló la pista sin voz y se dividen los segmentos. Nuevos idiomas (sueco, amárico, galés, croata, islandés, georgiano, jemer, eslovaco, albanés, serbio, azerí, búlgaro, gallego, guyaratí, kazajo, canarés, lituano, letón, malayalam, rumano, cingalés y sundanés). Nuevas traducciones de la interfaz (español, francés, alemán, italiano, japonés, chino simplificado, ucraniano, árabe, ruso, turco, indonesio, portugués, hindi, vietnamita, polaco, sueco, coreano, maratí y azerí). Con un archivo de subtítulos, sin alinear y sin necesidad del archivo multimedia para procesar el SRT. Subtítulos incrustados en el video. La cola acepta varias tareas a la vez. Aviso con sonido. Se puede continuar el proceso desde el último punto guardado. Regulación de la velocidad de aceleración.

🔥 2024/01/16: Más idiomas (tailandés, nepalí, catalán, javanés, tamil, maratí, telugu, bengalí e indonesio), llegada de Whisper large v3, opciones de la interfaz configurables, integración de BARK, Facebook-mms, Coqui XTTS y Piper-TTS. También se sumaron herramientas para separar audio, creación de WAV para XTTS, uso de un archivo SRT como base para traducir, traducción de documentos, edición manual de hablantes y opciones de salida flexibles (video, audio, subtítulos).

🔥 2023/10/29: Edición y descarga del subtítulo traducido, y opciones de volumen y velocidad.

🔥 2023/08/03: Cambio de las opciones predeterminadas y vista de carpetas de las descargas.

🔥 2023/08/02: Se agregaron árabe, checo, danés, finés, griego, hebreo, húngaro, coreano, persa, polaco, ruso, turco, urdu, hindi y vietnamita. 🌐

🔥 2023/08/01: Opciones para usar modelos RVC.

🔥 2023/07/27: Arreglo de algunos errores al procesar el video y el audio.

🔥 2023/07/26: Nueva interfaz y opciones de mezcla.


## Contribuir

¡Las contribuciones de la comunidad son bienvenidas! Si tienes ideas, errores para reportar o funciones para pedir, abre un issue o envía un pull request. Para más información, consulta las pautas de contribución.

## Créditos

Este proyecto se apoya en varios proyectos de código abierto. Queremos reconocer y agradecer a quienes contribuyen en estos repositorios:

- [PyTorch](https://github.com/pytorch/pytorch)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [Gradio](https://github.com/gradio-app/gradio)
- [edge-tts](https://github.com/rany2/edge-tts)
- [deep-translator](https://github.com/nidhaloff/deep-translator)
- [pyannote-audio](https://github.com/pyannote/pyannote-audio)
- [WhisperX](https://github.com/m-bain/whisperX)
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- [CTranslate2](https://github.com/OpenNMT/CTranslate2)
- [Transformers](https://github.com/huggingface/transformers)
- [FFmpeg](https://github.com/FFmpeg/FFmpeg)
- [Piper](https://github.com/rhasspy/piper)
- [Coqui TTS](https://github.com/coqui-ai/TTS)
- [pypdf](https://github.com/py-pdf/pypdf)
- [OpenVoice](https://github.com/myshell-ai/OpenVoice)

## Licencia
Aunque el código se distribuye bajo la licencia Apache 2, los modelos o pesos pueden tener restricciones comerciales, como pasa con la diarización de pyannote.

> Esta es una traducción del [README original en inglés](README.md). Si hay diferencias, vale la versión en inglés.
