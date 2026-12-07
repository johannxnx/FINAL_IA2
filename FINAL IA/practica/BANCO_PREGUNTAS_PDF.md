# Hands On 8 — Banco de las 30 preguntas del PDF

Preparación para Johan Moises Cardona Rosales y Estiben Yair Lopez Leveron. Fuente de las preguntas: **Preguntas Hands On 8.pdf**, dos páginas, recibido del docente. Las respuestas se adaptan a la implementación que ya probaron; no sustituyen la explicación de su propio proceso.

**Modelo implementado:** `qwen3:4b-instruct`, familia Qwen 3 permitida por los lineamientos. GPT-OSS 20B aparece como ejemplo en el cuestionario: no se instaló ni se evaluó en esta práctica. **Entorno comprobado:** Windows, 16 GB de RAM, RTX 3050 Laptop de 6 GB, Ollama 0.40.16, VS Code 1.145.3 y extensión oficial Ollama 0.0.14.

## I. Arquitectura de inferencia y ejecución local

### I.1. ¿Qué diferencias estructurales existen entre inferencia en la nube y procesamiento local con Ollama?

En la nube, un cliente envía la entrada por la red a un servidor del proveedor que ejecuta el modelo y devuelve la salida. En nuestra práctica, VS Code o Python llaman a Ollama en `127.0.0.1:11434` y la inferencia se realiza en el equipo. Ambos esquemas pueden usar una API HTTP: usar una API REST no significa necesariamente usar la nube. [API de chat de Ollama](https://docs.ollama.com/api/chat).

### I.2. ¿Cómo afectan RAM, VRAM y CPU/GPU al ejecutar localmente?

El equipo debe alojar los pesos del modelo y la memoria de trabajo; la VRAM y la aceleración de GPU pueden mejorar la velocidad frente a una ejecución limitada a CPU. Si la carga no cabe o compite con otras aplicaciones, puede disminuir el rendimiento o fallar la ejecución. En nuestro equipo elegimos un modelo de unos 2,5 GB de pesos y verificamos un backend CUDA compatible, sin confundir ese tamaño con su consumo total de memoria. [Hardware compatible](https://docs.ollama.com/gpu).

### I.3. ¿Cómo influye descargar previamente el modelo en la latencia posterior frente a una API remota?

La descarga inicial se paga en tiempo y almacenamiento una vez; las consultas posteriores reutilizan los archivos del disco. Una consulta local todavía puede necesitar cargar el modelo, procesar el prompt y generar tokens, mientras que una remota añade red y posibles colas del proveedor. No afirmamos que local sea siempre más rápido: medimos las fases y las condiciones de cada ejecución. [Campos de duración de la API](https://docs.ollama.com/api/generate).

### I.4. ¿Por qué hay que descargar el modelo antes de interactuar localmente?

La inferencia local necesita los parámetros entrenados del modelo: sin esos archivos, Ollama no tiene los pesos necesarios para calcular la respuesta. Una vez descargados, el ejecutor puede cargarlos desde el disco; descargarlos no entrena ni vuelve a entrenar el modelo. La interfaz puede abrirse antes, pero no puede generar con un modelo local cuyos archivos faltan.

### I.5. ¿Qué límites impone el hardware al contexto y a la velocidad?

Más contexto requiere más memoria, además de la ocupada por los pesos, y las entradas largas también aumentan el trabajo de procesamiento. Nuestra demo por Python fija 4096 tokens de contexto y utiliza preguntas pequeñas para mantener una prueba manejable. Que VS Code muestre el máximo teórico del modelo no demuestra que toda esa capacidad esté asignada o sea viable en el equipo. [Contexto en Ollama](https://docs.ollama.com/context-length), [contexto mostrado en VS Code](https://docs.ollama.com/integrations/vscode).

### I.6. ¿Cómo cambia el flujo de datos si no se envían peticiones al exterior?

La entrada pasa del cliente al servidor de bucle local, el equipo calcula la respuesta y esta vuelve al cliente. Así se evita enviar esa petición de inferencia a un proveedor remoto. Esto describe el flujo configurado; no demuestra por sí solo que el editor, sus extensiones o todo Windows carezcan de otras conexiones. [Configuración local y nube de Ollama](https://docs.ollama.com/faq).

## II. Entorno y compatibilidad de plataforma

### II.1. ¿Cómo abstrae Ollama el hardware para funcionar en distintos sistemas?

Ollama ofrece una interfaz de modelos y una API comunes, mientras su ejecutor utiliza los recursos y bibliotecas disponibles en cada plataforma. El usuario conserva comandos como descargar o ejecutar un modelo, aunque cambien el sistema, los controladores y la aceleración disponible. Esta abstracción reduce trabajo de integración, pero no elimina incompatibilidades ni iguala el rendimiento de todos los equipos. [Soporte de hardware](https://docs.ollama.com/gpu).

### II.2. ¿Qué ventajas tiene un proceso en segundo plano con interfaz de gestión?

El servidor puede atender consultas de varios clientes sin que el usuario deba abrir una nueva ejecución manual para cada petición. La interfaz y los comandos ayudan a revisar modelos y estado, mientras el modelo puede permanecer cargado para consultas cercanas. Esto mejora la comodidad, aunque mantener procesos y modelos activos consume recursos. [Ollama en Windows](https://docs.ollama.com/windows), [permanencia del modelo en memoria](https://docs.ollama.com/api/generate).

### II.3. ¿Cómo mejora la usabilidad seleccionar modelos desde una interfaz?

Permite identificar y elegir una variante sin reescribir la integración completa del cliente, lo que facilita probar y repetir una configuración. En nuestra experiencia importa leer la etiqueta exacta: `qwen3:4b-instruct` produjo el chat breve buscado, mientras la etiqueta inicialmente probada correspondía a una variante Thinking. Una interfaz sencilla no reemplaza verificar las capacidades, la licencia y los recursos del modelo elegido. [Ficha de la variante utilizada](https://ollama.com/library/qwen3:4b-instruct).

### II.4. ¿Cómo facilita Ollama alternar entre modelos sin reconfigurar todo el sistema?

El servidor mantiene una API común y el cliente identifica el modelo por su nombre o etiqueta. Por eso puede cambiarse la selección manteniendo el mismo endpoint, siempre que el nuevo modelo esté disponible. Cada variante puede tener distintas necesidades de memoria, plantillas y capacidades: no se asume que todas sean intercambiables sin validación. [Selección de modelo en la API](https://docs.ollama.com/api/chat).

### II.5. ¿Qué diferencias pueden surgir entre Linux/macOS y Windows?

Cambian los controladores, las bibliotecas de aceleración y la administración del proceso: por ejemplo, Windows dispone de una aplicación nativa y Linux puede administrarlo como servicio. No se puede concluir que un sistema sea siempre más rápido sin comparar el mismo modelo, hardware y condiciones. Nosotros comprobamos Windows y un backend CUDA 12; no hicimos un benchmark contra Linux o macOS. [Windows](https://docs.ollama.com/windows), [servicio de Linux](https://docs.ollama.com/linux).

## III. Modelos abiertos y parámetros

### III.1. ¿Qué relevancia tiene liberar modelos abiertos para academia y desarrollo?

Distribuir pesos y herramientas con una licencia que permita su uso facilita estudiar, ejecutar y adaptar modelos sin depender exclusivamente de un servicio remoto. GPT-OSS es un ejemplo de OpenAI con pesos abiertos y licencia Apache 2.0; en esta implementación usamos Qwen 3 por los lineamientos del examen. El grado de apertura de pesos, código, datos y documentación debe distinguirse antes de afirmar que todo el proceso de entrenamiento es reproducible. [Modelos abiertos de OpenAI](https://openai.com/open-models/).

### III.2. ¿Qué compensaciones hay entre el tamaño de un modelo y su precisión en código?

Un modelo mayor puede resolver mejor ciertas tareas, pero requiere más memoria y cómputo; más parámetros no garantizan más precisión en cualquier problema. También influyen los datos de entrenamiento, la especialización, la cuantización y las instrucciones. Elegimos Qwen 3 4B Instruct cuantizado para que la práctica fuera viable y verificamos su salida, sin afirmar que iguala a un modelo de 20B. [Configuración publicada del modelo utilizado](https://ollama.com/library/qwen3:4b-instruct).

### III.3. ¿Hasta dónde se parece la interacción local a ChatGPT?

Puede reproducir la experiencia básica de preguntar, mantener un intercambio y recibir explicaciones o propuestas de código dentro de una interfaz de chat. Eso no implica igualdad de calidad, contexto, herramientas, modalidades o servicios integrados. Nuestra evidencia demuestra una consulta en español y una corrección sencilla, no una equivalencia general con ChatGPT.

### III.4. ¿Por qué disponer de código y pesos permite mayor auditabilidad?

Permite inspeccionar componentes publicados, comprobar licencias, fijar versiones y repetir evaluaciones sobre los archivos distribuidos. Conservar el identificador o digest del modelo y los resultados ayuda a explicar qué se ejecutó. Los pesos por sí solos no revelan completamente los datos de entrenamiento ni prueban ausencia de sesgos, vulnerabilidades o errores.

### III.5. ¿Qué criterios usar para seleccionar un modelo según el equipo?

Consideraría tarea e idioma, licencia, RAM/VRAM disponibles, cuantización, contexto necesario y velocidad observada con preguntas representativas. En nuestro caso elegimos `qwen3:4b-instruct`, de unos 2,5 GB y cuantización Q4_K_M, para un portátil con 16 GB de RAM y 6 GB de VRAM. Comprobamos la salida y el uso práctico, en vez de escoger solamente por el mayor número de parámetros. [Variante y cuantización](https://ollama.com/library/qwen3:4b-instruct).

## IV. Integración en VS Code y proveedores de modelos

### IV.1. ¿Cómo se desacopla el modelo del editor para usar Ollama local?

El editor delega la conversación al proveedor seleccionado, que traduce la solicitud hacia el servidor local y devuelve su respuesta. Nuestra conexión utiliza la extensión oficial Ollama en VS Code Chat; la prueba real pasó por `vscode.lm` y obtuvo `LOCAL_OK`. **No redirigimos todas las funciones de GitHub Copilot ni sustituimos globalmente su servicio**: seleccionamos un proveedor local para esa conversación. [Integración oficial de Ollama](https://docs.ollama.com/integrations/vscode).

### IV.2. ¿Qué ventaja ofrece Manage Models para personalizar el motor?

La gestión de modelos permite descubrir, configurar y elegir proveedores según la tarea, los recursos y las condiciones de uso. El principio del recorrido del PDF es seleccionar Ollama y después el modelo local; en la interfaz probada se eligió explícitamente `qwen3:4b-instruct` en el selector. La disponibilidad de un proveedor no implica que todas las funciones o suscripciones del editor queden reemplazadas. [Gestión de modelos en VS Code](https://code.visualstudio.com/docs/agent-customization/language-models).

### IV.3. ¿Qué aporta integrar el asistente en el editor frente a un chat externo?

Reduce cambios de ventana y facilita consultar sobre el código o los archivos que el desarrollador decide proporcionar. En la prueba, el usuario pidió revisar una resta incorrecta y recibió la corrección sin salir del editor. El beneficio depende de revisar y probar lo sugerido: una respuesta rápida pero incorrecta puede aumentar el trabajo.

### IV.4. ¿Qué protocolos permiten conectar el editor con Ollama?

VS Code necesita un proveedor registrado; un endpoint HTTP por sí solo no aparece automáticamente en su selector. Nuestra extensión utiliza el servidor local de Ollama, cuyo chat expone HTTP y JSON en `/api/chat`; el cliente Python de la demo usa `/api/generate`. Ollama también ofrece un subconjunto compatible con la API de OpenAI, por ejemplo `/v1/chat/completions`, pero esa compatibilidad no fue el mecanismo elegido para esta extensión. [API de chat](https://docs.ollama.com/api/chat), [compatibilidad OpenAI](https://docs.ollama.com/api/openai-compatibility).

### IV.5. ¿Qué cuellos de botella surgen al compilar e inferir simultáneamente?

La compilación, el editor y el modelo pueden competir por CPU, RAM, disco y, según las tareas, GPU o VRAM. Esa competencia puede aumentar la latencia, producir paginación o elevar la temperatura del portátil. Para medirlo compararía la misma consulta con y sin compilación, observando memoria y duración; no afirmamos haber realizado esa comparación en esta práctica.

## V. Privacidad, economía y gobernanza

### V.1. ¿Cómo cambia el modelo económico al ejecutar localmente sin suscripción de inferencia?

El trabajo puede evitar cargos por consulta o una suscripción de inferencia del modelo local elegido. El coste se desplaza hacia el equipo, la electricidad, el almacenamiento, la descarga y el mantenimiento. Por eso es correcto decir que esta inferencia local no exigió pagar una suscripción, pero no que toda la solución tenga coste total cero.

### V.2. ¿Qué garantías de privacidad ofrece frente a APIs comerciales?

El procesamiento local configurado reduce la exposición a un proveedor remoto porque esa petición no necesita enviarse a su servidor. Nuestra API usa loopback y Ollama se inició con su nube deshabilitada; esto no garantiza seguridad absoluta ni elimina riesgos del dispositivo, registros o extensiones. Tampoco comparamos términos de todas las APIs comerciales ni probamos el equipo con Wi-Fi desconectado. [Privacidad y modo local de Ollama](https://docs.ollama.com/faq).

### V.3. ¿Por qué el acceso local a modelos puede mejorar la equidad educativa?

Puede permitir ensayar repetidamente y conservar una herramienta disponible sin pagar cada consulta a un proveedor de inferencia. Eso favorece prácticas reproducibles y laboratorios compartidos, pero no elimina la desigualdad de hardware, energía o conectividad inicial. Nuestra elección de una variante pequeña hace la actividad viable en este portátil; no significa que cualquier equipo pueda ejecutar cualquier modelo.

### V.4. ¿Qué riesgos de seguridad y gobernanza hay que considerar?

Se deben controlar procedencia y licencia de archivos, versiones, permisos, dependencias, conservación de prompts y exposición del servidor. Además, una respuesta del modelo puede contener errores o instrucciones peligrosas. Por eso nuestra demo mantiene el endpoint en loopback y comprueba una estructura de código permitida mediante AST y tres casos, sin ejecutar código arbitrario generado.

### V.5. ¿Hasta dónde mejora la continuidad al depender menos de servidores externos?

Con el modelo descargado y el ejecutor disponible, la inferencia puede mantenerse aunque falle un servicio remoto o la conexión que ese servicio necesitaría. La continuidad sigue dependiendo del equipo, la energía, los archivos y el software locales. Es una reducción de dependencia externa, no una garantía de disponibilidad total; la prueba explícita con desconexión no se ha registrado en esta práctica.

## VI. Evaluación y proyección futura

### VI.1. ¿Cómo compararían precisión de código local y en la nube?

Definiríamos un conjunto de tareas representativas y nuevas con pruebas unitarias, casos límite y una rúbrica común de corrección y seguridad. Ejecutaríamos prompts equivalentes, registraríamos modelo, configuración, versiones, latencia y coste, y repetiríamos cada tarea para observar variación. Nuestros 17 tests del cliente y tres casos de suma comprueban este ejercicio; no son un benchmark que compare Qwen, GPT-OSS y modelos remotos.

### VI.2. ¿Cómo afecta la latencia al ciclo de refactorización?

Una respuesta breve y correcta permite revisar y probar cambios con menos espera, mientras una respuesta lenta o errónea interrumpe el ciclo. Separar primera carga, procesamiento del prompt y generación ayuda a explicar por qué dos consultas tardan distinto. En la salida que compartió el usuario, la suma tardó 5,43 s y reportó 45,86 tokens/s; es otro ensayo comunicado en la conversación, no una evidencia JSON adicional guardada. [Duraciones y recuentos de la API](https://docs.ollama.com/api/generate).

### VI.3. ¿Qué impacto energético y computacional tiene en un portátil?

La inferencia utiliza recursos locales y puede aumentar consumo, calor, ventilación y gasto de batería, según la carga y la configuración. El consumo total depende también de cuánto tarde la tarea, por lo que contar solo tokens/s no mide eficiencia energética. Para comparar mediríamos potencia o energía, duración y carga térmica; esta práctica no incluyó esa medición.

### VI.4. ¿Cómo prepara esta arquitectura el uso de agentes locales autónomos?

Proporciona un modelo accesible por API al que un programa puede conectar herramientas, archivos o comandos para realizar tareas encadenadas. Un agente necesita además lógica de ejecución, permisos, validación y límites: que el modelo proponga una acción no significa que deba ejecutarse automáticamente. Nuestra demostración usa consultas y validación controlada; no implementa un agente autónomo con acceso libre al equipo.

## Cómo usar este banco en la defensa

Cada respuesta debe acompañarse de una evidencia o una decisión que puedan explicar: el nombre exacto del modelo, el endpoint local, una respuesta del chat, el cambio de `a - b` a `a + b` o la validación de los tres casos. Si les preguntan por una comparación que no hicieron —por ejemplo, precisión frente a GPT-OSS, consumo energético o una sesión con Wi-Fi desconectado— expliquen la metodología que usarían y distingan esa propuesta de sus resultados reales.

**Repaso de evidencias registradas:** `inferencia-final.json` (7,83 s observados, con carga; 39,75 tokens/s), `suma-verificada.json` (0,47 s; 41,19 tokens/s; AST y tres casos correctos) e `integracion-vscode.json` (`LOCAL_OK` mediante el proveedor real del editor). El usuario también mostró el chat funcionando y una ejecución posterior de suma con 5,43 s y 45,86 tokens/s; esas observaciones complementan el ensayo y no se presentan como nuevos archivos JSON.
