# Hands On 8 — Guía de implementación y defensa

**Integrantes:** Johan Moises Cardona Rosales y Estiben Yair Lopez Leveron.  
**Modelo de la práctica:** `qwen3:4b-instruct`.  
**Objetivo:** ejecutar Qwen 3 en el equipo con Ollama, usarlo desde Visual Studio Code y explicar cómo se comprobó su funcionamiento.

## Alcance de la entrega

El PDF organiza el trabajo en instalación local y conexión con VS Code. Su ejemplo GPT-OSS no se utiliza, porque los lineamientos del examen permiten únicamente DeepSeek, Qwen 3 o Llama 3.3. La práctica usa Qwen 3 en todos sus ejemplos de inferencia.

La presentación tiene un máximo de diez diapositivas. El ensayo propuesto dura nueve minutos y deja un minuto de margen. El 18 de noviembre se incorporaron el PDF **Preguntas Hands On 8**, con 30 preguntas en seis secciones, y los cinco ejes del correo del docente. Sirven para preparar la defensa; no se presume conocer cuáles cinco se elegirán el día del examen.

Para estudiar, empezar por [las cinco respuestas orales del correo](RESPUESTAS_5_EJES.md) y ampliar con [las 30 preguntas y respuestas del PDF](BANCO_PREGUNTAS_PDF.md). Las preguntas adicionales de esta guía son repaso complementario. No hace falta convertir el banco completo en diapositivas: el objetivo sigue siendo presentar la implementación y argumentar sus decisiones.

El equipo revisado tiene aproximadamente 16 GB de RAM y una NVIDIA GeForce RTX 3050 Laptop de 6 GB. Se eligió `qwen3:4b-instruct` por su tamaño y para mantener una demostración breve. El tamaño del archivo descargado no equivale al uso total de memoria: la ejecución necesita espacio adicional para contexto y operaciones.

