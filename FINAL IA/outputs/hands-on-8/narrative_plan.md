# Hands On 8 — Qwen 3 local

Revisión del 18 de noviembre de 2026: incorporar los cinco ejes del correo y las 30 preguntas del nuevo PDF sin superar diez diapositivas. Las láminas 9 y 10 pasan a privacidad/coste/DX y cierre con los cinco ejes; se mantiene el reparto de tiempos de nueve minutos. Las notas distinguen el proveedor local de una reconfiguración global de Copilot, las observaciones de los benchmarks no realizados y la inferencia local de una prueba con todo el equipo sin conexión. El banco completo y el guion oral son material de estudio separado. Scratch y registro de esta revisión: tmp/slides/hands-on-8/revision-preguntas.

Audiencia: docente y estudiantes de IA, USAC. Objetivo: demostrar instalación y ejecución de Qwen 3 con Ollama e integración en VS Code, distinguiendo lo comprobado por terminal de la selección visual pendiente en el editor.

Integrantes: Johan Moises Cardona Rosales y Estiben Yair Lopez Leveron.

Arco: requisito → elección según equipo → instalación → inferencia local → conexión editor → aplicación y validación → límites y defensa.

10 diapositivas, exposición objetivo de 9 minutos y 1 minuto de margen:
1. Qwen 3 local en Visual Studio Code; objetivo e integrantes (0:30).
2. Dos fases y criterios de éxito del Hands On 8 (0:40).
3. Equipo observado y selección qwen3:4b-instruct (0:45).
4. Instalación reproducible de Ollama y descarga del modelo (0:55).
5. Arquitectura: editor → localhost:11434 → Ollama → Qwen 3 (0:50).
6. Primera inferencia y evidencia real, métricas medidas o estado pendiente explícito (0:50).
7. Configuración de VS Code con proveedor local; ruta oficial y alternativa si aplica (1:00).
8. Demostración: revisar función suma, validar código y pruebas (1:30).
9. Resultados, alcance local, límites y recuperación ante fallos (1:10).
10. Reparto real de temas y cinco preguntas para discusión (0:50).

Fuentes: PDF local proporcionado, páginas 2–4; video enlazado como fuente proporcionada, acceso aún no confirmado; documentación oficial de Ollama, Qwen y VS Code/Continue. Las instrucciones del usuario restringen los modelos a DeepSeek, Qwen 3 y Llama 3.3 y prevalecen sobre GPT-OSS usado como ejemplo en el PDF.

Sistema visual: 16:9, base azul noche, texto blanco roto, cian y lima para jerarquía y estado. Titulares Poppins y cuerpo Lato; código Consolas. Márgenes 64 px, cuerpo 22–26 px. Diagramas, comandos, evidencia y notas editables. No gráficos de datos si no hay una serie que lo justifique. No imágenes generadas: práctica técnica centrada en evidencia y esquema de procesos, con restricción de familias de modelos indicada por el usuario.

Activos: datos observados del equipo, versiones de software, respuestas reales de la API, configuración local y código de ejemplo. No capturas ni resultados inventados. La configuración del editor no equivale a una interacción visual probada. Editabilidad: todos los títulos, comandos, flujos, cifras y notas serán objetos editables de PowerPoint.
