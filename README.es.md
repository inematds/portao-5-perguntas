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

## Cuánto cuesta

La guía y el kit son gratuitos. El modo local funciona en tu computadora, sin clave y sin cobro por uso. Solo paga quien quiera extras: la IA usa la suscripción que ya tienes, y la consulta a Google pide una clave y puede cobrar por uso. Revisa el precio en el sitio oficial.

- **🧠 IA:** Opcional. Lee el kit, explica las pausas, crea casos de prueba y da una segunda opinión mediante Claude Code. Todo eso consume el límite de tu plan.
- **⚙️ Programa, sin IA:** Las reglas locales, el marcador de los 24 casos, las pruebas y el ensayo en el navegador funcionan en tu computadora, sin gastar IA.
- **🔌 Servicio externo:** Google, solo si eliges esa opción y tienes una clave. Puede cobrar por uso. Sin la clave, no se envía ninguna llamada.

## Qué incluye el kit

Este kit te ayuda a ver por qué tu agente debe seguir, preguntar o detenerse antes de hacer clic, con el motivo de cada decisión. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Filtro de decisión](portao/__init__.py)**: compara la acción propuesta con cinco preguntas y responde seguir, preguntar o detenerse, con el motivo.
- **[Programa para verificar y medir](portao/__main__.py)**: muestra la decisión sobre una propuesta o el marcador de varios casos, sin tocar el navegador.
- **[Segunda opinión opcional](portao/decisores.py)**: consulta a Google (con clave) o a Claude (por suscripción) cuando hay dudas; puede ordenar detenerse, nunca autorizar.
- **[Banco de casos ficticios](bancada/casos.json)**: reúne 24 situaciones ficticias en portugués, inglés y español, cada una con la decisión esperada.

**Qué más incluye**

- **[Tres propuestas listas](exemplos)**: muestran, con datos ficticios, un caso que sigue, uno que pregunta y uno que se detiene.
- **[Ensayo en el navegador](exemplos/playwright.cjs)**: crea una página de prueba con un total ficticio y muestra la decisión sin hacer clic; requiere Playwright, que controla el navegador.
- **[Ejemplo para Claude Code](exemplos/claude-code)**: verifica la propuesta de una herramienta ficticia y devuelve pedir confirmación o denegar; tú lo adaptas a tu caso.
- **[Marcador con fecha (en portugués)](bancada/README.md)**: muestra aciertos, errores y tiempo de las reglas locales, de Google y de Claude, medidos el 20/12/2026.
- **[Playbook de construcción](PLAYBOOK.es.md)**: explica los archivos y te guía desde la descarga hasta la medición, con una solicitud lista para crear un caso nuevo.
- **[Pruebas automáticas](tests/test_portao.py)**: verifican que las decisiones sigan siendo las esperadas y señalan nuevas diferencias cuando cambias algo.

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