La variante final es **Qwen 3 4B Instruct**, de unos 2,5 GB, con digest de referencia `0edcdef34593`. La etiqueta exacta importa: la etiqueta inicial `qwen3:4b` resolvía una variante Thinking que consumía la salida en razonamiento y producía respuestas truncadas con el presupuesto utilizado. Se eligió Instruct para el chat breve del examen, dentro de la misma familia permitida. [Ficha oficial](https://ollama.com/library/qwen3:4b-instruct).

En este equipo se comprobó generación mediante `cuda_v12`, después de que una prueba con CUDA 13 agotara su tiempo de espera. El arranque preparado usa la compatibilidad comprobada. La variable de configuración de gráficos CUDA no demuestra por sí sola la causa del fallo; no atribuirle una mejora que no se haya aislado experimentalmente. Las 17 pruebas del cliente pasan; las métricas del modelo deben corresponder a ejecuciones de la variante final.

Para iniciar la demostración sin escribir comandos, hacer doble clic en `INICIAR_DEMO.cmd`, en la raíz del proyecto. Para el editor utilizar `ABRIR_VSCODE.cmd` y para la exposición abrir `outputs/hands-on-8/output.pptx`. La configuración de Ollama se conservó en la cuenta de Windows para futuros arranques, con CUDA 12, contexto de 4096 tokens y nube de Ollama deshabilitada.

## Resultados comprobados del ensayo

| Evidencia final | Resultado observado |
|---|---|
| `practica/evidencias/inferencia-final.json` | Consulta en español correcta con `qwen3:4b-instruct`; 7,83 s medidos por el cliente y 39,75 tokens/s de generación. Incluyó unos 5,85 s de carga del modelo. |
| `practica/evidencias/suma-verificada.json` | Corrección real `def suma(a, b): return a + b`; JSON y AST permitidos; tres casos correctos; 0,47 s y 41,19 tokens/s de generación. |
| `practica/evidencias/integracion-vscode.json` | Integración aprobada mediante la API de modelos de VS Code 1.145.3 y la extensión oficial 0.0.14: proveedor `ollama-models`, modelo `qwen3:4b-instruct` y respuesta `LOCAL_OK`. |
| Suite del cliente y ejemplo | 17 pruebas aprobadas. |

Los registros están fechados en UTC y corresponden al 17 de noviembre de 2026 en Guatemala. Son resultados de tareas pequeñas y condiciones concretas; no representan una evaluación general de precisión ni una garantía de latencia. El tiempo del cliente incluye más fases que los tokens/s de generación. La segunda consulta aprovechó el modelo ya cargado.

La prueba completa del editor duró 12,597 s e incluyó activación y preparación; ese valor no es una medición aislada de inferencia. La prueba utilizó una copia portátil oficial de VS Code 1.145.3 porque el editor instalado tenía una actualización pendiente. `ABRIR_VSCODE.cmd` abre esa copia con el perfil comprobado cuando está disponible.

También se conservan los intentos anteriores, incluidos sus errores. `suma-final.json` no es la evidencia final aprobada: registró una respuesta con una secuencia literal de salto de línea. Se ajustó la petición para una función en una sola línea y se volvió a consultar; el resultado válido está en `suma-verificada.json`. No se transformó una salida fallida para presentarla como correcta.

## Preparación y comprobación

Ejecutar estos comandos en PowerShell. Para los comandos Python, abrir una terminal en la carpeta `practica`.

1. Comprobar que Ollama responde y que el modelo está disponible:

   ```powershell
   ollama --version
   ollama list
   ollama show qwen3:4b-instruct
   ```

2. Si falta el modelo, descargarlo antes del examen:

   ```powershell
   ollama pull qwen3:4b-instruct
   ```

3. Probar una consulta local corta:

   ```powershell
   ollama run qwen3:4b-instruct "Explica en dos frases qué es Ollama."
   ```

4. Revisar el cliente de la práctica y ejecutar una consulta con evidencia:

   ```powershell
   python demo.py --diagnostico
   python demo.py --prompt "Explica en dos frases qué significa ejecutar un modelo localmente." --evidencia consulta.json
   ```

5. Solicitar al modelo la función de suma y verificar su respuesta:

   ```powershell
   python demo.py --verificar-suma --evidencia suma.json
   python -m unittest discover -v
   ```

Los archivos de evidencia se guardan dentro de `practica/evidencias`. Elegir un nombre nuevo para cada ejecución: el cliente no sobrescribe una evidencia existente. El registro debe corresponder a la ejecución real; una respuesta esperada no sustituye un resultado obtenido.

El cliente utiliza únicamente la biblioteca estándar de Python. Envía peticiones al servidor de este equipo en `http://127.0.0.1:11434`, con el nombre de modelo fijado en `qwen3:4b-instruct`. El modo de suma solicita JSON, examina la estructura del código y comprueba tres casos mediante una interpretación limitada; no ejecuta código arbitrario generado por el modelo.

## Conexión con Visual Studio Code

Abrir la carpeta raíz del proyecto en VS Code. Se utiliza la extensión oficial **Ollama**, identificador `Ollama.ollama`, versión instalada `0.0.14`, en VS Code `1.145.3`. El recorrido de esta implementación es **Chat → selector de modelos → Ollama → qwen3:4b-instruct**. La extensión conecta con `http://127.0.0.1:11434`; los modelos locales no requieren iniciar sesión en Ollama. [Integración oficial](https://docs.ollama.com/integrations/vscode).

El PDF propone gestionar Ollama desde el selector del chat. La extensión oficial mantiene ese objetivo con la interfaz actual. Si el modelo no aparece, utilizar `Ctrl+Shift+P` y ejecutar **Ollama: Refresh Models**; después **Ollama: Diagnose Models** para revisar el canal de salida. [Extensión oficial](https://marketplace.visualstudio.com/items?itemName=Ollama.ollama).

La consulta automática mediante la API de modelos del editor ya quedó aprobada y registrada. Antes de exponer, ensayar la interacción visible: seleccionar explícitamente `qwen3:4b-instruct` y enviar una consulta desde el panel de chat. Otras variantes de Qwen 3 pueden aparecer en la lista; comprobar la etiqueta completa. No asumir que una cuenta, una extensión o todos los servicios del editor funcionan sin Internet solo porque la inferencia sea local.

Comprobar la integración con este procedimiento:

1. Mostrar el proveedor y `qwen3:4b-instruct` seleccionados en el chat.
2. Abrir `ejemplos/suma_con_error.txt`.
3. Copiar el prompt de revisión de `PROMPTS.md` y adjuntar o pegar el contenido del archivo.
4. Leer la corrección propuesta y explicar por qué `a - b` no cumple una suma.
5. Mostrar `ejemplos/suma.py` y los casos en `ejemplos/test_suma.py`.
6. Ejecutar las pruebas y explicar qué verifican. Tres casos correctos no demuestran la ausencia de todos los errores posibles.

Durante una consulta puede utilizarse `ollama ps` para comprobar el modelo cargado y su distribución entre CPU y GPU. Estar instalado, aparecer en la lista y estar cargado en memoria son estados distintos.

## Guion de exposición: 9 minutos más 1 de margen

Los temas se corresponden con una presentación de diez diapositivas. Si cambia el orden final, conservar los tiempos y el reparto de responsabilidades.

| Diapositiva | Tiempo | Expositor | Idea y evidencia que debe mostrar |
|---|---:|---|---|
| 1. Objetivo e integrantes | 0:00–0:30 | Johan | Presentar el objetivo: Qwen 3 local y uso desde VS Code. |
| 2. Requisitos y solución | 0:30–1:10 | Johan | Relacionar las dos fases del PDF con las herramientas elegidas y el modelo permitido. |
| 3. Equipo y modelo | 1:10–1:55 | Johan | Explicar la elección de `qwen3:4b-instruct` y distinguir parámetros, tamaño de descarga, RAM y VRAM. |
| 4. Instalación | 1:55–2:50 | Johan | Mostrar versión, descarga del modelo y salida de `ollama list`. |
| 5. Arquitectura | 2:50–3:40 | Johan | Explicar editor/cliente → API local → Ollama → modelo → respuesta. |
| 6. Primera prueba local | 3:40–4:30 | Estiben | Mostrar la respuesta y su evidencia real; distinguir primera carga de generación. |
| 7. Integración con VS Code | 4:30–5:30 | Estiben | Enseñar el proveedor y el modelo seleccionados y una consulta en el chat. |
| 8. Demostración de código | 5:30–7:00 | Estiben | Revisar la suma incorrecta, justificar la corrección y mostrar la verificación. |
| 9. Privacidad, coste y experiencia diaria | 7:00–8:10 | Estiben | Explicar control local, costes restantes, alcance del chat y límites de lo comprobado. |
| 10. Cinco ejes del correo | 8:10–9:00 | Ambos | Relacionar arquitectura, IDE, privacidad, economía y DX con la evidencia real. |

Reparto recomendado para estudiar: Johan domina instalación, selección del modelo y arquitectura; Estiben domina integración, demostración y validación. Ambos deben repetir el proceso completo. Presentar este reparto como propuesta de organización y describir como trabajo propio solo lo que cada integrante haya realizado y pueda explicar.

## Cinco ejes entregados por el docente

| Eje | Qué deben defender con su implementación |
|---|---|
| Arquitectura y rendimiento | Pesos descargados, RAM/VRAM, carga inicial y velocidad medida; no se hizo una comparación controlada contra la nube. |
| Integración en el IDE | Proveedor oficial Ollama y selección de Instruct en Ask; Manage Models no redirige todas las funciones de Copilot. |
| Privacidad y confidencialidad | Inferencia en loopback y nube de Ollama deshabilitada; no equivale a seguridad absoluta ni a una prueba con toda la red desconectada. |
| Democratización económica | Se evita pagar cada inferencia local, pero permanecen hardware, electricidad y mantenimiento. |
| Experiencia de usuario (DX) | Chat y corrección de código comprobados; no se demostró paridad general con ChatGPT. |

Las respuestas listas para practicar en voz alta, con evidencia y límites, están en [RESPUESTAS_5_EJES.md](RESPUESTAS_5_EJES.md). El desarrollo completo de las seis secciones del PDF está en [BANCO_PREGUNTAS_PDF.md](BANCO_PREGUNTAS_PDF.md).

## Cinco preguntas adicionales de repaso

**1. ¿Qué diferencia hay entre Ollama y Qwen 3?**  
Ollama proporciona el entorno de ejecución y la API. Qwen 3 es la familia del modelo que procesa la entrada y genera la respuesta. VS Code actúa como interfaz mediante un proveedor que se comunica con ese entorno.

**2. ¿Por qué escogieron `qwen3:4b-instruct`?**  
Cumple la familia autorizada y la variante Instruct se ajusta al chat breve. La etiqueta 4B se refiere aproximadamente a miles de millones de parámetros, no a cuatro gigabytes de RAM. Los pesos ocupan unos 2,5 GB y utilizan cuantización `Q4_K_M`. Al usar la etiqueta exacta evitamos confundirla con la variante Thinking probada al inicio. La velocidad que se muestre debe proceder de una ejecución registrada de Instruct.

**3. ¿Cómo prueban que la inferencia ocurre localmente?**  
Mostramos la URL de bucle local, el modelo descargado y una petición al servidor del equipo. Una prueba adicional consiste en repetir una consulta después de retirar la conexión a Internet, con el modelo ya descargado y el servidor en marcha. Solo se afirma que esa prueba se superó si realmente se realizó. La conectividad del editor y sus extensiones se analiza por separado.

**4. ¿Qué hace la API y cómo se verifica una respuesta?**  
El cliente envía una petición HTTP con el modelo y el prompt. Ollama devuelve la respuesta y datos de ejecución. `stream: false` permite recibir un único objeto JSON al terminar. En la demostración de suma no confiamos únicamente en el texto: verificamos su estructura y tres casos. Las métricas describen esa ejecución, no garantizan otras tareas.

**5. ¿Qué harían si el modelo responde mal o falla la demostración?**  
Primero diferenciamos un fallo de conexión, falta del modelo, falta de recursos y una respuesta incorrecta. Mostramos el diagnóstico, verificamos el nombre exacto y simplificamos la petición. Si la salida es incorrecta, explicamos el error, ajustamos el prompt y repetimos la verificación. No presentamos una respuesta esperada como si fuera evidencia obtenida.

Preguntas adicionales: ¿qué son los tokens?, ¿qué aumenta al ampliar el contexto?, ¿por qué cambia el tiempo de la primera consulta?, ¿cuándo interviene la GPU?, ¿qué parte necesita Internet para instalarse?, ¿qué límites tienen tres pruebas?, ¿qué cambiarían para un proyecto más grande?

## Problemas frecuentes

| Síntoma | Comprobación | Acción |
|---|---|---|
| `ollama` no se reconoce | Revisar instalación y terminal utilizada. | Abrir una terminal nueva después de instalar y verificar `ollama --version`. |
| Conexión rechazada en `11434` | Ejecutar el diagnóstico y comprobar que Ollama esté abierto. | Iniciar la aplicación Ollama; si se utiliza el servidor manual, ejecutar `ollama serve` en otra terminal. |
| El puerto ya está ocupado | Verificar si Ollama ya está atendiendo peticiones. | Usar el servidor existente; no arrancar una segunda instancia ni cerrar procesos ajenos sin identificarlos. |
| Modelo no encontrado | Revisar `ollama list` y la etiqueta exacta. | Ejecutar `ollama pull qwen3:4b-instruct` antes del examen y volver a comprobar. |
| Respuesta muy lenta o falta de memoria | Revisar `ollama ps`, las aplicaciones abiertas y el tamaño del contexto. | Cerrar aplicaciones pesadas y utilizar un prompt corto. Mantener el mismo modelo durante la exposición. |
| Se agota el tiempo de espera al cargar o generar | Revisar el backend utilizado y los logs de arranque. | En este equipo utilizar `preparar.ps1` con la compatibilidad CUDA 12 preparada. No cambiar de backend durante el examen; si ya había un servidor, comprobar su configuración antes de reiniciarlo. |
| Respuesta vacía o truncada con razonamiento extenso | Comprobar la etiqueta exacta del modelo. | Seleccionar `qwen3:4b-instruct`, la variante final de esta práctica, y repetir una consulta breve. |
| El chat de VS Code utiliza otro modelo | Revisar el selector de proveedor y modelo. | Seleccionar de nuevo el proveedor local y `qwen3:4b-instruct` antes de enviar la consulta. |
| La validación de suma falla | Leer la respuesta y el mensaje del validador. | Pedir la función con el contrato JSON exacto; explicar cualquier resultado incorrecto. |
| La evidencia ya existe | Revisar el nombre del archivo solicitado. | Elegir otro nombre, por ejemplo `suma_ensayo2.json`. |

## Lista para el día del examen

- [ ] Asistir presencialmente y prever tiempo de espera.
- [ ] Llevar el cargador y comprobar las opciones de proyección.
- [ ] Tener la presentación de diez diapositivas y una copia de respaldo.
- [ ] Verificar el modelo descargado, Ollama y el chat de VS Code antes de salir.
- [ ] Ejecutar diagnóstico y pruebas; abrir de antemano los archivos de demostración.
- [ ] Guardar evidencias reales del ensayo y saber localizar sus fechas y métricas.
- [ ] Realizar la prueba sin Internet antes de afirmar que funcionó sin conexión.
- [ ] Ensayar con cronómetro; dejar un minuto de margen.
- [ ] Cada integrante puede explicar su aporte y el proceso completo.
- [ ] Practicar las cinco preguntas y reconocer con claridad los límites de la solución.

## Fuentes y límites de lo consultado

El documento del curso es `fuentes/Hands On 8.pdf`, de Javier Gramajo-López, Universidad de San Carlos de Guatemala, noviembre de 2026. Sus dos fases orientan la práctica; la selección de la familia del modelo sigue los lineamientos proporcionados por el usuario.

- [Ficha oficial de Qwen 3 en Ollama](https://ollama.com/library/qwen3).
- [Variante qwen3:4b-instruct y sus características](https://ollama.com/library/qwen3:4b-instruct).
- [Instalación de Ollama en Windows](https://docs.ollama.com/windows).
- [API de generación de Ollama](https://docs.ollama.com/api/generate).
- [Preguntas frecuentes: configuración y ejecución local](https://docs.ollama.com/faq).
- [Ollama en Visual Studio Code](https://docs.ollama.com/integrations/vscode).
- [Extensión oficial Ollama.ollama](https://marketplace.visualstudio.com/items?itemName=Ollama.ollama).
- [Video indicado por el curso](https://youtube.com/shorts/XtbtuytXtWk?si=mKZiQDiSXfoJXTOH).

La extracción del PDF sí fue revisada. La reproducción del video no pudo verificarse automáticamente durante la preparación de esta guía; no se atribuye al video una transcripción ni instrucciones adicionales. Revisarlo manualmente antes de la exposición y contrastar sus pantallas con la versión instalada.
