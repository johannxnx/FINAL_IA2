# Cinco ejes del correo: respuestas para la defensa

**Integrantes:** Johan Moises Cardona Rosales y Estiben Yair Lopez Leveron.  
**Caso implementado:** Qwen 3 4B Instruct (`qwen3:4b-instruct`) con Ollama y VS Code.  
**Uso:** ensayar cada respuesta durante unos 45–60 segundos, explicar la evidencia y reconocer el límite. Los cinco ejes proceden del correo del docente; el PDF amplía las preguntas. No confundirlos con las cinco preguntas de práctica que se habían propuesto antes.

El correo y el PDF mencionan GPT-OSS 20B como ejemplo. Nuestra implementación mantiene **Qwen 3**, una de las familias autorizadas por los lineamientos. Podemos explicar el principio general sin afirmar que instalamos o evaluamos GPT-OSS.

## 1. Arquitectura y rendimiento

**Pregunta del correo:** ¿Cuáles son los compromisos técnicos clave —latencia, RAM/VRAM y precisión— al sustituir la nube por una instancia local de Ollama?

**Respuesta oral:** «En la nube enviamos la entrada a una infraestructura remota; localmente, Ollama ejecuta los pesos en nuestra computadora. Evitamos la dependencia de la red para esa inferencia, pero asumimos el consumo de RAM, VRAM, energía y capacidad de cómputo. Nuestro equipo tiene 16 GB de RAM y una RTX 3050 Laptop de 6 GB; elegimos Qwen 3 4B Instruct cuantizado para ajustarnos a esos recursos. La primera consulta también puede cargar el modelo. Ampliar el contexto requiere más memoria, y un modelo pequeño puede perder capacidad frente a otro mayor. Por eso no afirmamos que lo local siempre sea más rápido ni igual de preciso.»

**Evidencia para mostrar:** `evidencias/inferencia-final.json` registra 7,826 s totales y 39,75 tokens/s de generación; `evidencias/suma-verificada.json`, 0,47 s y tres casos correctos. Son tareas diferentes, con distinta situación de carga del modelo, y no constituyen una comparación controlada.

**Límite que deben reconocer:** no se comparó la precisión contra un modelo de nube ni contra GPT-OSS 20B. Las 17 pruebas verifican el cliente y ejemplos; no son 17 problemas independientes resueltos por la IA. La ejecución posterior mostrada por el usuario duró 5,43 s y alcanzó 45,86 tokens/s; fue una salida de terminal compartida, sin un nuevo JSON guardado.

