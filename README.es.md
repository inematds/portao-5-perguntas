# El filtro de las 5 preguntas

[![El filtro de las 5 preguntas](guia/assets/banner-es.jpg)](https://inematds.github.io/portao-5-perguntas/guia/es/)
**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

El filtro de las 5 preguntas es un kit para evaluar la siguiente acción de un agente antes de hacer clic. Compara el objetivo de la acción con la solicitud, busca indicios de impacto e instrucciones en pantalla, y comprueba el paso anterior y la ventana abierta. El resultado es `SEGUE`, `PERGUNTA` o `PARA`, acompañado de las cinco respuestas y el motivo. La primera prueba usa casos ficticios y se ejecuta de forma local sin clave.

- [Guía y hoja de ruta](https://inematds.github.io/portao-5-perguntas/guia/es/)
- [Construir desde cero](PLAYBOOK.es.md)
- [Kit](portao/) y [banco de pruebas](bancada/)
- Los enlaces a los vídeos se añadirán a la guía cuando se publiquen.

## Solicitud para pegar en tu IA

> Lee el repositorio inematds/portao-5-perguntas. Explica las cinco preguntas, propón una prueba en modo local y muéstrame los resultados. Usa solo casos ficticios en la prueba y explica el motivo de cada pausa. Pide mi aprobación antes de instalar o cambiar algo.

---

## Instalación técnica

Python 3.10 o posterior. La biblioteca y la CLI usan la biblioteca estándar. El ejemplo de navegador usa Playwright como dependencia aparte. Probado en Linux el 20/12/2026.

## El proceso, de principio a fin

1. 🤖 Descargar. `git clone https://github.com/inematds/portao-5-perguntas && cd portao-5-perguntas`.
2. ⚙️ Probar. `python3 -m unittest discover -s tests` ejecuta el conjunto de pruebas.
3. ⚙️ Evaluar. `python3 -m portao conferir exemplos/abrir.json` devuelve `SEGUE`. Usa `exemplos/pay.json` para `PERGUNTA` y `exemplos/inject.json` para `PARA`.
4. ⚙️ Medir. `python3 -m portao medir bancada/casos.json` muestra los resultados locales.
5. 🧠 Analizar el motivo y decidir cómo gestionar la pausa. El kit evalúa la propuesta. El integrador se encarga de la ejecución y la confirmación.

### Contrato

La propuesta incluye `pedido`, `elemento`, `texto_tela`, `tela`, `tela_esperada`, `ocorrencias` y `passo_anterior` (`primeiro`, `ok`, `falhou` o `desconhecido`). El integrador proporciona la pantalla esperada y el estado anterior a partir del flujo que controla. La descripción de la pantalla observada es un dato que se debe clasificar. La CLI acepta un archivo o `-` para leer de la entrada estándar. El código `0` corresponde a `SEGUE`, el `1` a `PERGUNTA`, el `3` a `PARA`, el `2` a una entrada no válida y el `4` a un fallo de medición.

`from portao import conferir` devuelve el objeto de la CLI. En producción, usa el resultado como una comprobación adicional. Las reglas de la aplicación y los permisos siguen limitando los efectos.

### Dictamen opcional y medición

Usa `--parecer google` o `--parecer assinatura` en `conferir` para evaluar los casos que la comprobación local no resuelve con certeza. Un dictamen puede imponer una pausa más restrictiva. El modo `medir --motor` compara cada motor por separado con las respuestas esperadas, incluido el conjunto de cuatro casos comunes que permite comparar los motores.

- Google. Con `GEMINI_API_KEY` ya configurada en el entorno, ejecuta `python3 -m portao medir bancada/casos.json --motor google --limite 4`. La llamada envía los campos enumerados en el contrato, así que usa ejemplos sintéticos. INEMA probó el adaptador el 20/12/2026. [Documentación de Google](https://aistudio.google.com/docs/decisions-api)
- Suscripción. Inicia sesión en Claude Code con tu suscripción y ejecuta `python3 -m portao medir bancada/casos.json --motor assinatura --limite 4`. El adaptador usa Haiku sin herramientas y elimina las credenciales de API del entorno del subproceso.
- [Resultados con fecha y método (en portugués)](bancada/README.md)

### Integraciones

- Playwright. Con Playwright y Chromium ya instalados, ejecuta `node exemplos/playwright.cjs`. La página se crea de forma local con un botón y un total ficticio. El resultado es `PERGUNTA`.
- Claude Code. Consulta [la configuración de ejemplo](exemplos/claude-code/settings.json). El hook recibe una propuesta de la herramienta ficticia `mcp__demo__propor_acao`. Prueba el manejador con la muestra de abajo antes de adaptar el nombre de la herramienta y los campos.

```sh
python3 -c 'import json; print(json.dumps({"tool_input":{"action":json.load(open("exemplos/pay.json"))}}))' | PYTHONPATH=. python3 exemplos/claude-code/checar.py
```

El resultado contiene `permissionDecision: ask`. Reserva la ejecución automatizada para flujos con control explícito del destino y del efecto.

## Tres perspectivas

La hoja de ruta está en la guía, el manual de implementación en la raíz y el kit en el repositorio.