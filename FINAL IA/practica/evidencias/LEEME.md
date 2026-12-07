# Evidencias de la práctica

Los registros conservan la salida real de Ollama. Las fechas JSON están en UTC; el equipo y la exposición utilizan la hora de Guatemala.

## Resultados finales de Qwen 3 Instruct

- `inferencia-final.json`: respuesta breve en español de `qwen3:4b-instruct`; 7,83 s observados en el cliente, incluida la carga; 39,75 tokens/s durante generación.
- `suma-verificada.json`: una nueva consulta corrigió la resta en una suma; 0,47 s y 41,19 tokens/s. El AST y los tres casos son correctos. No se ejecutó código arbitrario del modelo.
- `integracion-vscode.json`: resultado de la prueba real de la API de modelos de VS Code. Consultar su campo `estado`; no confundir instalar una extensión con comprobar una consulta del editor.

## Intentos conservados para explicar decisiones

- `inferencia-01.json`: tiempo de espera con la configuración inicial de GPU.
- `inferencia-02.json` e `inferencia-03.json`: el cliente inicial aceptó respuestas truncadas de la variante Thinking. Aunque sus registros antiguos dicen `correcto`, **no son respuestas válidas para la demostración**. La versión actual rechaza `done_reason: length`.
- `inferencia-04.json`: la versión corregida rechazó explícitamente otra salida truncada de Thinking.
- `suma-01.json`: prueba con la variante Thinking inicial; no corresponde al modelo final.
- `suma-final.json`: primer intento con Instruct rechazado porque devolvió una secuencia literal de salto de línea y el código no tenía sintaxis válida. Se ajustó el prompt para pedir una función en una sola línea y se hizo una nueva consulta, registrada en `suma-verificada.json`.

La variante final es `qwen3:4b-instruct`, identificada por el digest de Ollama. El servidor de la práctica arrancó en `127.0.0.1:11434` con nube deshabilitada y backend CUDA 12. Los tiempos son mediciones de estas consultas, no un benchmark ni una garantía de otras ejecuciones.
