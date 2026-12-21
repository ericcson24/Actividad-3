# 101_SpecLab

Laboratorio 3 de Procesamiento del Lenguaje Natural (Máster en IA, U-tad).
Autor: Eric Kowalski Zaremba.

Asistente hecho con Streamlit, LangChain, Pydantic y ChromaDB que ayuda a definir una aplicación y genera dos documentos:

- `PRD.md`: introducción, objetivos, casos de uso e historias de usuario con criterios de aceptación.
- `docu_tech.md`: tecnologías propuestas, organización, reglas de desarrollo, fuentes del corpus y decisiones pendientes.
- Opcional: `historias_usuario.csv` para importar las historias en Jira.

Parte de la plantilla del profesor (`RicardoMoya/101_SpecLab_template`), completando los archivos que venían vacíos.

App desplegada: https://actividad3-speclab.streamlit.app

## Cómo ejecutarlo

Necesitas Python 3.10 o superior y una API key de Google AI Studio (Gemini).

```bash
pip install -r requirements.txt

# 1. Indexar el corpus (crea la carpeta chroma_db)
export GOOGLE_API_KEY="tu_clave"        # en Windows: $env:GOOGLE_API_KEY="tu_clave"
python indexador.py

# 2. Lanzar la app
streamlit run app.py
```

La API key no está en el repositorio. La app la busca en este orden:

1. `.streamlit/secrets.toml` con la línea `GOOGLE_API_KEY = "tu_clave"` (en Streamlit Cloud, en *Settings → Secrets*). Este archivo está en `.gitignore`.
2. La variable de entorno `GOOGLE_API_KEY`.
3. Si no encuentra ninguna, la pide en la barra lateral.

Si no existe la base documental, en la barra lateral aparece el botón «Indexar corpus», que ejecuta el mismo indexador. Así la app desplegada funciona aunque `chroma_db/` no esté en el repositorio.

## Archivos

- `app.py`: interfaz de Streamlit, estado de la sesión y control de las fases.
- `config.py`: rutas y parámetros (modelos, colección, k de la búsqueda, tamaño de lote).
- `esquemas.py`: modelos Pydantic del PRD y del documento técnico.
- `prompts.py`: prompts de las cadenas.
- `cadenas.py`: cadenas de LangChain para la conversación, el PRD y el documento técnico.
- `indexador.py`: carga los Markdown del corpus y los guarda en ChromaDB.
- `rag.py`: búsqueda en ChromaDB.
- `exportadores.py`: pasa los documentos a Markdown y las historias a CSV.
- `corpus/`: fichas técnicas del profesor (46 documentos).
- `ejemplos/`: PRD, documento técnico y CSV generados con la app (ejemplo de reservas de pistas de pádel).

## Funcionamiento

Hay un único asistente y una única conversación. Python decide la fase y qué cadena se ejecuta con los botones; no hay agentes ni LangGraph.

1. **Fase de producto**: el asistente hace preguntas sobre la aplicación. Con «Generar PRD» se genera el PRD con `with_structured_output(PRD)` y Pydantic lo valida.
2. **Fase técnica**: con «Pasar a preferencias técnicas» el asistente pregunta por tecnologías y restricciones, que se van guardando.
3. **Documento técnico**: con «Generar documento técnico» se busca en ChromaDB con cada preferencia (k=3), se juntan los documentos sin repetir y se pasan al modelo con su ruta (`Fuente: 02_backend/flask.md`). Las fuentes que no vienen del corpus se quitan. **Es el único momento en que se consulta el RAG.**

El historial se guarda en `st.session_state` y se pasa al modelo con `MessagesPlaceholder`. Si después de generar un documento se pide un cambio, se marca como pendiente y al regenerarlo se le pasa la versión anterior para que solo cambie lo necesario. Si el modelo falla o devuelve algo que no cumple el esquema, se muestra el error y se mantiene el documento anterior.

El PRD y el documento técnico se ven en sus pestañas y se descargan en Markdown. Las descargas usan la última versión guardada, sin volver a llamar al modelo.

Cada Markdown del corpus se indexa como un documento completo (sin trocear) con `UnstructuredMarkdownLoader(mode="single")` y embeddings `gemini-embedding-001`. En los metadatos se guarda la ruta del archivo (`source`) para saber de dónde sale cada documento.

## CSV para Jira

El CSV tiene una fila por historia. Se importa en Jira desde *System → External system import → CSV* (codificación UTF-8, separador coma) y las columnas se mapean así:

| Columna del CSV | Campo de Jira | Contenido |
|---|---|---|
| `Summary` | Summary | `HU-01. Título` |
| `Issue Type` | Issue Type | `Story` |
| `Description` | Description | Enunciado, caso de uso (`CU-01`) y criterios de aceptación |
| `Labels` | Labels | `speclab` |

El identificador de la historia va en el Summary y el del caso de uso en la Description, así que la relación entre los dos se mantiene en Jira.

## Comprobaciones realizadas

Siguiendo las comprobaciones que pide la plantilla:

- **Recorrido completo** en la app desplegada: idea inicial, preguntas de aclaración, PRD, corrección del PRD (se añade el bloqueo de pistas por mantenimiento y el PRD pasa de 4 a 5 casos de uso sin perder lo anterior), preferencias técnicas, documento técnico y descarga de los tres archivos. El resultado está en `ejemplos/`.
- **Las fuentes proceden del corpus**: la pestaña «Fuentes RAG» muestra cada ficha recuperada y la consulta que la trajo, y en el documento técnico solo aparecen rutas recuperadas (por ejemplo `02_backend/flask.md`).
- **La recuperación no se ejecuta en cada turno**: el chat y el PRD no consultan ChromaDB; solo se consulta al pulsar «Generar documento técnico».
- **Sin base documental**: la barra lateral lo indica y ofrece el botón «Indexar corpus»; si se intenta generar el documento técnico, se muestra el aviso.
- **Clave no disponible o no válida**: se pide la clave en la barra lateral, y si Gemini la rechaza se muestra el error sin perder la conversación.
- **Salida estructurada no válida**: si el modelo devuelve algo que no cumple el esquema, Pydantic lanza `ValidationError`, se muestra el error y se conserva la última versión válida del documento.
- **Fallos del proveedor** (503 por saturación, 429 por límite): se muestra el error y se puede cambiar de modelo en la barra lateral y repetir.
