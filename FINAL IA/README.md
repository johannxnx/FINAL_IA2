# Hands On 8 — Qwen 3 local con Ollama y VS Code

**Integrantes:** Johan Moises Cardona Rosales y Estiben Yair Lopez Leveron.  
**Modelo único de la práctica:** `qwen3:4b-instruct`.

**Actualización del 18 de noviembre:** se incorporaron las preguntas adicionales del docente. Estudiar primero [los cinco ejes del correo](practica/RESPUESTAS_5_EJES.md) y después [las 30 preguntas del PDF, con respuestas](practica/BANCO_PREGUNTAS_PDF.md). La presentación conserva diez diapositivas y el guion de nueve minutos; sus notas y el cierre están alineados con esos ejes. Qwen 3 sigue siendo el modelo permitido elegido, aunque los documentos utilicen GPT-OSS como ejemplo.

La práctica sigue las dos fases del PDF: ejecutar un modelo en el equipo y utilizarlo desde Visual Studio Code. El flujo es **VS Code o Python → API de Ollama en este equipo → Qwen 3 → respuesta**. La presentación se prepara para diez diapositivas y una exposición de nueve minutos, dejando un minuto de margen.

## Empezar en este equipo

**La forma más fácil:** hacer doble clic en [INICIAR_DEMO.cmd](INICIAR_DEMO.cmd). El lanzador prepara Ollama, comprueba el modelo y ejecuta la demostración de suma. Mantiene la ventana abierta para leer el resultado.

Para exponer, abrir la [presentación de diez diapositivas](outputs/hands-on-8/output.pptx) y seguir el [guion de nueve minutos](practica/GUIA_EXAMEN.md). Para el editor, hacer doble clic en [ABRIR_VSCODE.cmd](ABRIR_VSCODE.cmd).

Abrir esta carpeta en VS Code. Abrir **Terminal → New Terminal** y comprobar que la terminal esté situada en la raíz del proyecto.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\practica\preparar.ps1
python .\practica\demo.py --diagnostico
```

El primer comando inicia Ollama si no estaba abierto. El segundo comprueba el servidor y el modelo; si falta el modelo, descargarlo con:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\practica\preparar.ps1 -DescargarModelo
```

