"""Demostración local de Qwen 3 con Ollama; solo usa la biblioteca estándar.

Ejemplos:
    python demo.py --diagnostico
    python demo.py --prompt "Explica qué hace una función en Python en dos frases."
    python demo.py --verificar-suma --evidencia suma.json
"""

from __future__ import annotations

import argparse
import ast
from datetime import datetime, timezone
import json
from pathlib import Path
import platform
import time
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener


HOST = "http://127.0.0.1:11434"
MODELO = "qwen3:4b-instruct"
CARPETA = Path(__file__).resolve().parent
EVIDENCIAS = CARPETA / "evidencias"
MAX_RESPUESTA = 2 * 1024 * 1024


class ErrorDemo(Exception):
    """Error comprensible para quien presenta la práctica."""


class SinRedireccion(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ErrorDemo("Ollama intentó redirigir la solicitud; se canceló.")


class OllamaLocal:
    def __init__(self, modelo: str = MODELO, timeout: float = 180):
        if modelo != MODELO:
            raise ErrorDemo(f"Esta práctica utiliza únicamente {MODELO}.")
        self.modelo = modelo
        self.timeout = timeout
        # Ignora proxies del entorno: el tráfico de esta demo va al loopback.
        self.opener = build_opener(ProxyHandler({}), SinRedireccion())

    def solicitar(self, ruta: str, cuerpo: dict | None = None) -> dict:
        if ruta not in {"/api/version", "/api/tags", "/api/generate"}:
            raise ErrorDemo("Ruta de API no permitida.")
        datos = None if cuerpo is None else json.dumps(cuerpo).encode("utf-8")
        peticion = Request(
            HOST + ruta,
            data=datos,
            headers={"Content-Type": "application/json"},
            method="GET" if datos is None else "POST",
        )
        try:
            with self.opener.open(peticion, timeout=self.timeout) as respuesta:
                contenido = respuesta.read(MAX_RESPUESTA + 1)
        except HTTPError as error:
            detalle = error.read(500).decode("utf-8", errors="replace")
            raise ErrorDemo(f"Ollama respondió HTTP {error.code}: {detalle}") from error
        except (URLError, TimeoutError, OSError) as error:
            raise ErrorDemo(
                f"No se pudo contactar Ollama en {HOST}. "
                "Abre Ollama o ejecuta ollama serve. "
                f"Detalle: {error}"
            ) from error
        if len(contenido) > MAX_RESPUESTA:
            raise ErrorDemo("La respuesta supera el límite de 2 MiB.")
        try:
            resultado = json.loads(contenido)
        except (ValueError, UnicodeDecodeError) as error:
            raise ErrorDemo("La API no devolvió un objeto JSON válido.") from error
        if not isinstance(resultado, dict):
            raise ErrorDemo("La API devolvió JSON, pero no un objeto.")
        if resultado.get("error"):
            raise ErrorDemo(f"Ollama indicó: {resultado['error']}")
        return resultado

    def diagnostico(self) -> dict:
        version = self.solicitar("/api/version")
        modelos = self.solicitar("/api/tags")
        instalado = any(
            item.get("name") == self.modelo
            for item in modelos.get("models", [])
            if isinstance(item, dict)
        )
        return {
            "servidor": HOST,
            "ollama_version": version.get("version", "no informada"),
            "modelo": self.modelo,
            "modelo_instalado": instalado,
            "respuesta_version": version,
            "respuesta_tags": modelos,
        }

    def generar(self, prompt: str, formato: dict | None = None) -> dict:
        if not prompt.strip():
            raise ErrorDemo("El prompt no puede estar vacío.")
        cuerpo = {
            "model": self.modelo,
            "prompt": prompt,
            "stream": False,
            "keep_alive": "5m",
            # La variante Instruct responde directamente y no admite thinking.
            "options": {"temperature": 0, "num_predict": 256, "num_ctx": 4096},
        }
        if formato is not None:
            cuerpo["format"] = formato
        resultado = self.solicitar("/api/generate", cuerpo)
        if resultado.get("model") != self.modelo:
            raise ErrorDemo("El servidor informó un modelo diferente al solicitado.")
        if resultado.get("done") is not True:
            raise ErrorDemo("Ollama no confirmó que terminó la respuesta.")
        if resultado.get("done_reason") == "length":
            raise ErrorDemo("Respuesta truncada por el límite de tokens; no se considera una respuesta completa.")
        if not isinstance(resultado.get("response"), str) or not resultado["response"].strip():
            raise ErrorDemo("El modelo devolvió una respuesta vacía o inválida.")
        return resultado


def verificar_suma(texto: str) -> dict:
    """Valida código mediante AST. Nunca ejecuta código entregado por el modelo.

    El contrato de esta demo admite exactamente: def suma(a, b): return a + b.
    No es un verificador de programas Python de propósito general.
    """
    try:
        objeto = json.loads(texto)
    except ValueError as error:
        raise ErrorDemo("La salida de suma no es JSON válido.") from error
    if not isinstance(objeto, dict) or set(objeto) != {"codigo"}:
        raise ErrorDemo('Se esperaba exactamente un objeto {"codigo": "..."}.')
    codigo = objeto["codigo"]
    if not isinstance(codigo, str) or len(codigo) > 2000:
        raise ErrorDemo("El campo codigo debe ser un texto de hasta 2000 caracteres.")
    try:
        arbol = ast.parse(codigo)
    except (SyntaxError, ValueError) as error:
        raise ErrorDemo("El código generado no tiene sintaxis Python válida.") from error
    if len(arbol.body) != 1 or not isinstance(arbol.body[0], ast.FunctionDef):
        raise ErrorDemo("Solo se admite una definición de función.")
    funcion = arbol.body[0]
    argumentos = funcion.args
    if (
        funcion.name != "suma"
        or funcion.decorator_list
        or funcion.returns is not None
        or getattr(funcion, "type_params", [])
        or argumentos.posonlyargs
        or [arg.arg for arg in argumentos.args] != ["a", "b"]
        or any(arg.annotation is not None for arg in argumentos.args)
        or argumentos.vararg is not None
        or argumentos.kwarg is not None
        or argumentos.kwonlyargs
        or argumentos.defaults
        or argumentos.kw_defaults
        or len(funcion.body) != 1
        or not isinstance(funcion.body[0], ast.Return)
    ):
        raise ErrorDemo("La función no cumple el contrato suma(a, b) sin instrucciones extra.")
    expresion = funcion.body[0].value
    if not (
        isinstance(expresion, ast.BinOp)
        and isinstance(expresion.op, ast.Add)
        and isinstance(expresion.left, ast.Name)
        and isinstance(expresion.right, ast.Name)
        and {expresion.left.id, expresion.right.id} == {"a", "b"}
    ):
        raise ErrorDemo("Se esperaba una suma directa de a y b; no se ejecutó el código.")

    casos = []
    for a, b, esperado in [(2, 3, 5), (-4, 1, -3), (0, 0, 0)]:
        entorno = {"a": a, "b": b}
        # Solo se interpreta la operación Add que ya pasó la lista permitida.
        obtenido = entorno[expresion.left.id] + entorno[expresion.right.id]
        casos.append({"a": a, "b": b, "esperado": esperado, "obtenido": obtenido,
                      "correcto": obtenido == esperado})
    return {
        "codigo": codigo,
        "metodo": "Lista permitida de AST; interpretación de Add; sin exec ni eval",
        "alcance": "Contrato mínimo suma(a,b); no verifica código arbitrario",
        "casos": casos,
        "correcto": all(caso["correcto"] for caso in casos),
    }


def guardar_evidencia(nombre: str, datos: dict) -> Path:
    raiz = EVIDENCIAS.resolve()
    entrada = Path(nombre)
    destino = (entrada if entrada.is_absolute() else raiz / entrada).resolve()
    if destino == raiz or raiz not in destino.parents or destino.suffix.lower() != ".json":
        raise ErrorDemo("La evidencia debe ser un archivo .json dentro de practica/evidencias.")
    # Evita reemplazar una ejecución anterior sin advertirlo.
    try:
        destino.parent.mkdir(parents=True, exist_ok=True)
        with destino.open("x", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=2)
            archivo.write("\n")
    except FileExistsError as error:
        raise ErrorDemo(f"Ya existe {destino.name}; usa otro nombre para conservar la evidencia.") from error
    except OSError as error:
        raise ErrorDemo(f"No se pudo escribir la evidencia: {error}") from error
    return destino


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    accion = parser.add_mutually_exclusive_group()
    accion.add_argument("--diagnostico", action="store_true", help="Comprueba servidor y modelo instalado.")
    accion.add_argument("--prompt", help="Pregunta al modelo local.")
    accion.add_argument("--verificar-suma", action="store_true", help="Genera y valida una función mínima sin ejecutarla.")
    parser.add_argument("--evidencia", metavar="NOMBRE.json", help="Conserva una ejecución real en practica/evidencias.")
    args = parser.parse_args(argv)
    cliente = OllamaLocal()
    evidencia = {
        "fecha_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(),
        "servidor": HOST,
        "modelo": MODELO,
    }
    try:
        diagnostico = cliente.diagnostico()
        evidencia["diagnostico"] = diagnostico
        if args.diagnostico:
            print(json.dumps(diagnostico, ensure_ascii=False, indent=2))
            if not diagnostico["modelo_instalado"]:
                raise ErrorDemo(f"Descarga el modelo con: ollama pull {MODELO}")
        else:
            if not diagnostico["modelo_instalado"]:
                raise ErrorDemo(f"Falta el modelo. Ejecuta: ollama pull {MODELO}")
            prompt = args.prompt or "Explica en dos frases qué es un modelo de lenguaje local."
            formato = None
            if args.verificar_suma:
                prompt = (
                    'Devuelve solo JSON con una clave codigo de tipo texto. '
                    'Corrige esta función que debería sumar: def suma(a, b): return a - b. '
                    'El campo codigo debe contener la función Python suma(a, b) corregida '
                    'en UNA SOLA LINEA, sin saltos de línea ni secuencias de escape. '
                    'No agregues comentarios, anotaciones de tipo, docstrings, imports ni otras instrucciones.'
                )
                formato = {"type": "object", "properties": {"codigo": {"type": "string"}},
                           "required": ["codigo"], "additionalProperties": False}
            inicio = time.perf_counter()
            respuesta = cliente.generar(prompt, formato)
            segundos = time.perf_counter() - inicio
            evidencia.update({"prompt": prompt, "respuesta_api": respuesta,
                              "tiempo_cliente_segundos": round(segundos, 3)})
            print(respuesta["response"])
            print(f"\nModelo: {MODELO} | Tiempo observado: {segundos:.2f} s")
            tokens = respuesta.get("eval_count")
            duracion = respuesta.get("eval_duration")
            if isinstance(tokens, (int, float)) and isinstance(duracion, (int, float)) and duracion > 0:
                velocidad = tokens / (duracion / 1_000_000_000)
                evidencia["tokens_por_segundo_generacion"] = round(velocidad, 2)
                print(f"Generación informada por Ollama: {velocidad:.2f} tokens/s")
            if args.verificar_suma:
                verificacion = verificar_suma(respuesta["response"])
                evidencia["verificacion"] = verificacion
                print("Verificación: AST permitido y 3 casos correctos; código generado sin ejecutar.")
        evidencia["estado"] = "correcto"
        if args.evidencia:
            print(f"Evidencia: {guardar_evidencia(args.evidencia, evidencia)}")
        return 0
    except ErrorDemo as error:
        print(f"ERROR: {error}")
        # También conserva fallos reales para no confundir un intento fallido con éxito.
        evidencia.update({"estado": "error", "error": str(error)})
        if args.evidencia:
            try:
                print(f"Evidencia: {guardar_evidencia(args.evidencia, evidencia)}")
            except ErrorDemo as error_guardado:
                print(f"ERROR al guardar: {error_guardado}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
