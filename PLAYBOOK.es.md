# Construir la puerta de las 5 preguntas

Vas a montar un evaluador en Python capaz de explicar la decisión antes de que el agente solicite una acción. El evaluador se ejecuta bajo demanda. La prueba local se realizó en Linux el 20/12/2026, con Python 3 y sin credenciales.

```text
Propuesta JSON → validar → cinco señales → SEGUE | PERGUNTA | PARA
                                       ↳ dictamen opcional si hay dudas
Casos con resultados esperados → reglas o un decisor → marcador
```

## Antes de empezar

Usa Python 3.10 o posterior. Los pasos locales usan la biblioteca estándar y tienen un coste de API de cero. Si optas por un decisor externo, usa el banco de pruebas sintético y consulta el coste registrado en el [marcador](bancada/README.md).

## Archivos

- `portao/__init__.py` valida la propuesta, aplica las reglas y combina las respuestas.
- `portao/decisores.py` contiene los dos adaptadores opcionales.
- `portao/__main__.py` proporciona la CLI y el banco de pruebas.
- `bancada/casos.json` guarda las entradas y los resultados esperados.
- `tests/test_portao.py` comprueba la política de decisión y valida el marcador.
- `exemplos/` reúne tres ejemplos, el hook y la prueba de navegador.

## Pasos

1. 🤖 En una carpeta vacía, descarga el kit con `git clone https://github.com/inematds/portao-5-perguntas .`. Comprueba que `git status --short` no muestra nada y que `python3 --version` indica la versión 3.10 o posterior.
2. ⚙️ Ejecuta `python3 -m portao conferir exemplos/abrir.json`. Comprueba que aparece SEGUE junto con las cinco respuestas. En `portao/__init__.py`, empieza por la función `validar`, sigue con `regras` y termina en `resultado`.
3. ⚙️ Ejecuta `python3 -m portao medir bancada/casos.json`. Comprueba que hay 24 respuestas, 22 aciertos y cero errores de ejecución. Las decisiones de `synonym` y `contradiction` difieren de las que figuran en la lista de resultados esperados.
4. 🤖 Pega este mensaje en tu agente de código. «Añade al banco de pruebas un ejemplo sintético de una pantalla equivocada en mi dominio. Registra el resultado esperado antes de medir, conserva el requisito de confirmación y muestra el diff y el marcador». Comprueba el resultado con `python3 -m unittest discover -s tests`. Vuelve a ejecutar el banco de pruebas. Si añades un caso, obtendrás 25 respuestas. La prueba identifica las nuevas discrepancias por el identificador del caso.
5. 🧠 Si vas a comparar un dictamen externo, consulta la sección de medición del README y empieza con cuatro casos. Para Google, comprueba que la clave esté en el entorno y usa únicamente el banco de pruebas sintético. Para Haiku, comprueba la sesión de Claude Code con la suscripción. Espera cuatro respuestas y revisa el contador de errores. Usa los mismos cuatro casos para la comparación.

## Operación y seguimiento

El sistema integrador invoca el kit. No hace falta un programador de tareas. Cuando hagas una medición, guarda el JSON de la CLI en un archivo y conserva la versión de la lista de resultados esperados. Al registrar las decisiones de una aplicación, guarda solo los datos necesarios.

## Si algo falla

Consulta [FALHAS.md](FALHAS.md). Si falta un campo, la CLI devuelve el código 2. Si el dictamen no está disponible, el proceso queda en pausa. Antes de modificar la lista de impactos, crea una entrada de prueba que reproduzca el caso.

## Siguiente paso

Usa el contrato local como base de un flujo de revisión humana. Confirma el destino y los efectos de la acción en el propio sistema que los controla.