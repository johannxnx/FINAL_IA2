# Prompts de la demostración — Qwen 3

Usar estos textos con `qwen3:4b-instruct`, seleccionado explícitamente en Ollama o en el proveedor local de VS Code. Son entradas para el modelo; las respuestas deben obtenerse durante una ejecución real.

La variante final Instruct está orientada a responder instrucciones de chat. Mantener la etiqueta exacta durante la demostración: forma parte de la configuración que se comprueba.

## 1. Primera consulta breve

```text
Responde en español, en un máximo de tres frases. Explica qué significa ejecutar un modelo de lenguaje localmente y menciona una limitación práctica.
```

Desde PowerShell, dentro de `practica`:

```powershell
python demo.py --prompt "Responde en español, en un máximo de tres frases. Explica qué significa ejecutar un modelo de lenguaje localmente y menciona una limitación práctica." --evidencia primera_consulta.json
```

## 2. Revisar la función con error en VS Code

Abrir `ejemplos/suma_con_error.txt`, adjuntar su contenido al chat o pegarlo después del prompt:

```text
Revisa esta función Python. Su requisito es devolver la suma de dos números.
1. Identifica el error con una frase.
2. Propón la función corregida sin añadir importaciones ni dependencias.
3. Indica el resultado esperado para (2, 3), (-4, 1) y (0, 0).
No afirmes que ejecutaste pruebas. Responde en español y de forma breve.

def suma(a, b):
    return a - b

```

Mostrar después el código correcto y las pruebas locales. Comparar la respuesta del chat con lo observado; una respuesta convincente también puede contener errores.

## 3. Solicitar una salida JSON verificable

```text
Devuelve únicamente un objeto JSON válido con una sola clave llamada "codigo".
Corrige esta función que debería sumar: def suma(a, b): return a - b.
El valor debe contener la función Python suma(a, b) corregida en UNA SOLA LÍNEA.
No incluyas saltos de línea ni secuencias de escape.
No incluyas Markdown, explicaciones, importaciones, llamadas ni texto fuera del JSON.
```

Este es el contrato de formato, no una evidencia de que el modelo lo haya cumplido:

```json
{"codigo":"def suma(a, b): return a + b"}
```

Para pedirla al modelo y ejecutar la verificación limitada:

```powershell
python demo.py --verificar-suma --evidencia suma_verificada.json
```

El cliente utiliza su propio prompt para solicitar el mismo contrato. La petición de una sola línea evita la ambigüedad entre saltos de línea y secuencias literales de escape encontrada durante el ensayo. Si falla la comprobación, conservar la salida y explicar el motivo antes de repetir con otro nombre de evidencia. La respuesta válida registrada en `suma-verificada.json` se obtuvo en una nueva consulta; no se manipuló la salida del modelo para hacerla pasar.

## 4. Explicar la arquitectura

```text
Explica este flujo en español y en cinco pasos como máximo:
VS Code o cliente Python -> http://127.0.0.1:11434 -> Ollama -> qwen3:4b-instruct descargado -> respuesta.
Distingue el editor, el ejecutor y el modelo. Indica qué se descarga inicialmente y qué ocurre durante la inferencia local. No supongas que todas las funciones de una extensión funcionan sin Internet.
```

## 5. Practicar los límites de la solución

```text
Actúa como examinador de una práctica de Qwen 3 local con Ollama y VS Code.
Haz cinco preguntas breves, una por cada tema: selección de modelo, memoria, API local, integración con el editor y validación del código.
No inventes resultados ni tiempos de nuestro equipo. Espera mis respuestas antes de evaluarlas.
```

## 6. Interpretar una evidencia real

```text
Voy a pegar un registro real de una consulta local. Explica únicamente los campos que estén presentes: nombre del modelo, fecha, tiempo de carga, tiempo de generación y cantidad de tokens.
Si una duración de Ollama está expresada en nanosegundos, explica que dividir entre 1 000 000 000 la convierte a segundos.
Distingue el tiempo informado por el servidor del tiempo total medido por el cliente.
No inventes métricas faltantes ni concluyas que un resultado representa todos los usos posibles.
```

Antes de pegar cualquier registro, comprobar que no incluya información personal o contenido que no se desee compartir en el chat utilizado. Para la práctica, mantener seleccionado el proveedor local.