**Apoyo técnico:** [gestión de contexto y carga en Ollama](https://docs.ollama.com/faq), [variante Qwen 3 Instruct utilizada](https://ollama.com/library/qwen3:4b-instruct).

## 2. Integración en el IDE

**Pregunta del correo:** ¿Cómo funciona la configuración mediante Manage Models de VS Code para comunicarse con un motor local?

**Respuesta oral:** «La gestión de modelos permite configurar un proveedor y elegirlo para el chat. En nuestro caso usamos la extensión oficial de Ollama: descubre el servidor en 127.0.0.1, puerto 11434, y expone sus modelos al selector de VS Code. Elegimos explícitamente qwen3:4b-instruct en modo Ask. La pregunta pasa por la API de modelos del editor y la extensión consulta a Ollama mediante HTTP local; la respuesta vuelve al chat. Esto cumple el objetivo del PDF con la integración actual. No significa que redirigimos automáticamente todas las funciones de GitHub Copilot: autocompletado y otras tareas pueden tener configuraciones o servicios diferentes.»

**Evidencia para mostrar:** `evidencias/integracion-vscode.json` documenta VS Code 1.145.3, extensión `Ollama.ollama` 0.0.14, proveedor `ollama-models`, modelo Instruct y respuesta real `LOCAL_OK`. Las capturas compartidas por el usuario muestran además el chat en modo Ask y la corrección de la suma.

**Límite que deben reconocer:** el editor integrado y el modelo son componentes distintos. La prueba del proveedor no demuestra que todo Copilot use el motor local. La ruta exacta de las opciones depende de la versión; actualmente se recomienda la extensión oficial en lugar del proveedor Ollama integrado anterior.

**Apoyo técnico:** [gestión de modelos de VS Code](https://code.visualstudio.com/docs/agent-customization/language-models), [integración oficial de Ollama](https://docs.ollama.com/integrations/vscode).

## 3. Privacidad y confidencialidad

**Pregunta del correo:** ¿Qué cambia al ejecutar la inferencia local y sin conexión en la protección de datos sensibles y código?

**Respuesta oral:** «Si el modelo y el cliente funcionan realmente sin servicios externos, la entrada se procesa dentro del equipo y se reduce la exposición al proveedor remoto. En esta práctica el cliente utiliza loopback y Ollama se configuró con la nube deshabilitada. Eso da más control sobre dónde ocurre la inferencia. Sin embargo, “local” no garantiza seguridad absoluta: siguen importando los archivos y registros guardados, quién accede al equipo y las extensiones o sincronizaciones habilitadas. Tampoco basta elegir un modelo local para afirmar que todo el editor está desconectado. La afirmación precisa es que nuestra consulta al modelo usa un servidor local; una prueba totalmente sin red debe comprobarse por separado.»

**Evidencia para mostrar:** el cliente fija `http://127.0.0.1:11434`, evita proxies y redirecciones y selecciona únicamente el modelo final. El registro del servidor conserva `Ollama cloud disabled: true`; la configuración utiliza `OLLAMA_NO_CLOUD=1`.

**Límite que deben reconocer:** no se registró una prueba con Wi-Fi desconectado ni una auditoría de todo el tráfico del equipo. La frase de la respuesta del modelo «garantiza ... privados y seguros» es demasiado absoluta; para la defensa deben explicar el alcance real de la configuración y de las evidencias.

**Apoyo técnico:** [privacidad, nube deshabilitada y enlace local en Ollama](https://docs.ollama.com/faq).

## 4. Democratización económica

**Pregunta del correo:** ¿En qué medida los modelos abiertos y las plataformas de ejecución local eliminan la barrera de las suscripciones?

**Respuesta oral:** «Disponer de pesos descargables y un ejecutor local permite practicar sin contratar un servicio remoto para cada consulta. Eso ayuda a estudiar, repetir experimentos y desarrollar soluciones con mayor independencia del proveedor. Nuestra práctica usa Qwen 3 y Ollama; la liberación de pesos por otras organizaciones, incluida OpenAI, también amplía las opciones para la comunidad. Pero debemos decir que la barrera disminuye, no que desaparece: hacen falta una computadora suficiente, almacenamiento, electricidad, tiempo de instalación y mantenimiento. Un estudiante con hardware limitado sigue teniendo restricciones. Además, pesos abiertos y código abierto no son sinónimos automáticos: hay que revisar qué se publica y qué permite la licencia.»

**Evidencia para mostrar:** el modelo está descargado y la consulta se dirige al servidor de la computadora. La prueba del proveedor y el chat manual funcionan con el modelo elegido; no se usó una clave de API de pago para la inferencia de la práctica.

**Límite que deben reconocer:** no se calculó el costo eléctrico ni la amortización del equipo. El chat local no demuestra que todas las funciones de Copilot, todos los modelos o cualquier servicio de IA sean gratuitos. GPT-OSS se menciona como contexto del material, no como modelo utilizado por el grupo.

**Apoyo técnico:** [modelos de pesos abiertos de OpenAI y licencia publicada](https://openai.com/open-models/), [modelos propios y alcance de las funciones en VS Code](https://code.visualstudio.com/docs/agent-customization/language-models).

## 5. Experiencia de usuario y equivalencia con ChatGPT

**Pregunta del correo:** ¿Se logra una experiencia funcionalmente equivalente a ChatGPT al integrar modelos locales en el entorno diario?

**Respuesta oral:** «Conseguimos una experiencia de conversación útil dentro del editor: escribir una pregunta, recibir una explicación y pedir una corrección sin cambiar de aplicación. En la prueba, Qwen 3 respondió en español y detectó que la función restaba en lugar de sumar. Esa semejanza de interacción no prueba equivalencia completa con ChatGPT. La calidad depende del modelo y del problema; también cambian las herramientas, el contexto, la velocidad y la integración del producto. Para nuestro objetivo sí obtuvimos un asistente local funcional de apoyo al código. La evaluación se cierra revisando la respuesta y haciendo pruebas, no aceptando todo lo que produce por parecer un chat conocido.»

**Evidencia para mostrar:** las dos capturas reales del chat en modo Ask, la corrección `return a + b` y la validación del AST con tres casos: `(2, 3) → 5`, `(-4, 1) → -3`, `(0, 0) → 0`.

**Límite que deben reconocer:** son tareas pequeñas. No se evaluaron proyectos grandes ni paridad funcional o de precisión con ChatGPT. El contexto máximo que muestra el selector tampoco equivale a la memoria que el servidor asigna en esta ejecución.

**Apoyo técnico:** [alcance del proveedor de modelos del editor](https://code.visualstudio.com/docs/agent-customization/language-models), [contexto anunciado frente a contexto asignado por Ollama](https://docs.ollama.com/integrations/vscode).

## Cómo repartir el estudio

Johan puede conducir arquitectura y rendimiento, y Estiben la integración y la demostración. Ambos deben dominar privacidad, economía y límites de la experiencia. Las respuestas son un guion de estudio: conviene explicarlas con palabras propias y apoyar cada afirmación en lo que realmente se realizó.

Fuentes oficiales consultadas el **18 de noviembre de 2026**. Las respuestas distinguen documentación técnica, evidencia guardada y capturas o salida de terminal compartidas durante el ensayo.
