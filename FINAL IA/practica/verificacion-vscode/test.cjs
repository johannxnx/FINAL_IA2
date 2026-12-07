'use strict';

// Se ejecuta dentro del Extension Host real de VS Code mediante --extensionTestsPath.
// No sustituye la API de VS Code ni la extension oficial por dobles de prueba.
const vscode = require('vscode');
const fs = require('node:fs/promises');
const path = require('node:path');

const EVIDENCIA = path.resolve(__dirname, '..', 'evidencias', 'integracion-vscode.json');
const MODELO = 'qwen3:4b-instruct';
const VENDOR = 'ollama-models';
const PROMPT = 'Responde exactamente LOCAL_OK';

exports.run = async function run() {
  const inicio = Date.now();
  const evidencia = {
    fecha_utc: new Date().toISOString(),
    metodo: 'VS Code Extension Host -> vscode.lm -> extension oficial Ollama -> modelo local',
    vscode_version: vscode.version,
    servidor: 'http://127.0.0.1:11434',
    modelo_solicitado: MODELO,
    vendor_solicitado: VENDOR,
    prompt: PROMPT,
    estado: 'en_proceso',
  };
  const cancelacion = new vscode.CancellationTokenSource();
  let temporizador;
  try {
    const trabajo = async () => {
      const extension = vscode.extensions.getExtension('ollama.ollama');
      if (!extension) throw new Error('La extension oficial ollama.ollama no esta instalada en este perfil.');
      evidencia.extension_id = extension.id;
      evidencia.extension_version = extension.packageJSON.version;
      await extension.activate();
      evidencia.extension_activa = extension.isActive;
      const modelos = await vscode.lm.selectChatModels({ vendor: VENDOR });
      evidencia.modelos_descubiertos = modelos.map(m => ({id: m.id, name: m.name, vendor: m.vendor, family: m.family, maxInputTokens: m.maxInputTokens}));
      const modelo = modelos.find(m => m.id === MODELO && m.vendor === VENDOR);
      if (!modelo) throw new Error(`VS Code no descubrio ${VENDOR}/${MODELO}. Modelos: ${JSON.stringify(evidencia.modelos_descubiertos)}`);
      evidencia.modelo_seleccionado = modelo.id;
      evidencia.vendor_seleccionado = modelo.vendor;
      const respuesta = await modelo.sendRequest(
        [vscode.LanguageModelChatMessage.User(PROMPT)],
        {},
        cancelacion.token
      );
      let texto = '';
      for await (const fragmento of respuesta.text) texto += fragmento;
      evidencia.respuesta = texto;
      if (texto.trim() !== 'LOCAL_OK') {
        throw new Error(`La respuesta real no coincide con LOCAL_OK: ${JSON.stringify(texto)}`);
      }
      evidencia.estado = 'correcto';
    };
    await Promise.race([
      trabajo(),
      new Promise((_, reject) => {
        temporizador = setTimeout(() => {
          cancelacion.cancel();
          reject(new Error('Timeout de 180 segundos al verificar VS Code y Ollama.'));
        }, 180000);
      }),
    ]);
    console.log('Hands On 8: integracion real correcta; respuesta LOCAL_OK.');
  } catch (error) {
    evidencia.estado = 'error';
    evidencia.error = String(error?.stack || error);
    throw error;
  } finally {
    clearTimeout(temporizador);
    cancelacion.cancel();
    cancelacion.dispose();
    evidencia.duracion_segundos = Number(((Date.now() - inicio) / 1000).toFixed(3));
    await fs.mkdir(path.dirname(EVIDENCIA), {recursive: true});
    try {
      await fs.access(EVIDENCIA);
      const anterior = path.join(path.dirname(EVIDENCIA), `integracion-vscode-${Date.now()}-anterior.json`);
      await fs.rename(EVIDENCIA, anterior);
    } catch (error) {
      if (error.code !== 'ENOENT') throw error;
    }
    await fs.writeFile(EVIDENCIA, JSON.stringify(evidencia, null, 2) + '\n', 'utf8');
    console.log(`Evidencia: ${EVIDENCIA}`);
  }
};