La descarga inicial necesita Internet y espacio en disco. La variante final es **Qwen 3 4B Instruct**, identificador `qwen3:4b-instruct`, de unos 2,5 GB, con digest de referencia `0edcdef34593`. Pertenece a la familia permitida Qwen 3. El servidor y el modelo deben permanecer disponibles para las consultas locales. [Ficha de la variante](https://ollama.com/library/qwen3:4b-instruct).

En este equipo se utiliza el backend de compatibilidad `cuda_v12`, que permitió generar respuestas durante la comprobación. La variante Instruct se eligió para obtener respuestas breves de chat. La ejecución requiere memoria adicional a la ocupada por los pesos.

La configuración de Ollama quedó guardada para futuros inicios de esta cuenta de Windows: backend CUDA 12, nube de Ollama deshabilitada y contexto predeterminado de 4096 tokens. El ajuste de gráficos CUDA también se conserva como parte de esa configuración comprobada; no se atribuye a ese ajuste aislado la solución del fallo.

## Demostración de un minuto

Desde la raíz de esta carpeta:

```powershell
python .\practica\demo.py --prompt "Explica en dos frases qué es un modelo de lenguaje local."
python .\practica\demo.py --verificar-suma
python -m unittest discover -v -s .\practica
```

El primer comando solicita una respuesta a Qwen 3. El segundo le pide una función de suma y valida su estructura y tres casos. El último comprueba el cliente y el ejemplo mediante pruebas locales. La verificación de la respuesta generada interpreta únicamente la operación permitida; no ejecuta programas arbitrarios escritos por el modelo.

Para conservar una ejecución real, añadir `--evidencia` y un nombre nuevo:

```powershell
python .\practica\demo.py --verificar-suma --evidencia ensayo-01.json
```

Los registros quedan en `practica/evidencias`. No se sobrescriben los anteriores. Una ejecución fallida también debe conservarse y explicarse como fallo.

## Usar Qwen 3 en el chat de VS Code

La configuración utiliza la extensión oficial **Ollama**, identificador `Ollama.ollama`, instalada en versión `0.0.14`; el editor observado es VS Code `1.145.3`. La extensión requiere VS Code 1.127 o posterior. [Documentación oficial de la integración](https://docs.ollama.com/integrations/vscode).

La conexión del editor **ya se comprobó**: una petición real mediante la API de modelos de VS Code pasó por la extensión oficial, seleccionó `qwen3:4b-instruct` y recibió `LOCAL_OK`. El registro está en `practica/evidencias/integracion-vscode.json`. La prueba automática confirma esa ruta; ustedes deben ensayar también la selección y la consulta visibles en el panel de chat.

`ABRIR_VSCODE.cmd` utiliza la copia portátil oficial de VS Code 1.145.3 preparada en este proyecto y su perfil comprobado; si esa copia no existe, abre el editor instalado. Se utilizó la copia portátil porque el editor instalado tenía una actualización pendiente.

1. Iniciar Ollama y comprobar `qwen3:4b-instruct` con el diagnóstico anterior.
2. Abrir **Chat** en VS Code.
3. Abrir el selector de modelos situado junto al cuadro de entrada.
4. Elegir explícitamente **Ollama → qwen3:4b-instruct**. También puede aparecer la otra variante Qwen 3 de los ensayos: comprobar la etiqueta completa antes de enviar cada consulta.
5. Pegar el prompt de revisión de [PROMPTS.md](practica/PROMPTS.md) junto con `practica/ejemplos/suma_con_error.txt`.
6. Comparar la corrección propuesta con `practica/ejemplos/suma.py` y ejecutar las pruebas.

Si el modelo no aparece, abrir la paleta con `Ctrl+Shift+P`, ejecutar **Ollama: Refresh Models** y, si hace falta, **Ollama: Diagnose Models**. La extensión utiliza `http://127.0.0.1:11434`; los modelos locales no requieren iniciar sesión en Ollama. [Extensión oficial y solución de problemas](https://marketplace.visualstudio.com/items?itemName=Ollama.ollama).

El proyecto fija ese endpoint y utiliza la variante Instruct para mantener consultas breves. Para esta demostración se utilizan preguntas pequeñas; un flujo con muchos archivos o agentes necesita más contexto y memoria. No seleccionar otro modelo ni un modelo de nube.

## Si se lleva a otra computadora

Instalar [Ollama para Windows](https://ollama.com/download/windows), [VS Code](https://code.visualstudio.com/) y Python 3.10 o posterior. Instalar la extensión oficial de Ollama desde el editor. También puede usarse PowerShell:

```powershell
winget install --id Ollama.Ollama --exact
code --install-extension Ollama.ollama
```

Abrir una terminal nueva después de instalar y ejecutar `preparar.ps1 -DescargarModelo`. El modelo se guarda en el almacenamiento de Ollama del usuario; copiar el proyecto no copia sus pesos. No hace falta instalar paquetes Python adicionales para `demo.py`.

## Qué deben preparar Johan y Estiben

- Leer y ensayar el [guion del examen](practica/GUIA_EXAMEN.md), que incluye tiempos, reparto de temas, cinco preguntas de estudio y recuperación ante fallos.
- Ensayar los [prompts](practica/PROMPTS.md) y explicar la diferencia entre editor, ejecutor y modelo.
- Comprobar modelo, servidor, chat y proyector antes de salir; llevar cargador y respaldo.
- Presentarse y demostrar el funcionamiento en el examen. Cada integrante debe poder explicar su parte y el flujo completo.

## Evidencia y fuentes

La preparación permitió identificar dos ajustes necesarios: elegir una variante orientada a instrucciones y usar el backend CUDA compatible con este equipo. La etiqueta inicial `qwen3:4b` resolvía una variante Thinking que agotaba el límite de salida en razonamiento; por eso la entrega utiliza explícitamente `qwen3:4b-instruct`. Una prueba con CUDA 13 agotó el tiempo de espera, mientras que CUDA 12 produjo texto. Estos resultados justifican la configuración elegida; no constituyen un diagnóstico general del controlador ni una garantía para otros equipos.

Resultados reales de `qwen3:4b-instruct` registrados el 17 de noviembre de 2026, hora de Guatemala:

| Comprobación | Resultado | Registro |
|---|---|---|
| Consulta breve en español | Correcta; 7,83 s medidos por el cliente, incluyendo la carga; 39,75 tokens/s de generación. | `practica/evidencias/inferencia-final.json` |
| Corrección de suma | JSON y AST válidos; tres casos correctos; 0,47 s; 41,19 tokens/s de generación. | `practica/evidencias/suma-verificada.json` |
| Integración real con VS Code | Correcta; proveedor `ollama-models`, modelo final seleccionado y respuesta `LOCAL_OK`. La prueba completa duró 12,597 s, incluyendo activación y preparación. | `practica/evidencias/integracion-vscode.json` |
| Pruebas del cliente y ejemplo | 17 pruebas aprobadas. | Suite `practica/test_demo.py` y `practica/ejemplos/test_suma.py`. |

Las latencias de las dos consultas Python corresponden a tareas diferentes: la primera incluyó unos 5,85 s de carga del modelo; en la segunda ya estaba cargado. Los tokens por segundo reflejan la fase de generación informada por Ollama y no la latencia total. El tiempo de la prueba de VS Code incluye su preparación y activación; no representa la inferencia aislada. Son observaciones de este ensayo, no promesas para otras tareas.

Los archivos anteriores `inferencia-01.json` a `inferencia-04.json`, `suma-01.json` y `suma-final.json` conservan los intentos de preparación. En particular, `suma-final.json` registra un fallo de formato: la respuesta contenía una secuencia literal de salto de línea. Se aclaró el prompt para pedir una función en una sola línea y se hizo una nueva consulta; `suma-verificada.json` guarda la respuesta real válida, sin reescribir la salida del modelo.

Consultar los registros reales de `practica/evidencias` y el [registro de fuentes](fuentes/registro_fuentes.md). La conexión del editor está respaldada por su petición y respuesta registradas, además de la configuración. Una prueba sin conexión a Internet solo se declara superada si se ejecutó y se registró.

El PDF utiliza otro modelo como ejemplo; esta implementación selecciona Qwen 3 para respetar los lineamientos del examen. El contenido del video enlazado no pudo recuperarse automáticamente; no se atribuye al video una transcripción inventada.
