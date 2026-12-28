<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Institut-du-Numerique-Responsable/.github/main/profile/assets/inr-logo-horizontal-blanc.svg">
    <img src="https://raw.githubusercontent.com/Institut-du-Numerique-Responsable/.github/main/profile/assets/inr-logo-horizontal-couleur.svg" alt="Institut du Numérique Responsable" width="300">
  </picture>
</p>

# Green Codex

[English](README.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | **Español**

[![Release](https://img.shields.io/github/v/release/Institut-du-Numerique-Responsable/green-codex?sort=semver&label=release&color=0d3280)](https://github.com/Institut-du-Numerique-Responsable/green-codex/releases)
[![Validation](https://github.com/Institut-du-Numerique-Responsable/green-codex/actions/workflows/validate.yml/badge.svg)](https://github.com/Institut-du-Numerique-Responsable/green-codex/actions/workflows/validate.yml)
[![Rules](https://img.shields.io/badge/rules-388%20IDs-006b80)](green-codex/references/sources.md)
[![Built for Codex](https://img.shields.io/badge/built%20for-Codex-0d3280)](https://learn.chatgpt.com/docs/build-skills)
[![Languages](https://img.shields.io/badge/docs-EN%20%7C%20FR%20%7C%20DE%20%7C%20ES-506176)](#green-codex)
[![License](https://img.shields.io/badge/license-Apache--2.0%20%2B%20CC%20BY%204.0%20%2B%20CC%20BY--SA%204.0-506176)](LICENSE)
[![Website](https://img.shields.io/badge/website-green--codex-006b80)](https://institut-du-numerique-responsable.github.io/green-codex/en/)
[![INR](https://img.shields.io/badge/INR-Institut%20du%20Num%C3%A9rique%20Responsable-0d3280)](https://institutnr.org/)

Green Codex es un skill de Codex. Aplica las prácticas de Green IT y de Numérique Responsable
(digital responsable) mientras usted diseña, programa, revisa o audita software y servicios
digitales.

Convierte las recomendaciones de RGESN, GR491, Opquast y RGAA en un flujo de trabajo para Codex:
seleccionar las reglas que corresponden a la tarea, proponer un cambio concreto y comunicar cada
resultado con su prueba. El Institut du Numérique Responsable (INR) lo mantiene. El enfoque se
presenta en el sitio web del INR (en francés):
[Écoconcevoir avec un assistant de code](https://institutnr.org/ecoconcevoir-avec-un-assistant-de-code).

![Ejemplo de solicitud, de hallazgo y de balance NR final producidos con Green Codex](docs/images/readme-examples.es.svg)

El paquete actual es la versión `1.1.0` (véanse [`VERSION`](VERSION) y el
[registro de cambios](CHANGELOG.md), en inglés).

## Inicio rápido

Para una primera instalación en macOS o Linux, con Git y Codex ya instalados, clone este
repositorio y abra su carpeta raíz:

```bash
git clone https://github.com/Institut-du-Numerique-Responsable/green-codex.git
cd green-codex
```

Copie el directorio `green-codex` en su directorio personal de skills. Si el destino ya existe,
siga los pasos de actualización que figuran más abajo; no ejecute una copia de primera
instalación sobre una instalación existente.

```bash
mkdir -p ~/.agents/skills
cp -R green-codex ~/.agents/skills/green-codex
```

Compruebe la copia con `ls ~/.agents/skills/green-codex/SKILL.md`. En Codex CLI o en la
extensión del IDE, escriba `$green-codex` en su solicitud. Codex también puede seleccionar el
skill por sí mismo cuando la solicitud coincide con su descripción. Si el skill no aparece,
reinicie Codex. La detección de los skills personales utiliza `~/.agents/skills` según la
[documentación oficial](https://learn.chatgpt.com/docs/build-skills) (en inglés).

Una primera solicitud:

```text
$green-codex
Revisa esta pull request según las prácticas de digital responsable. Cita los
archivos, las pruebas y las comprobaciones pendientes.
```

Vea el [recorrido de instalación de 50 segundos](https://institut-du-numerique-responsable.github.io/green-codex/en/#installation-video)
(en inglés) o lea su transcripción en la misma página.

### Actualizar una instalación existente

Desde la carpeta del repositorio clonado, saque la versión anterior de la carpeta de skills
antes de la copia. Elija un nombre de copia de seguridad que esté libre.

```bash
git pull
mv ~/.agents/skills/green-codex ~/green-codex-backup
cp -R green-codex ~/.agents/skills/green-codex
```

Traslade sus cambios locales desde la copia de seguridad y, después, reinicie Codex. La ruta
del hook opcional no cambia. El [sitio web](https://institut-du-numerique-responsable.github.io/green-codex/en/#maintain)
(en inglés) también trata el hook, la comprobación estática y la desinstalación.

La guía para usuarios y colaboradores existe en [inglés](docs/guide/en/index.md) y en
[francés](docs/guide/fr/index.md).

## Ejemplos de solicitudes

| Usted pide | Green Codex hace |
| --- | --- |
| `$green-codex` Revisa este cambio. | Selecciona las reglas que corresponden a los archivos modificados y comunica los hallazgos con archivo, línea y prueba. |
| `$green-codex` Audita el ecodiseño de este servicio. | Empieza por la necesidad y el uso real (3U), enumera las familias evaluadas, las exclusiones y las pruebas que faltan. |
| `$green-codex` Añade un panel que se actualice cada 5 segundos. | Pregunta primero qué demuestra la necesidad, propone después una actualización por evento del servidor en lugar de polling e indica qué medir. |
| `$green-codex` Revisa este agente de soporte con IA según la carta de IA responsable. | Identifica los compromisos afectados, las pruebas que faltan y los tests, sin modificar nada. |
| `$green-codex` Compara estos dos formatos de imagen para nuestras páginas. | Fija una referencia y una unidad funcional antes de cualquier afirmación, y comunica como desconocida una ganancia no medida. |

Un hallazgo conserva este formato, que permanece en inglés:

```text
REVIEW_REQUIRED SERVICE-EFF-001 at docs/specs/dashboard.md:12
No evidence that users need figures refreshed every 5 seconds.
Action: confirm the need, then update on a server event instead of polling (CODE-EFF-017).
Verification: usage tally on the current page, then request count before and after.
```

Este juicio precede al código. Una comprobación estática lee patrones en archivos; el skill
sopesa la necesidad, los compromisos y las pruebas que faltan, y le deja la decisión a usted.

## Qué cubre

- ecodiseño digital y de software;
- eficiencia de la energía, los datos, el almacenamiento, la red y la infraestructura;
- interfaces de usuario accesibles y resilientes;
- uso responsable de la IA, incluidos el tamaño del modelo, el contexto, la caché y la
  minimización de datos;
- 15 prácticas de uso responsable de Codex para el contexto, los encargos, las directrices
  duraderas, la verificación y un cómputo proporcionado;
- auditorías basadas en pruebas, con gravedad, confianza y pasos de verificación;
- utilidad del servicio, longevidad de los dispositivos, acceso inclusivo, retirada y efectos rebote;
- medición reproducible que separa los indicadores indirectos de recursos, la energía y los
  impactos ambientales modelizados.

El catálogo también orienta las recomendaciones para despliegues serverless y edge, servicios
móviles y offline-first, IoT y sistemas embebidos, sistemas distribuidos, NoSQL y plataformas de
datos, así como para estos lenguajes y frameworks: Java, Kotlin, Scala, Rust, C, C++, C#, Swift,
Go, Python, JavaScript, TypeScript, PHP, Ruby, Julia, Nim, Zig, Shell, SQL, PL/SQL, HTML, CSS,
React, Vue, Angular, Svelte, Preact, Astro y Solid. La detección acota la revisión; no hace que
todas las reglas sean aplicables a todos los archivos.

El catálogo contiene 388 identificadores del proyecto. Codex lee únicamente las secciones que
una tarea necesita.

| Familia | Identificadores | Número |
| --- | --- | ---: |
| [Reglas técnicas](green-codex/references/rules.md) | `SERVICE-*`, `CODE-*`, `API-*`, `WEB-*`, `DB-*`, `INFRA-*`, `OPS-*`, `NET-*`, `HW-*`, `AI-EFF-*`, `MEASURE-*`, `ARCH-*`, `LANG-*` | 221 |
| [Sobriedad de tokens](green-codex/references/token-sobriety.md) | `NR-TOK-*` | 30 |
| [Uso responsable de Codex](green-codex/references/usage-practices.md) | `USAGE-CODEX-*` | 15 |
| [Carta de IA responsable](green-codex/references/responsible-ai-charter.md) | `AI-CHARTER-*` | 10 |
| [Carta NR](green-codex/references/nr-charter.md) | `NR-CHARTER-*` | 5 |
| [BP-AIR](green-codex/references/air-practices.md) | `AIR-*` | 18 |
| [Madurez de las partes interesadas](green-codex/references/stakeholder-maturity.md) | `STAKE-*` | 48 |
| [RIA31](green-codex/references/ria31.md) | `RIA-*` | 41 |

Estos identificadores pertenecen a este proyecto. Orientan el enrutamiento y el trabajo de
ingeniería; no son números de criterios oficiales ni una puntuación de conformidad. Consulte el
[inventario de fuentes](green-codex/references/sources.md) (en inglés) para conocer la
procedencia y los límites de cobertura.

## Cómo se aplican las reglas

Green Codex no califica ningún lenguaje, framework, proveedor de nube o base de datos como
intrínsecamente «verde». Las prácticas se aplican a la manera en que una tecnología se diseña,
se configura y se opera: primero la funcionalidad útil, después menos trabajo de CPU y de
memoria, menos solicitudes y bytes, almacenamiento acotado, accesibilidad, seguridad y un ciclo
de vida documentado.

Cuando se utiliza el skill, Codex sigue esta secuencia:

1. **Descubrir el alcance.** Identifica la etapa del ciclo de vida, el impacto en los usuarios,
   los flujos de datos, la carga de trabajo y las tecnologías a partir de los archivos fuente,
   los manifiestos, los lockfiles y la configuración de ejecución.
2. **Enrutar las reglas.** Aplica las reglas universales y todas las familias pertinentes de
   [`green-codex/references/rules.md`](green-codex/references/rules.md). Un proyecto React recibe
   tanto `LANG-JS-*` como `LANG-REACT-*`; SQL y PL/SQL reciben sus respectivos conjuntos de reglas.
3. **Convertir las recomendaciones en acción.** Para cada regla aplicable, propone un cambio
   concreto o confirma que la implementación actual es adecuada: acotar la paginación, eliminar
   las columnas devueltas sin uso, evitar las consultas N+1, transmitir en streaming los archivos
   grandes, limitar los reintentos, cargar los medios de forma diferida o fijar un período de
   conservación de los datos.
4. **Exigir pruebas.** Cada regla aplicable evaluada se comunica como `PASS`, `FAIL` o
   `REVIEW_REQUIRED`, con el archivo y la línea (o la prueba del servicio), el impacto, la
   gravedad, la confianza y un método de verificación, como un test, un benchmark, un plan de
   consulta, un perfil de asignaciones, una traza de red o una estimación SCI.
5. **Preservar los compromisos responsables.** Ninguna optimización puede debilitar la seguridad,
   la corrección, la accesibilidad, la resiliencia, la privacidad ni las necesidades de los
   usuarios. Un cambio de lenguaje, una migración de nube o una reducción de modelo solo se
   recomienda cuando su beneficio está demostrado para la carga de trabajo real.

Los cambios específicos reciben comprobaciones específicas; las auditorías completas documentan
además la cobertura y las exclusiones. Las correspondencias seleccionadas con el RGESN se
registran con su edición en la [referencia de criterios](green-codex/references/criteria.md)
(en inglés); esto no establece una conformidad formal.

## Guías para necesidades específicas

Seleccione estas referencias según la tarea evaluada; no constituyen una lista de comprobación
que deba recorrerse entera.

### Diseño de servicios con las 3U

Comience la evaluación de un servicio con [la guía de las 3U](green-codex/references/three-u.md)
(en inglés): **utile** (útil: comparar los resultados útiles y el esfuerzo de corrección con el
proceso actual), **utilisé** (utilizado: observar el uso real cuando surge la necesidad) y
**utilisable** (utilizable: observar la realización autónoma de la tarea, incluida una
interacción accesible). Unas pocas tareas comparables, un recuento voluntario de usos y
recorridos observados bastan para iniciar esta evaluación. Acuerde los criterios para el
servicio; no existe un objetivo universal de adopción ni una puntuación combinada. Sin pruebas
de uso, la adopción real permanece en `REVIEW_REQUIRED`.

### IA responsable

Para el trabajo con IA, Green Codex aplica la carta de IA responsable del INR y de ISIT mediante
[una referencia específica](green-codex/references/responsible-ai-charter.md) (en inglés).
Distribuye los dieciséis compromisos de la carta en cuatro ejes: personas, inclusión y ética,
confianza y responsabilidad ambiental. Diez reglas `AI-CHARTER-*` tratan los tres primeros
ejes; las reglas existentes de IA y de medición cubren la frugalidad y el ciclo de vida. La
carta completa sigue siendo una referencia para las cuestiones pertinentes o para una auditoría
explícita de la carta, sin ser una lista obligatoria para cada tarea de IA.

La aplicación diaria se ajusta a la tarea: comprobar los permisos sobre datos y herramientas de
un agente de IA, la indicación de las fuentes de un chatbot, la supervisión humana de las
decisiones de riesgo, o la participación y la formación del personal en un despliegue en el
lugar de trabajo. Una herramienta auxiliar sin IA no desencadena una auditoría organizativa.

Algunos comportamientos del producto se pueden probar de forma automática: aislamiento entre
inquilinos (tenants), elusión de aprobaciones, fallos de recuperación de información y
presupuestos de recursos. Los recorridos de accesibilidad necesitan también comprobaciones
manuales; los compromisos de participación, formación y compras requieren pruebas humanas. Que
los tests pasen nunca certifica a una organización ni la conformidad con el Reglamento de IA
(AI Act). El [catálogo de evaluación](evals/README.md) (en inglés) incluye siete escenarios de
la carta, entre ellos un control que impide convertir una tarea pequeña y ajena en una auditoría
de la carta.

### Carta NR, arquitectura, partes interesadas y RIA31

- [Carta NR](green-codex/references/nr-charter.md): cinco ejes traducidos en expectativas
  concretas para los lenguajes de programación y las tareas en lenguaje natural.
- [BP-AIR](green-codex/references/air-practices.md): decisiones de arquitectura adaptadas de
  18 fichas de origen.
- [Madurez de las partes interesadas](green-codex/references/stakeholder-maturity.md):
  solicitudes de pruebas basadas en 48 preguntas de origen, sin reproducir el método oficial de
  puntuación.
- [RIA31](green-codex/references/ria31.md): adaptaciones de 41 preguntas observadas en el sitio
  de origen; la referencia explica la diferencia con el documento anterior de 31 preguntas.
  RIA31 es distinto del reglamento europeo sobre la IA.

Una comprobación aplicable a la que le faltan pruebas permanece en `REVIEW_REQUIRED`. Los
documentos generados no pueden establecer las decisiones humanas ni la adopción real por parte
de la organización.

### Sobriedad del propio Codex

Las [reglas de sobriedad de tokens](green-codex/references/token-sobriety.md) (en inglés)
abarcan de NR-TOK-001 a NR-TOK-030 para Codex. Definen salvaguardas obligatorias,
recomendaciones por defecto, acciones que dependen de las capacidades disponibles y un informe
de sesión conciso. Menos tokens y menos llamadas innecesarias reducen el procesamiento empleado
para un mismo resultado, siempre que se preserve la calidad. Los ahorros de tokens y de coste
requieren mediciones comparables; no establecen ahorros ambientales, que dependen del modelo,
de la infraestructura y del uso.

La [guía de aplicación para Codex](green-codex/references/codex-token-sobriety.md) (en inglés)
documenta las búsquedas específicas, las pruebas obsoletas, la compactación, la caché, la
delegación en agentes, los criterios de aceptación y los límites de la medición, con fuentes
oficiales y un ejemplo desarrollado.

Cuando la tarea se refiere al propio Codex, el skill aplica las 15 prácticas redactadas por el
proyecto en
[`green-codex/references/usage-practices.md`](green-codex/references/usage-practices.md):
contexto inicial pertinente, bifurcaciones (forks) y límites de la tarea, compactación
deliberada, mapa del código mantenido al día, encargos completos, delegación acotada,
directrices de proyecto duraderas, verificación proporcionada, selección del modelo y del nivel
de razonamiento, trabajo en paralelo justificado y ejecuciones no interactivas mínimas.

### Reglas de expresión

Green Codex aplica [reglas de expresión y de mensajes de commit](green-codex/references/expression.md)
(en inglés) en todos los idiomas. El skill incluye una forma breve para las respuestas de chat
y carga esta referencia antes de redactar un texto que perdura. Son convenciones editoriales del
proyecto, y las salidas reales requieren una revisión manual.

## Medición y pruebas

Para las comparaciones o las afirmaciones ambientales, lea el protocolo
[`measurement.md`](green-codex/references/measurement.md) (en inglés). Define la tarea útil y la
unidad funcional, la referencia equivalente, el perímetro de medición, las condiciones de carga,
la incertidumbre y los compromisos del ciclo de vida. Los indicadores indirectos de recursos,
los recuentos de tokens, la latencia y el coste no son mediciones directas de carbono. Cuando el
método SCI es aplicable, el informe registra los componentes operativo e incorporado, los
factores, la asignación, el período y la incertidumbre; las pruebas que faltan permanecen en
`REVIEW_REQUIRED`.

Las ganancias de energía o de carbono comunicadas nunca son promesas universales. Una medición
debe indicar su carga de trabajo, su referencia, su entorno, su método, su duración y su
incertidumbre. Cuando la CI alojada no puede proporcionar datos de energía fiables, el skill
comunica `REVIEW_REQUIRED` en lugar de inventar un resultado.

## Comprobaciones y herramientas

### Balance NR al final de la tarea

Una tarea que aplica o evalúa al menos una regla termina con una explicación concisa de las
acciones NR realizadas, con los identificadores de las reglas, los beneficios para los usuarios,
las pruebas y las comprobaciones pendientes. Una respuesta sencilla sin regla aplicable no
necesita balance. Para la automatización, utilice `green-codex/scripts/nr_summary.py` con un
registro de tarea actual y un alcance de análisis explícito. El script valida el registro y
vuelve a ejecutar las tres comprobaciones estáticas; no certifica las demás reglas. Consulte
[el formato del registro, el comando y la integración del hook](green-codex/references/closing-summary.md)
(en inglés).

Un hook nativo opcional comprueba la estructura del balance y solicita como máximo una
corrección. Actúa después de una llamada a `$green-codex` o sobre un balance ya iniciado; citar
un identificador de regla no lo activa. Instálelo de forma explícita desde el directorio
persistente del skill y, después, revise y apruebe sus dos entradas en `/hooks` de Codex; copiar
el skill no basta para habilitarlo. Consulte la guía enlazada para conocer los límites de
detección, la instalación, la verificación y la desinstalación.

### Comprobaciones automáticas de sobriedad

El repositorio incluye un verificador estático sin dependencias para antipatrones de alta
confianza. Señala `SELECT *` en SQL, la reproducción automática de medios y el polling de
JavaScript sin límite, con referencias de archivo y línea. Pide una revisión, sin fallar, de
`SELECT table.*` y de `SELECT * FROM` escrito en una cadena de Go, Java, JavaScript, Kotlin,
PHP, Python, Ruby, Rust, Scala o TypeScript. Se mantiene conservador de forma deliberada: un
análisis sin hallazgos no es una declaración de conformidad, y el rendimiento, la energía, la
accesibilidad y la arquitectura siguen requiriendo tests o mediciones específicos.

```bash
python3 green-codex/scripts/test_sobriety.py
python3 green-codex/scripts/check_sobriety.py --path .
python3 green-codex/scripts/check_sobriety.py --path . --format json
```

Las mismas comprobaciones se ejecutan en el workflow `validate` de GitHub Actions. Los umbrales
propios de un proyecto y las reglas adicionales solo deben añadirse con un test de regresión y
pruebas documentadas.

## Límites

Green Codex es una guía de ingeniería reutilizable. No sustituye a los referenciales oficiales
ni a una auditoría formal de conformidad, y no mide ni la energía ni el carbono. El proyecto
registra las ediciones comprobadas cuando procede; los equipos deben verificar las versiones
vigentes y documentar sus propias pruebas antes de formular una declaración formal.

Las 3U parten de una necesidad confirmada. El trabajo técnico de IA utiliza las reglas de
eficiencia; las secciones de la carta se leen para evaluaciones explícitas o riesgos
identificados. La inspección puede bastar para los cambios sencillos; los benchmarks resuelven
una incertidumbre significativa. Los alias de reglas conservan los identificadores existentes
sin exigir hallazgos duplicados.

El escáner excluye de los hallazgos de proyección excesiva los tests directos de existencia en
SQL. Los comentarios y los ejemplos en cadenas de JSX/TSX se enmascaran; los medios en plantillas
requieren revisión porque este escáner no es un compilador de JavaScript ni de Vue. Un análisis
sin hallazgos no puede demostrar todo el comportamiento en ejecución.

La salida de la evaluación separa `FORMAT` de `SEMANTIC`. Las coincidencias de palabras clave
nunca validan por sí solas un razonamiento; `--strict-format` exige además identificadores y
términos literales. Consulte las [instrucciones de evaluación](evals/README.md) (en inglés) y el
[registro de auditoría y correcciones](docs/audit-skill-2026-09-14.md).

## Archivos incluidos

- `green-codex/SKILL.md`: flujo de trabajo y orientación para las decisiones;
- `green-codex/agents/openai.yaml`: metadatos de interfaz para la detección del skill;
- `green-codex/references/rules.md`: reglas completas para frontend, backend, datos,
  accesibilidad, calidad web, IA responsable, arquitecturas modernas, operaciones y
  recomendaciones específicas por lenguaje y framework;
- `green-codex/references/criteria.md`: mapa compacto de criterios y lista de pruebas;
- `green-codex/references/measurement.md`: protocolo de comparación, niveles de prueba y límites
  del carbono;
- `green-codex/references/three-u.md`: pequeños tests prácticos de utilidad, uso real y usabilidad;
- `green-codex/references/responsible-ai-charter.md`: trazabilidad de la carta, acciones diarias
  y requisitos de prueba;
- `green-codex/references/usage-practices.md`: 15 prácticas redactadas por el proyecto y
  adaptadas a Codex, con fuentes oficiales para los mecanismos propios de Codex;
- `green-codex/references/closing-summary.md`: formato del registro, comando y límites de
  integración;
- `green-codex/references/sources.md`: inventario de fuentes y lagunas de procedencia;
- `green-codex/references/reuse-rights.md`: atribución y condiciones de reutilización;
- `green-codex/scripts/check_sobriety.py`: comprobaciones estáticas conservadoras para
  determinados antipatrones de alta confianza;
- `green-codex/scripts/nr_summary.py`: valida los registros de tarea y genera el balance NR final;
- `green-codex/scripts/nr_hook.py`: comprobación nativa opcional del balance; instálela con
  `scripts/install_nr_hook.py` desde el directorio del skill instalado y, después, apruébela en
  `/hooks` de Codex;
- `green-codex/scripts/run_evals.py`: comprobaciones de formato y revisiones semánticas
  vinculadas a un hash, separadas entre sí;
- `evals/cases.json`: escenarios realistas de evaluación del comportamiento;
- `evals/README.md`: procedimiento para ejecutar las evaluaciones sobre respuestas de Codex
  guardadas;
- `docs/green-claude-mapping.md` (fuera del paquete instalado): correspondencia entre las
  277 reglas de Green Claude 1.5.0 y los identificadores de Green Codex, con el estado de cada
  regla;
- `scripts/render-readme-examples.py`: genera la imagen de ejemplo de esta página en cada idioma.

## Contribuir

Utilice el skill para auditorías, revisiones de código, decisiones de arquitectura y trabajo de
implementación. Los hallazgos deben distinguir las pruebas observadas de las recomendaciones y
no deben sacrificar la seguridad, la corrección, la accesibilidad ni la resiliencia a cambio de
una puntuación ambiental.

Las issues y las pull requests son bienvenidas en el [repositorio de GitHub](https://github.com/Institut-du-Numerique-Responsable/green-codex).
Consulte [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) y
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) antes de contribuir.

Ejecute el test de humo del paquete y el validador de skills de Codex antes de publicar cambios:

```bash
python3 green-codex/scripts/test_skill.py
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py green-codex
```

Este README existe en inglés, francés, alemán y español. Un cambio en uno de los archivos debe
trasladarse a los otros tres; `scripts/check-metadata.py` compara sus secciones, sus enlaces
locales y sus bloques de código.

### Proceso de publicación

La versión se guarda en `VERSION` y debe coincidir con la etiqueta de la versión publicada
(`vX.Y.Z`). Ejecute los dos comandos de validación, actualice `CHANGELOG.md` y cree una release
de GitHub a partir de la etiqueta. Consulte el workflow de CI para conocer las comprobaciones
que se ejecutan en cada pull request.

## Licencia y fuentes

El código y los scripts de test se distribuyen bajo la licencia Apache-2.0. La documentación y
el contenido de las reglas están disponibles bajo
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), salvo las adaptaciones marcadas de
forma explícita como [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Consulte
[LICENSE](LICENSE) y [LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0).

Las referencias de sobriedad de tokens inspiradas en Caveman y adaptadas de él se distribuyen
bajo la licencia Apache-2.0. Consulte la
[atribución a terceros](green-codex/references/third-party-attributions.md) (en inglés) para
conocer el copyright de Julius Brussee, las modificaciones del INR, la independencia y los
límites de procedencia.

El skill incluye adaptaciones acotadas de la carta NR (5 ejes), de BP-AIR (18 fichas), de la
guía de madurez de las partes interesadas (48 preguntas) y del RIA31 en línea (41 preguntas
visibles). Cada instrucción enlaza con su fuente y especifica una acción y una prueba. Las
adaptaciones de BP-AIR, de las partes interesadas y de RIA31 son de forma explícita
CC BY-SA 4.0; la reescritura no exime de las condiciones de licencia de la fuente. Consulte los
[derechos de reutilización](green-codex/references/reuse-rights.md) y el
[inventario completo de fuentes y lagunas de procedencia](green-codex/references/sources.md)
(ambos en inglés).

- [RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- [GR491](https://gr491.isit-europe.org/)
- [Opquast](https://checklists.opquast.com/fr/qualite-numerique/)
- [RGAA](https://accessibilite.numerique.gouv.fr/)
- [Carta de IA responsable, INR/ISIT](https://charter.isit-europe.org/charte-ia/?lang=fr_FR)
- [Especificación SCI](https://sci.greensoftware.foundation/)
- [Referencia de comandos de Codex CLI](https://developers.openai.com/codex/cli/reference)
- [Guía de Codex para `AGENTS.md`](https://developers.openai.com/codex/guides/agents-md)
- [Guía de prompting de OpenAI](https://learn.chatgpt.com/docs/prompting)
- [Buenas prácticas de OpenAI](https://learn.chatgpt.com/guides/best-practices)
- [Guía de modelos de OpenAI](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.5)

## Equipo

Un equipo central del Institut du Numérique Responsable (INR) mantiene Green Codex:

| Nombre | GitHub | Función |
|------|-------|------|
| Guillaume Gallon | [@gridboy](https://github.com/gridboy) | Mantenedor |
| Guillaume Bourgeois | [@bourgeoisguillaume01-glitch](https://github.com/bourgeoisguillaume01-glitch) | Mantenedor |
| Vincent Courboulay | [@vincentcourboulay](https://github.com/vincentcourboulay) | Mantenedor |

Consulte [AUTHORS.md](AUTHORS.md) para ver la lista completa de contribuidores.

## Sitio web

El sitio web del proyecto se publica desde [`docs/`](docs/) con una página de inicio ligera y
accesible, metadatos estructurados, un sitemap, `robots.txt` y un resumen `llms.txt` para los
motores de búsqueda y los asistentes de IA. Está disponible en francés y en inglés:

- Francés: <https://institut-du-numerique-responsable.github.io/green-codex/>
- Inglés: <https://institut-du-numerique-responsable.github.io/green-codex/en/>
