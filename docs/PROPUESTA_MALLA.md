# Propuesta de malla maestra (v2)

Documento de diseño aprobado. Las clases existentes ya usan la numeración nueva; la columna de origen indica el identificador anterior. La fuente estructurada es [`tools/malla.json`](../tools/malla.json).

**391 clases** en **32 bloques** y **8 etapas** (hoy: 263 clases, 26 bloques). Mantener 180, mover 2, ampliar 81, nuevas 128. Con fuente pendiente: 42.

## Principios

1. Ninguna clase actual se elimina ni se fusiona: cada una aparece exactamente una vez como origen.
2. Un tema tiene una sola clase dueña. Donde dos clases actuales se solapan, ambas se conservan con un enfoque distinto declarado en su aporte; el texto repetido se reemplaza por un enlace a la dueña y lo propio de cada una se queda.
3. Toda dependencia apunta a una clase anterior en el recorrido.
4. Los bloques tienen el tamaño que pide su materia; no hay cuota.
5. Cada clase tiene un diagrama descrito para su contenido y no reutilizable.
6. Ninguna clase nueva marcada con fuente pendiente se redacta antes de localizar y leer la fuente.
7. Los ejemplos ficticios se rotulan y se separan de experiencia real; no hay datos personales.

Acciones: **mantener** (mismo bloque temático, sin cambio de fondo), **mover** (cambia de bloque temático), **ampliar** (se le agrega o precisa contenido, incluida la diferenciación frente a una clase vecina), **nueva**. El renumerado por sí solo no cuenta como mover.

## Resumen por etapa y bloque

| Etapa | Bloque nuevo | Antes (bloque actual: clases) | Después | Mantener | Mover | Ampliar | Nuevas |
|---|---|---|---|---|---|---|---|
| 1. Comprender el sistema | B01 Fundamentos del proceso de selección | B01: 13 | 15 | 11 | 0 | 2 | 2 |
| 1. Comprender el sistema | B02 Psicología laboral | B02: 10 | 11 | 10 | 0 | 0 | 1 |
| 1. Comprender el sistema | B03 Competencias | B03: 10 | 12 | 10 | 0 | 0 | 2 |
| 2. Conocerse y ordenar evidencia | B04 Autoconocimiento | B04: 10 | 10 | 6 | 0 | 4 | 0 |
| 2. Conocerse y ordenar evidencia | B05 Experiencias profesionales y evidencia | B05: 10 | 12 | 6 | 0 | 4 | 2 |
| 2. Conocerse y ordenar evidencia | B06 CV y marca profesional | B06: 10 | 11 | 6 | 0 | 4 | 1 |
| 2. Conocerse y ordenar evidencia | B07 Estrategia de búsqueda de empleo | B07: 10 | 14 | 6 | 0 | 4 | 4 |
| 3. Responder y comunicar | B08 Formatos de entrevista | B08: 10 | 10 | 6 | 0 | 3 | 1 |
| 3. Responder y comunicar | B09 Métodos de respuesta | B09: 10 | 12 | 2 | 0 | 8 | 2 |
| 3. Responder y comunicar | B10 Comunicación | B10: 10 | 14 | 3 | 0 | 7 | 4 |
| 3. Responder y comunicar | B11 Habilidades sociales y autorregulación | B11: 10 | 14 | 5 | 0 | 5 | 4 |
| 3. Responder y comunicar | B12 Entrevistas remotas y accesibles | B12: 10 | 14 | 7 | 1 | 2 | 4 |
| 4. Demostrar en evaluaciones | B13 Evaluaciones psicolaborales | B13: 10 | 19 | 9 | 0 | 1 | 9 |
| 4. Demostrar en evaluaciones | B14 Evaluaciones técnicas | B14: 10 | 13 | 8 | 0 | 2 | 3 |
| 4. Demostrar en evaluaciones | B15 Entrevistas TI | B15: 10 | 17 | 5 | 0 | 5 | 7 |
| 4. Demostrar en evaluaciones | B16 Evaluaciones por familia ocupacional | no existía | 8 | 0 | 0 | 0 | 8 |
| 4. Demostrar en evaluaciones | B17 Casos prácticos | B16: 10 | 13 | 7 | 0 | 3 | 3 |
| 5. Contextos y derechos | B18 Empleo público en Chile: el concurso | B17: 10 | 13 | 6 | 0 | 4 | 3 |
| 5. Contextos y derechos | B19 Empleo público: regímenes especiales | no existía | 7 | 0 | 0 | 0 | 7 |
| 5. Contextos y derechos | B20 Sector privado y tipos de organización | B18: 10 | 13 | 6 | 0 | 4 | 3 |
| 5. Contextos y derechos | B21 Contratos y trabajo no estándar | no existía | 4 | 0 | 0 | 0 | 4 |
| 5. Contextos y derechos | B22 Derechos, ética e integridad | B19: 10 | 14 | 7 | 0 | 3 | 4 |
| 5. Contextos y derechos | B23 Inclusión y trayectorias diversas | no existía | 4 | 0 | 0 | 0 | 4 |
| 6. Decidir, ingresar y evolucionar | B24 Remuneración y negociación | B24: 10 | 16 | 9 | 0 | 1 | 6 |
| 6. Decidir, ingresar y evolucionar | B25 Incorporación y primeros 90 días | B25: 10 | 14 | 9 | 0 | 1 | 4 |
| 6. Decidir, ingresar y evolucionar | B26 Transiciones de carrera | B26: 10 | 18 | 8 | 0 | 2 | 8 |
| 6. Decidir, ingresar y evolucionar | B27 Liderazgo y conflictos | B20: 10 | 11 | 8 | 0 | 2 | 1 |
| 7. Diseñar y conducir la selección | B28 Atracción y gestión del reclutamiento | no existía | 8 | 0 | 0 | 0 | 8 |
| 7. Diseñar y conducir la selección | B29 Diseño de selección | B22: 10 | 16 | 9 | 0 | 1 | 6 |
| 7. Diseñar y conducir la selección | B30 IA y selección | B21: 10 | 14 | 5 | 0 | 5 | 4 |
| 7. Diseñar y conducir la selección | B31 Organizaciones pequeñas y ciclo posterior a la contratación | no existía | 7 | 0 | 0 | 0 | 7 |
| 8. Integrar y mejorar | B32 Simulación y mejora | B23: 10 | 13 | 6 | 1 | 4 | 2 |
| **Total** |  | **263** | **391** | **180** | **2** | **81** | **128** |

## Listado por bloque

`*` = fuente pendiente. «Origen» usa la numeración actual; «Depende» usa la nueva. El diagrama de cada clase está en el JSON.

## Etapa 1 · Comprender el sistema

### B01 — Fundamentos del proceso de selección

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B01-C01 | El ciclo de selección | Mapa completo del proceso y de quién produce cada documento | — | mantener | B01-C01 |
| B01-C02 | Quién interviene: empleador, consultora, servicios transitorios y portal | Distinguir quién contrata, decide, trata datos y paga | B01-C01 | nueva | — |
| B01-C03 | Análisis de puesto | Obtener tareas y condiciones reales antes de pedir atributos | B01-C01 | mantener | B01-C02 |
| B01-C04 | Perfil de cargo | Redactar el perfil como documento acordado y versionado | B01-C03 | mantener | B01-C03 |
| B01-C05 | Requisitos excluyentes | Someter cada requisito a la prueba de indispensable, deseable o entrenable | B01-C04 | mantener | B01-C04 |
| B01-C06 | Fuentes de candidatos y búsqueda de vacantes | Dueña del mapa de canales y su medición, para ambos lados | B01-C04 | mantener | B01-C05 |
| B01-C07 | Preselección: del aviso a la lista corta | Aplicar criterios iguales y registrar descartes en un caso pequeño | B01-C05 | mantener | B01-C06 |
| B01-C08 | La entrevista inicial | Propósito y límites del primer contacto, remitiendo renta y formato remoto | B01-C07 | ampliar | B01-C07 |
| B01-C09 | Etapas eliminatorias | Distinguir filtro de compensación y su efecto en el resultado | B01-C07 | mantener | B01-C08 |
| B01-C10 | Decisión de selección | Integrar evidencias, excepciones y registro; los sesgos quedan en psicología | B01-C09 | mantener | B01-C09 |
| B01-C11 | Seguimiento del proceso | Avisos, plazos y devolución desde quien conduce el proceso | B01-C10 | mantener | B01-C10 |
| B01-C12 | Cuando el proceso cambia: congelamiento, desierto, reapertura y oferta retirada | Decidir y comunicar interrupciones sin bajar criterios en silencio | B01-C11 | nueva | — |
| B01-C13 | Validez y fiabilidad: la pregunta previa | Introducción conceptual sin cálculo para juzgar cualquier evaluación | B01-C01 | mantener | B01-C11 |
| B01-C14 | Equidad, accesibilidad y datos personales en el proceso | Auditar un proceso básico etapa por etapa | B01-C10 | mantener | B01-C12 |
| B01-C15 | Oferta, negociación e incorporación: cerrar el ciclo | Vista panorámica del cierre, con enlaces a las clases dueñas del detalle | B01-C10 | ampliar | B01-C13 |

### B02 — Psicología laboral

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B02-C01 | Conducta laboral | Distinguir conducta observada de interpretación y contexto | B01-C01 | mantener | B02-C01 |
| B02-C02 | El desempeño como criterio: qué se intenta predecir | Definir tarea, desempeño contextual y contraproducente con contaminantes | B02-C01, B01-C13 | nueva | — |
| B02-C03 | Motivación | Marcos de motivación y qué no se puede inferir en una entrevista | B02-C01 | mantener | B02-C02 |
| B02-C04 | Personalidad y límites | El rasgo como concepto; los instrumentos quedan en psicometría | B02-C01 | mantener | B02-C03 |
| B02-C05 | Cultura organizacional | Qué es cultura y cómo se observa desde dentro | B02-C01 | mantener | B02-C04 |
| B02-C06 | Clima laboral | Percepciones medibles, justicia y satisfacción, distintas de cultura | B02-C05 | mantener | B02-C05 |
| B02-C07 | Ajuste persona puesto | Tipos de ajuste y riesgo de confundirlo con afinidad | B02-C05, B01-C04 | mantener | B02-C06 |
| B02-C08 | Sesgos de evaluación | Reconocer errores de juicio y contramedidas verificables | B02-C01 | mantener | B02-C07 |
| B02-C09 | Validez: construir un argumento | Lógica del argumento de validez para inferencias sobre conducta | B01-C13, B02-C02 | mantener | B02-C08 |
| B02-C10 | Fiabilidad: de dónde viene el error | Fuentes de inconsistencia en observadores, ocasiones e ítems | B01-C13 | mantener | B02-C09 |
| B02-C11 | Ética profesional | Principios y conflictos de interés de quien evalúa | B02-C08 | mantener | B02-C10 |

### B03 — Competencias

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B03-C01 | Definición de competencia | Definición operativa frente a rasgo, tarea y conocimiento | B01-C04, B02-C01 | mantener | B03-C01 |
| B03-C02 | Competencias técnicas | Especificarlas por tareas y estándar | B03-C01 | mantener | B03-C02 |
| B03-C03 | Competencias conductuales | Describir conducta sin juicios de carácter | B03-C01, B02-C01 | mantener | B03-C03 |
| B03-C04 | Competencias básicas y digitales: el piso que se da por supuesto | Describir exigencias de lectura, cálculo y uso digital proporcionadas | B03-C02 | nueva | — |
| B03-C05 | Indicadores observables | Redactar indicadores que dos personas puedan registrar | B03-C03 | mantener | B03-C04 |
| B03-C06 | Niveles de dominio | Definir qué cambia entre niveles: autonomía, complejidad, alcance | B03-C05 | mantener | B03-C05 |
| B03-C07 | Rúbricas | Construir y probar el instrumento de puntuación sobre esos niveles | B03-C06 | mantener | B03-C09 |
| B03-C08 | Diccionario de competencias | Gobernar definiciones, fronteras y versiones | B03-C06 | mantener | B03-C06 |
| B03-C09 | Evidencias | Elegir qué prueba cada afirmación y con qué fuerza | B03-C05 | mantener | B03-C07 |
| B03-C10 | Brechas | Estimar distancia entre perfil y evidencia y planificar cierre | B03-C06, B03-C09 | mantener | B03-C08 |
| B03-C11 | Potencial y capacidad de aprender | Separar dominio actual de evidencia de aprendizaje | B03-C10, B02-C02 | nueva | — |
| B03-C12 | Mapa del cargo | Seleccionar y relacionar pocas competencias para un cargo | B03-C08, B03-C10 | mantener | B03-C10 |

## Etapa 2 · Conocerse y ordenar evidencia

### B04 — Autoconocimiento

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B04-C01 | Historia profesional | Reconstruir la trayectoria como materia prima | B03-C01 | mantener | B04-C01 |
| B04-C02 | Inventario de habilidades | Listar habilidades con respaldo y vigencia | B04-C01, B03-C09 | mantener | B04-C02 |
| B04-C03 | Valores | Priorizar valores y traducirlos en criterios de elección | B04-C01 | mantener | B04-C03 |
| B04-C04 | Intereses | Explorar intereses sin confundirlos con capacidad | B04-C01 | mantener | B04-C04 |
| B04-C05 | Fortalezas | Contrastar una fortaleza con resultados y reconocer su exceso | B04-C02, B03-C05 | ampliar | B04-C05 |
| B04-C06 | Debilidades | Elegir una limitación real y un plan comprobable | B04-C05 | ampliar | B04-C06 |
| B04-C07 | Logros: encontrarlos | Descubrir logros no evidentes en la propia historia; la medición queda en B05 | B04-C01 | ampliar | B04-C07 |
| B04-C08 | Errores: el inventario personal | Seleccionar qué errores son narrables y qué se aprendió; el relato queda en B05 | B04-C01 | ampliar | B04-C08 |
| B04-C09 | Objetivos | Fijar objetivos de desarrollo con criterio de revisión | B04-C03, B04-C04, B04-C05 | mantener | B04-C09 |
| B04-C10 | Presentación personal | Síntesis inicial adaptada a un destinatario | B04-C09 | mantener | B04-C10 |

### B05 — Experiencias profesionales y evidencia

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B05-C01 | Línea temporal | Ordenar episodios con fechas, rol y huecos | B04-C01 | mantener | B05-C01 |
| B05-C02 | Incidentes críticos | Fichar un episodio con nivel de respaldo | B05-C01, B03-C09 | ampliar | B05-C02 |
| B05-C03 | Casos de éxito | Construir el caso completo: situación, decisiones y aporte propio | B05-C02, B04-C07 | ampliar | B05-C03 |
| B05-C04 | Casos de error | Documentar el caso: contención, causa y reparación | B05-C02, B04-C08 | ampliar | B05-C04 |
| B05-C05 | Conflictos | Describir posiciones e intereses sin villanos | B05-C02 | mantener | B05-C05 |
| B05-C06 | Coordinación | Mostrar el aporte en trabajo interdependiente | B05-C02 | mantener | B05-C06 |
| B05-C07 | Resultados medibles | Dueña de línea base, métrica y atribución | B05-C03 | ampliar | B05-C07 |
| B05-C08 | Evidencia documental | Respaldar afirmaciones y su cadena de custodia | B05-C07 | mantener | B05-C08 |
| B05-C09 | Anonimización | Publicar sin exponer a terceros | B05-C08 | mantener | B05-C09 |
| B05-C10 | Portafolio de evidencia profesional | Curar piezas de cualquier oficio ligadas a competencias | B05-C09 | mantener | B05-C10 |
| B05-C11 | Certificaciones, licencias y habilitaciones | Distinguir habilitación legal, competencia certificada y curso; verificar vigencia | B04-C02 | nueva | — |
| B05-C12 | Experiencia informal o de plataforma como evidencia * | Fichas verificables cuando no hubo jefatura ni contrato | B05-C02, B05-C08 | nueva | — |

### B06 — CV y marca profesional

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B06-C01 | CV por cargo | Un CV ficticio completo construido contra un aviso | B05-C07, B01-C04 | ampliar | B06-C01 |
| B06-C02 | Logros en el CV | Comprimir un episodio en una viñeta sin falsear | B06-C01 | ampliar | B06-C02 |
| B06-C03 | CV breve para oficios, turnos y poca experiencia formal | Producir ficha de una página, formulario u oral | B06-C01, B05-C11 | nueva | — |
| B06-C04 | Palabras clave | Extraer y usar vocabulario del cargo con honestidad | B06-C01 | mantener | B06-C03 |
| B06-C05 | Sistemas de seguimiento de postulaciones (ATS) | Qué hace el sistema y qué mitos no sostener | B06-C04 | mantener | B06-C04 |
| B06-C06 | LinkedIn | Perfil coherente con el CV y visibilidad controlada | B06-C01 | mantener | B06-C05 |
| B06-C07 | Portafolio en línea para postular | Publicar y enlazar el portafolio para un lector con poco tiempo | B05-C10, B06-C06 | ampliar | B06-C06 |
| B06-C08 | Carta | Argumentar el ajuste en un texto de postulación | B06-C01 | mantener | B06-C07 |
| B06-C09 | Correo de seguimiento | Mensajes del postulante según momento; el proceso queda en B01 | B06-C08, B01-C11 | ampliar | B06-C08 |
| B06-C10 | Elegir y preparar referentes | Lado del postulante antes de la consulta | B05-C02 | mantener | B06-C09 |
| B06-C11 | Privacidad de la identidad profesional | Controlar datos expuestos en documentos y redes | B06-C06 | mantener | B06-C10 |

### B07 — Estrategia de búsqueda de empleo

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B07-C01 | Objetivo profesional de búsqueda | Foco con criterios de entrada y salida para esta búsqueda | B04-C09 | ampliar | B07-C01 |
| B07-C02 | Mercado y demanda | Muestrear avisos fechados para contrastar el foco | B07-C01 | mantener | B07-C02 |
| B07-C03 | Propuesta de valor | Conectar evidencia con problemas del empleador | B07-C02, B05-C07 | mantener | B07-C03 |
| B07-C04 | Priorización de vacantes | Decidir dónde invertir tiempo sin probabilidades inventadas | B07-C02 | ampliar | B07-C04 |
| B07-C05 | Redes de contacto | Pedir información sin presionar ni inflar vínculos | B07-C03 | mantener | B07-C05 |
| B07-C06 | Postulación espontánea y ferias laborales | Contacto sin vacante con petición concreta y salida | B07-C05 | nueva | — |
| B07-C07 | Intermediación pública: BNE, OMIL y seguro de cesantía | Usar servicios públicos y verificar su relación con beneficios | B07-C02 | nueva | — |
| B07-C08 | Sistema de seguimiento | Registrar estados, fechas y próximas acciones propias | B07-C04 | mantener | B07-C06 |
| B07-C09 | Métricas del embudo | Leer tasas con pocos casos | B07-C08 | ampliar | B07-C07 |
| B07-C10 | Energía y rechazo | Ritmo sostenible y apoyo | B07-C08 | mantener | B07-C08 |
| B07-C11 | Fraudes laborales | Verificar una oferta antes de entregar datos o dinero | B07-C05 | mantener | B07-C09 |
| B07-C12 | Revisión de estrategia | Decidir qué mantener, cambiar o abandonar | B07-C09, B07-C10 | ampliar | B07-C10 |
| B07-C13 | Buscar trabajo estando empleado * | Plan de discreción sin engañar | B07-C08, B06-C11 | nueva | — |
| B07-C14 | Procesos en paralelo: plazos y ofertas simultáneas * | Coordinar decisiones, pedir plazo y retirarse | B07-C08, B01-C15 | nueva | — |

## Etapa 3 · Responder y comunicar

### B08 — Formatos de entrevista

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B08-C01 | Entrevista estructurada | Preguntas iguales, anclas y puntuación independiente | B03-C07, B01-C08 | mantener | B08-C01 |
| B08-C02 | Entrevista semiestructurada | Núcleo común con sondeo planificado: cuándo conviene | B08-C01 | ampliar | B08-C02 |
| B08-C03 | Entrevista no estructurada | Evidencia de sus riesgos y qué hacer si te toca una | B08-C01 | ampliar | B08-C03 |
| B08-C04 | Entrevista conductual | Indagar conducta pasada como formato | B08-C01, B05-C02 | mantener | B08-C04 |
| B08-C05 | Entrevista situacional | Plantear dilemas futuros con claves previas | B08-C01 | mantener | B08-C05 |
| B08-C06 | Panel | Diseñar roles, turnos e independencia | B08-C01 | mantener | B08-C06 |
| B08-C07 | Entrevista presencial y visita al lugar de trabajo | Planificar llegada, accesibilidad, seguridad y observación | B01-C08 | nueva | — |
| B08-C08 | Escucha activa | Registrar y confirmar lo oído en ambos roles | B08-C01 | ampliar | B08-C09 |
| B08-C09 | Repreguntas: cómo formularlas | Dueña del sondeo neutro desde quien entrevista | B08-C04, B08-C08 | mantener | B08-C08 |
| B08-C10 | Cierre | Preguntas finales y próximos pasos | B08-C08 | mantener | B08-C10 |

### B09 — Métodos de respuesta

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B09-C01 | STAR | Estructura base del relato de un episodio | B05-C02, B08-C04 | mantener | B09-C01 |
| B09-C02 | STAR-L | Añadir aprendizaje sin sesgo de resultado | B09-C01 | ampliar | B09-C02 |
| B09-C03 | CAR | Variante breve cuando la tarea es evidente | B09-C01 | ampliar | B09-C03 |
| B09-C04 | PAR | Variante centrada en un problema técnico u operativo | B09-C01 | ampliar | B09-C04 |
| B09-C05 | SOAR | Relatos donde pesa el obstáculo | B09-C01 | ampliar | B09-C05 |
| B09-C06 | SAR | Convención mínima para respuestas muy cortas y sus omisiones | B09-C03 | ampliar | B09-C06 |
| B09-C07 | PREP | Argumentar opiniones sin episodio | B09-C01 | mantener | B09-C07 |
| B09-C08 | 5W2H | Revisar completitud de un relato con preguntas | B09-C01 | ampliar | B09-C08 |
| B09-C09 | Entrevista de incidentes conductuales (BEI) | Cómo responder y analizar la técnica de indagación profunda | B08-C04, B09-C01 | ampliar | B09-C09 |
| B09-C10 | Técnica de incidentes críticos (CIT) | Recoger incidentes para estudiar un puesto, no para responder | B01-C03, B05-C02 | ampliar | B09-C10 |
| B09-C11 | Motivación, por qué esta organización, salida y futuro | Responder preguntas sin episodio con hechos y límites | B09-C01, B07-C03 | nueva | — |
| B09-C12 | Cuando no tienes el ejemplo o no puedes contarlo | Caso análogo, hipotético rotulado o reserva | B09-C07 | nueva | — |

### B10 — Comunicación

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B10-C01 | Síntesis | Jerarquizar un mensaje | B09-C01 | mantener | B10-C01 |
| B10-C02 | Lenguaje claro | Reescribir para ser entendido | B10-C01 | mantener | B10-C02 |
| B10-C03 | Comunicación no verbal | Qué puede y qué no puede inferirse | B10-C02 | ampliar | B10-C03 |
| B10-C04 | Pausas | Usar silencios para pensar y ordenar | B10-C02 | ampliar | B10-C04 |
| B10-C05 | Respuesta de 30 segundos | Dar el titular y ofrecer ampliar | B10-C01 | ampliar | B10-C05 |
| B10-C06 | Respuesta de 60 segundos | Incluir un episodio completo con un solo giro | B10-C05, B09-C01 | ampliar | B10-C06 |
| B10-C07 | Respuesta de 90 segundos | Sostener complejidad: decisión y alternativa descartada | B10-C06 | ampliar | B10-C07 |
| B10-C08 | Explicación técnica | Explicar un concepto cambiando de nivel sin perder exactitud | B10-C02 | mantener | B10-C08 |
| B10-C09 | Comunicación escrita en formularios y chats | Registro, aclaraciones y respuestas escritas durante el proceso | B10-C02, B06-C09 | nueva | — |
| B10-C10 | Presentación oral preparada | Exponer un tema asignado y responder | B10-C07 | nueva | — |
| B10-C11 | Explicar a usuarios, pacientes, apoderados o clientes | Verificar comprensión al informar a quien depende de ello | B10-C08 | nueva | — |
| B10-C12 | Traspaso de turno e información operativa | Entregar estado, pendientes y riesgos con acuse | B10-C01 | nueva | — |
| B10-C13 | Escucha de repreguntas | Lado de quien responde: entender qué falta y ajustar | B08-C09 | ampliar | B10-C09 |
| B10-C14 | Retroalimentación | Pedir y recibir devolución en una conversación | B10-C02 | ampliar | B10-C10 |

### B11 — Habilidades sociales y autorregulación

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B11-C01 | Autocontrol | Regular la reacción durante una interacción | B02-C01 | mantener | B11-C01 |
| B11-C02 | Empatía | Comprender sin dar la razón automáticamente | B11-C01 | mantener | B11-C02 |
| B11-C03 | Ansiedad ante la evaluación | Plan antes, durante y después y cuándo pedir ayuda | B11-C01 | nueva | — |
| B11-C04 | Frustración | Manejar la reacción inmediata ante un bloqueo | B11-C01 | ampliar | B11-C05 |
| B11-C05 | Resiliencia | Recuperación sostenida y recursos, sin culpar a la persona | B11-C04 | ampliar | B11-C03 |
| B11-C06 | Tolerancia a la presión | Distinguir exigencia legítima de riesgo psicosocial | B11-C01 | mantener | B11-C04 |
| B11-C07 | Asertividad | Pedir y opinar con claridad | B11-C02 | ampliar | B11-C06 |
| B11-C08 | Límites | Negarse y sostener el no ante insistencia | B11-C07 | ampliar | B11-C09 |
| B11-C09 | Adaptación | Tipos de adaptación y su evidencia | B11-C01 | ampliar | B11-C07 |
| B11-C10 | Colaboración | Acordar y sostener trabajo conjunto | B11-C02, B05-C06 | mantener | B11-C08 |
| B11-C11 | Personas alteradas y reclamos del público | Contener, proteger y derivar según protocolo | B11-C08, B10-C11 | nueva | — |
| B11-C12 | Integridad cotidiana bajo presión social | Decidir ante encubrir o firmar sin revisar | B11-C08, B02-C11 | nueva | — |
| B11-C13 | Trabajar con diferencias culturales, generacionales y de idioma | Acordar normas sin atribuir conducta al origen | B11-C10 | nueva | — |
| B11-C14 | Reflexión | Revisar una interacción propia con datos | B11-C05, B11-C10 | mantener | B11-C10 |

### B12 — Entrevistas remotas y accesibles

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B12-C01 | Preparación técnica | Probar por capas antes de la sesión | B08-C01 | mantener | B12-C01 |
| B12-C02 | Interrupciones y fallas | Recuperar la conversación cuando algo falla en vivo | B12-C01 | ampliar | B12-C09 |
| B12-C03 | Presencia en cámara | Encuadre, luz y mirada sin actuar | B12-C01 | mantener | B12-C02 |
| B12-C04 | Entrevista remota: diseño y equivalencia | Qué cambia en validez y trato; lado de quien evalúa | B08-C01, B12-C01 | mover | B08-C07 |
| B12-C05 | Entrevista telefónica | Estructurar sin apoyo visual | B10-C06 | mantener | B12-C03 |
| B12-C06 | Video asíncrono | Responder con límite y criterios visibles | B12-C03, B10-C07 | mantener | B12-C04 |
| B12-C07 | Panel de entrevistadores en línea | Atender y registrar cuando el panel está en pantalla | B08-C06, B12-C03 | ampliar | B12-C05 |
| B12-C08 | Pantalla compartida | Mostrar trabajo sin exponer información ajena | B12-C01 | mantener | B12-C06 |
| B12-C09 | Postular con teléfono, poca conectividad o sin espacio propio | Planificar y pedir alternativa ante brecha digital | B12-C02 | nueva | — |
| B12-C10 | Ajustes de accesibilidad | Pedir y ofrecer apoyos proporcionales | B12-C01, B01-C14 | mantener | B12-C07 |
| B12-C11 | Entrevista con intérprete de señas o de lengua | Coordinar roles, turnos y tiempo | B12-C10 | nueva | — |
| B12-C12 | Entrevista en otro idioma | Aclarar y reformular sin intérprete | B12-C01 | mantener | B12-C08 |
| B12-C13 | Entrevista híbrida | Moderar para que sala y remotos participen | B12-C07 | nueva | — |
| B12-C14 | Evaluaciones en línea supervisadas | Entorno, datos capturados, alternativa e incidentes | B12-C02 | nueva | — |

## Etapa 4 · Demostrar en evaluaciones

### B13 — Evaluaciones psicolaborales

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B13-C01 | Finalidad | Para qué se evalúa y qué decisión alimenta | B01-C13, B03-C01 | mantener | B13-C01 |
| B13-C02 | Psicometría | Interpretar puntajes respecto de un grupo normativo | B13-C01 | mantener | B13-C02 |
| B13-C03 | Fiabilidad de instrumentos | Calcular coeficientes y error de medida de un test | B13-C02, B02-C10 | mantener | B13-C06 |
| B13-C04 | Validez de instrumentos | Evidencia y utilidad de un instrumento concreto | B13-C03, B02-C09 | mantener | B13-C05 |
| B13-C05 | Aptitudes | Qué miden las pruebas cognitivas y su impacto | B13-C04 | mantener | B13-C03 |
| B13-C06 | Personalidad: inventarios | Instrumentos, falseamiento y alcance | B13-C04, B02-C04 | mantener | B13-C04 |
| B13-C07 | La entrevista psicolaboral y el informe | Qué conclusiones admite y cómo pedir devolución | B13-C04, B08-C02 | nueva | — |
| B13-C08 | Técnicas proyectivas y de baja evidencia | Examinar su respaldo y preguntar por su uso | B13-C04 | nueva | — |
| B13-C09 | Pruebas de integridad y conducta contraproducente | Qué miden, límites y derechos | B13-C04, B02-C02 | nueva | — |
| B13-C10 | Adaptación de pruebas a otro idioma o país | Por qué traducir no equivale a validar | B13-C04 | nueva | — |
| B13-C11 | Aptitud física y psicosensométrica | Vincular exigencia del cargo, medición y ajuste | B13-C04, B01-C03 | nueva | — |
| B13-C12 | SJT | Pruebas de juicio situacional: formato y claves | B08-C05, B13-C04 | mantener | B13-C07 |
| B13-C13 | BARS | Escalas ancladas en conducta como método de construcción en evaluación | B03-C07, B13-C04 | ampliar | B13-C09 |
| B13-C14 | Assessment center | Matriz de dimensiones, ejercicios y evaluadores | B13-C13, B03-C05 | mantener | B13-C08 |
| B13-C15 | Entrevista y dinámica grupal, desde ambas sillas | Participar y observar sin premiar solo a quien habla | B13-C14 | nueva | — |
| B13-C16 | Ejercicio de bandeja y análisis escrito | Priorizar solicitudes y justificar por escrito | B13-C14 | nueva | — |
| B13-C17 | Juegos de roles de atención, venta y clase demostrativa | Realizar y autoevaluar una simulación interpersonal | B13-C14, B11-C11 | nueva | — |
| B13-C18 | Evaluaciones gamificadas y con IA | Pedir evidencia de validez y alternativa accesible | B13-C04 | nueva | — |
| B13-C19 | Derechos y límites | Consentimiento, informes y datos del evaluado | B13-C01 | mantener | B13-C10 |

### B14 — Evaluaciones técnicas

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B14-C01 | Lectura del enunciado | Convertir un encargo en requisitos y preguntas | B03-C02 | mantener | B14-C01 |
| B14-C02 | Gestión del tiempo | Asignar tiempo y recortar alcance | B14-C01 | mantener | B14-C02 |
| B14-C03 | Pruebas de conocimiento sin material | Preparar estudio y responder con penalización | B14-C02 | nueva | — |
| B14-C04 | Supuestos | Declararlos, probarlos y ver qué cambia si fallan | B14-C01 | mantener | B14-C03 |
| B14-C05 | Diseño de solución | Comparar opciones antes de construir | B14-C04 | mantener | B14-C04 |
| B14-C06 | Pruebas | Comprobar casos normales y límite | B14-C05 | mantener | B14-C05 |
| B14-C07 | Calidad de datos | Detectar datos defectuosos antes de concluir | B14-C01 | mantener | B14-C06 |
| B14-C08 | Documentación | Escribir lo que el revisor necesita para entender y decidir | B14-C06 | ampliar | B14-C07 |
| B14-C09 | Reproducibilidad | Que otra persona obtenga el mismo resultado | B14-C08 | ampliar | B14-C08 |
| B14-C10 | Muestras de trabajo administrativas y comerciales | Resolver pruebas de escritorio no informáticas | B14-C04 | nueva | — |
| B14-C11 | Prueba práctica presencial de oficio | Ejecutar con material, seguridad y pauta observable | B14-C02, B05-C11 | nueva | — |
| B14-C12 | Defensa oral | Explicar decisiones y límites ante preguntas | B14-C09, B10-C13 | mantener | B14-C09 |
| B14-C13 | Mejora | Usar la devolución para rehacer una entrega | B14-C12 | mantener | B14-C10 |

### B15 — Entrevistas TI

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B15-C01 | Programación | Resolver y explicar código en entrevista | B14-C06 | mantener | B15-C01 |
| B15-C02 | Bases de datos | Modelar y consultar; dueña de la sintaxis y las transacciones | B15-C01 | ampliar | B15-C02 |
| B15-C03 | Datos | Métricas, calidad, Simpson y causalidad | B15-C02, B14-C07 | ampliar | B15-C06 |
| B15-C04 | Frontend, móvil y accesibilidad web | Explicar render, estado y revisar accesibilidad | B15-C01 | nueva | — |
| B15-C05 | QA y pruebas de software | Plan, casos de aceptación e informe de defecto | B15-C01, B14-C06 | nueva | — |
| B15-C06 | Redes, sistemas e infraestructura | Diagnosticar por capas | B15-C01 | nueva | — |
| B15-C07 | Soporte y mesa de ayuda | Diagnosticar con un usuario, priorizar y escalar | B15-C06, B10-C11 | nueva | — |
| B15-C08 | Arquitectura | Razonar estructuras y compromisos | B15-C02 | mantener | B15-C03 |
| B15-C09 | Diseño de sistemas | Estimar capacidad y diseñar bajo carga | B15-C08 | mantener | B15-C08 |
| B15-C10 | Seguridad | Modelar amenazas y mitigaciones | B15-C08 | mantener | B15-C04 |
| B15-C11 | DevOps | Entrega, despliegue y reversión | B15-C08 | ampliar | B15-C05 |
| B15-C12 | Incidentes | Responder y revisar sin culpa; dueña del presupuesto de error | B15-C11 | ampliar | B15-C09 |
| B15-C13 | IA | Preguntas sobre sistemas con modelos y su evaluación | B15-C03 | mantener | B15-C07 |
| B15-C14 | Análisis de negocio y funcional | Obtener requisitos y criterios de aceptación | B15-C02, B14-C04 | nueva | — |
| B15-C15 | Producto y experiencia de usuario | Justificar problema, métrica y experimento | B15-C14 | nueva | — |
| B15-C16 | Comunicación con negocio | Traducir compromisos técnicos a decisiones de negocio | B10-C08, B15-C08 | ampliar | B15-C10 |
| B15-C17 | Liderazgo técnico y entrevista senior | Mostrar influencia, mentoría y decisiones por nivel | B15-C09, B15-C16 | nueva | — |

### B16 — Evaluaciones por familia ocupacional

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B16-C01 | Salud y cuidado * | Casos de cuidado y verificación de registro profesional | B14-C11, B13-C17, B05-C11 | nueva | — |
| B16-C02 | Educación y trabajo con niñas y niños * | Idoneidad y protección en la clase demostrativa | B13-C17, B05-C11 | nueva | — |
| B16-C03 | Comercio y centros de contacto * | Metas, turnos y atención como evidencia | B13-C17, B11-C11 | nueva | — |
| B16-C04 | Construcción, minería e industria * | Acreditaciones y pruebas de faena | B14-C11, B13-C11 | nueva | — |
| B16-C05 | Administración y finanzas * | Conciliación y control interno | B14-C10, B14-C07 | nueva | — |
| B16-C06 | Transporte y logística * | Licencias, conducción e inventario | B14-C11, B13-C11 | nueva | — |
| B16-C07 | Seguridad privada y emergencias * | Protocolo y cursos exigidos | B14-C11, B13-C09 | nueva | — |
| B16-C08 | Gastronomía, turismo y agro * | Prueba en puesto, temporada e inocuidad | B14-C11 | nueva | — |

### B17 — Casos prácticos

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B17-C01 | Definición del problema | Delimitar antes de resolver | B14-C01 | mantener | B16-C01 |
| B17-C02 | Leer tablas, gráficos e indicadores bajo tiempo | Extraer conclusiones y declarar lo que no se puede afirmar | B17-C01, B14-C02 | nueva | — |
| B17-C03 | Estimación con datos incompletos | Estimar en voz alta y verificar orden de magnitud | B17-C01 | nueva | — |
| B17-C04 | Causa raíz | Distinguir síntoma, causa y evidencia | B17-C01 | mantener | B16-C02 |
| B17-C05 | Alternativas | Generar opciones realmente distintas | B17-C04 | mantener | B16-C03 |
| B17-C06 | Restricciones | Separar límites duros y negociables | B17-C05 | mantener | B16-C04 |
| B17-C07 | Priorización | Ordenar una cartera de opciones por criterios | B17-C06 | ampliar | B16-C05 |
| B17-C08 | Riesgos | Identificar, valorar y responder riesgos | B17-C05 | mantener | B16-C06 |
| B17-C09 | Decisión en un caso | Elegir bajo incertidumbre con sensibilidad | B17-C07, B17-C08 | ampliar | B16-C07 |
| B17-C10 | Implementación | Secuenciar con responsables y reversión | B17-C09 | mantener | B16-C08 |
| B17-C11 | Validación | Comparar contra un contrafactual | B17-C10 | mantener | B16-C09 |
| B17-C12 | Urgencias y seguridad de las personas * | Actuar por protocolo y priorizar la vida | B17-C09 | nueva | — |
| B17-C13 | Lecciones | Convertir el caso en aprendizaje y defenderlo ante un caso nuevo | B17-C11 | ampliar | B16-C10 |

## Etapa 5 · Contextos y derechos

### B18 — Empleo público en Chile: el concurso

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B18-C01 | Institucionalidad | Marcos, calidades jurídicas y control | B01-C01 | mantener | B17-C01 |
| B18-C02 | Empleos Públicos | Usar el portal y armar la postulación | B18-C01 | ampliar | B17-C02 |
| B18-C03 | Bases concursales | Leer bases como reglas del concurso | B18-C02 | ampliar | B17-C03 |
| B18-C04 | Admisibilidad | Verificar requisitos e inhabilidades de ingreso | B18-C03 | mantener | B17-C04 |
| B18-C05 | Evaluación curricular | Calcular puntaje por factores | B18-C04 | mantener | B17-C05 |
| B18-C06 | Prueba técnica | Reglas de la etapa y preparación | B18-C05, B14-C03 | mantener | B17-C06 |
| B18-C07 | Entrevista por competencias | Particularidades de la entrevista de concurso | B18-C06, B08-C01 | mantener | B17-C07 |
| B18-C08 | Comisión | Integración, quórum, nómina y desierto | B18-C07 | ampliar | B17-C08 |
| B18-C09 | Probidad | Conflictos de interés y abstención | B18-C01, B02-C11 | mantener | B17-C09 |
| B18-C10 | Seguimiento y reclamos del concurso | Dueña de las vías de impugnación | B18-C08 | ampliar | B17-C10 |
| B18-C11 | Preferencia y ajustes por discapacidad en concursos | Solicitar y aplicar selección preferente | B18-C08 | nueva | — |
| B18-C12 | Carrera funcionaria: concursos internos, promoción y contrata | Distinguir ascenso, encasillamiento y concurso interno | B18-C08 | nueva | — |
| B18-C13 | Prácticas, honorarios, reemplazos y llamados fuera de concurso * | Qué garantías aplican a cada vía | B18-C01 | nueva | — |

### B19 — Empleo público: regímenes especiales

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B19-C01 | Municipalidades | Aplicar el estatuto municipal a un concurso | B18-C08 | nueva | — |
| B19-C02 | Atención primaria de salud municipal | Categorías y comisión de la Ley 19.378 | B19-C01 | nueva | — |
| B19-C03 | Profesionales de los Servicios de Salud | Etapas de carrera de la Ley 19.664 | B18-C08 | nueva | — |
| B19-C04 | Docentes del sector público | Ingreso bajo el Estatuto Docente | B19-C01 | nueva | — |
| B19-C05 | Asistentes de la educación | Reglas propias de la Ley 21.109 | B19-C04 | nueva | — |
| B19-C06 | Universidades estatales * | Concursos académicos y de colaboración | B18-C08 | nueva | — |
| B19-C07 | Fuerzas Armadas, de Orden y Gendarmería * | Admisiones con requisitos propios | B18-C01, B13-C11 | nueva | — |

### B20 — Sector privado y tipos de organización

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B20-C01 | Investigación de empresa | Reunir hechos verificables antes de postular | B07-C02 | mantener | B18-C01 |
| B20-C02 | Modelo de negocio | Entender ingresos, costos y dónde aporta el cargo | B20-C01 | mantener | B18-C02 |
| B20-C03 | Cultura desde fuera | Observar señales sin dar por cierto el discurso | B20-C01, B02-C05 | mantener | B18-C03 |
| B20-C04 | Reclutador | Conducir la relación y el consentimiento de envío | B01-C02 | mantener | B18-C04 |
| B20-C05 | Jefatura técnica | Conversar con quien dirige el trabajo | B20-C04 | mantener | B18-C05 |
| B20-C06 | Prueba de trabajo en el sector privado | Acordar alcance, pago y plazo antes de hacerla | B14-C01 | mantener | B18-C06 |
| B20-C07 | Referencias en el proceso privado | Cuándo se piden, autorización y lado de quien consulta | B06-C10 | ampliar | B18-C07 |
| B20-C08 | Postular a pymes y empresas familiares * | Aclarar rol, decisor y formalidad | B20-C01 | nueva | — |
| B20-C09 | Fundaciones, cooperativas y entidades sin fines de lucro * | Investigar financiamiento y gobernanza | B20-C02 | nueva | — |
| B20-C10 | Selección masiva y de temporada | Diseñar y enfrentar procesos rápidos de volumen | B01-C09, B13-C15 | nueva | — |
| B20-C11 | Oferta en el sector privado | Recorrido interno de una oferta y condiciones que la retienen | B20-C07, B01-C15 | ampliar | B18-C08 |
| B20-C12 | Negociación salarial en el sector privado | Restricciones de banda y de quién decide en la empresa | B20-C11 | ampliar | B18-C09 |
| B20-C13 | Onboarding | Diseño de la acogida por la organización y retorno a la selección | B20-C11 | ampliar | B18-C10 |

### B21 — Contratos y trabajo no estándar

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B21-C01 | Tipos de contrato y jornada antes de firmar | Comparar indefinido, plazo, obra, parcial y honorarios | B01-C15 | nueva | — |
| B21-C02 | Servicios transitorios y subcontratación | Identificar quién contrata, dirige y responde | B21-C01, B01-C02 | nueva | — |
| B21-C03 | Trabajo en plataformas digitales (Ley 21.431) | Distinguir modalidades y calcular ingreso neto | B21-C01 | nueva | — |
| B21-C04 | Reputación algorítmica y desactivación | Registrar evidencia e impugnar | B21-C03 | nueva | — |

### B22 — Derechos, ética e integridad

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B22-C01 | Marco antidiscriminación | Normas vigentes y sus límites | B01-C14 | mantener | B19-C01 |
| B22-C02 | Datos personales | Finalidad, plazo y derechos del titular | B01-C14 | mantener | B19-C02 |
| B22-C03 | Preguntas improcedentes | Reconocer y responder | B22-C01 | mantener | B19-C03 |
| B22-C04 | Veracidad del currículum | Distinguir resumir de inventar | B06-C02 | mantener | B19-C04 |
| B22-C05 | Confidencialidad | Deberes sobre información de empleadores | B05-C09 | mantener | B19-C05 |
| B22-C06 | Referencias y verificaciones | Alcance legal, pertinencia y corrección de datos | B22-C02, B20-C07 | ampliar | B19-C06 |
| B22-C07 | Consultas obligatorias a registros e inhabilidades | Cuándo debe consultarse y con qué efecto | B22-C06 | nueva | — |
| B22-C08 | Exámenes de salud y condiciones previas al ingreso | Qué puede pedirse, quién paga y qué pasa si falla | B22-C02, B13-C11 | nueva | — |
| B22-C09 | Propiedad de las tareas | Acordar uso de entregables | B20-C06 | mantener | B19-C07 |
| B22-C10 | Uso de IA al postular | Declarar apoyo, seguir reglas y poder defender | B14-C09 | mantener | B19-C08 |
| B22-C11 | Quién paga el reclutamiento: cobros y deudas condicionadas | Identificar cobros encubiertos y alternativas | B01-C02, B07-C11 | nueva | — |
| B22-C12 | Acoso y violencia durante la selección | Reconocer, registrar y elegir canal antes de ser contratado | B22-C01 | nueva | — |
| B22-C13 | Canales de reclamo | Dueña de vías y plazos fuera del concurso público | B22-C01, B22-C02 | ampliar | B19-C09 |
| B22-C14 | Dilemas éticos | Integrar las normas anteriores en casos con respuestas defendibles distintas | B22-C13, B02-C11 | ampliar | B19-C10 |

### B23 — Inclusión y trayectorias diversas

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B23-C01 | Inclusión laboral por cuota: Ley 21.015 y reforma | Obligación, cálculo y vías de cumplimiento | B22-C01 | nueva | — |
| B23-C02 | Edad en la selección, de jóvenes a mayores | Reemplazar estereotipos de edad por evidencia | B22-C01, B02-C08 | nueva | — |
| B23-C03 | Identidad de género, orientación sexual y pueblos originarios * | Trato, datos y filtros indebidos | B22-C01, B22-C02 | nueva | — |
| B23-C04 | Adolescentes y primer ingreso protegido * | Qué puede ofrecerse y exigirse a menores de 18 | B21-C01 | nueva | — |

## Etapa 6 · Decidir, ingresar y evolucionar

### B24 — Remuneración y negociación

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B24-C01 | Componentes de la compensación | Distinguir fijo, variable y beneficios | B01-C15 | mantener | B24-C01 |
| B24-C02 | Bruto y líquido | Estimar con reglas vigentes citadas | B24-C01 | mantener | B24-C02 |
| B24-C03 | Comisiones, turnos, faena y propinas * | Escenarios de ingreso variable | B24-C02 | nueva | — |
| B24-C04 | Beneficios de cuidado y cambios normativos * | Valorar sala cuna y jornada verificando vigencia | B24-C01 | nueva | — |
| B24-C05 | Investigación de rangos | Triangular fuentes fechadas | B24-C01, B20-C01 | mantener | B24-C03 |
| B24-C06 | Pretensión de renta e historial salarial | Responder o preguntar sin anclar en el sueldo previo | B24-C05 | nueva | — |
| B24-C07 | Brecha salarial y bandas * | Construir bandas y revisar ofertas desde el empleador | B24-C05 | nueva | — |
| B24-C08 | Piso, objetivo y alternativa | Fijar límites separando dinero y condiciones | B24-C05 | ampliar | B24-C04 |
| B24-C09 | Preguntar y anclar | Abrir la conversación con un rango justificado | B24-C08 | mantener | B24-C05 |
| B24-C10 | Concesiones | Intercambiar según prioridades | B24-C09 | mantener | B24-C06 |
| B24-C11 | Oferta por escrito | Cotejar lo hablado y lo escrito | B24-C10, B21-C01 | mantener | B24-C07 |
| B24-C12 | Contraofertas | Evaluar la contraoferta del empleador actual y la propia | B24-C11 | mantener | B24-C08 |
| B24-C13 | Declinar | Cerrar una negativa sin dañar la relación | B24-C11 | mantener | B24-C09 |
| B24-C14 | Pedir revisión salarial en el empleo actual * | Preparar el caso interno y la respuesta negativa | B24-C08, B05-C07 | nueva | — |
| B24-C15 | Fijar tarifa como independiente * | Calcular mínimo con costos y tiempos sin encargo | B24-C02, B05-C12 | nueva | — |
| B24-C16 | Simulación de negociación | Ensayar concesiones con fichas privadas | B24-C12, B24-C13 | mantener | B24-C10 |

### B25 — Incorporación y primeros 90 días

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B25-C01 | Antes del primer día | Preparar documentos, logística y dudas | B01-C15 | mantener | B25-C01 |
| B25-C02 | Expectativas con la jefatura | Acordar resultados y frecuencia de revisión | B25-C01 | mantener | B25-C02 |
| B25-C03 | Inducción de seguridad y derecho a saber * | Exigir información de riesgos antes de operar | B25-C01 | nueva | — |
| B25-C04 | Mapa de personas y sistemas | Entender dependencias antes de proponer | B25-C02 | mantener | B25-C03 |
| B25-C05 | Aprender el dominio | Construir glosario, preguntas y decisiones | B25-C04 | mantener | B25-C04 |
| B25-C06 | Pedir ayuda | Plantear dudas con contexto e intentos | B25-C05 | ampliar | B25-C06 |
| B25-C07 | Primeras contribuciones | Elegir mejoras pequeñas y reversibles | B25-C05 | mantener | B25-C05 |
| B25-C08 | Retroalimentación siendo nuevo | Solicitarla y convertirla en acciones | B25-C02, B10-C14 | mantener | B25-C07 |
| B25-C09 | Errores tempranos | Informar, contener y aprender | B25-C07, B05-C04 | mantener | B25-C08 |
| B25-C10 | Incorporarse con ajustes: discapacidad, neurodivergencia o cuidado | Acordar apoyos con seguimiento | B25-C02, B12-C10 | nueva | — |
| B25-C11 | Ingresar a turnos, terreno o puesto operativo * | Adaptar el plan a relevos y supervisión directa | B25-C02, B10-C12 | nueva | — |
| B25-C12 | Señales de desajuste | Distinguir adaptación de problema estructural | B25-C08 | mantener | B25-C09 |
| B25-C13 | Revisión de 90 días | Presentar evidencia y siguiente plan | B25-C12 | mantener | B25-C10 |
| B25-C14 | Salir bien: renuncia, entrega y finiquito * | Salida voluntaria sin perder derechos | B21-C01, B10-C12 | nueva | — |

### B26 — Transiciones de carrera

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B26-C01 | Primer empleo | Mostrar evidencia sin historial | B05-C10, B06-C01 | mantener | B26-C01 |
| B26-C02 | Práctica profesional y de liceo técnico * | Postular, acordar objetivos y evaluar | B26-C01 | nueva | — |
| B26-C03 | Estudiar y trabajar * | Negociar horarios y presentar disponibilidad | B26-C01 | nueva | — |
| B26-C04 | Programas de capacitación y reconversión no tecnológica * | Elegir programa con evidencia de colocación | B07-C07, B05-C11 | nueva | — |
| B26-C05 | Cambio de área | Traducir competencias transferibles | B03-C10, B05-C10 | mantener | B26-C02 |
| B26-C06 | Reconversión tecnológica | Construir una pieza técnica verificable para el nuevo rol | B26-C05, B14-C09 | mantener | B26-C04 |
| B26-C07 | Pausas laborales | Explicar una pausa, incluida cuidado o salud, sin datos de más | B09-C01, B22-C03 | ampliar | B26-C03 |
| B26-C08 | Trayectoria senior | Seleccionar evidencia pertinente al nivel | B05-C10 | mantener | B26-C05 |
| B26-C09 | Trabajo independiente | Presentar encargos y resultados | B21-C01, B05-C12 | mantener | B26-C06 |
| B26-C10 | Retorno tras un despido | Narrar hechos y revisar documentos | B05-C04, B25-C14 | mantener | B26-C07 |
| B26-C11 | Búsqueda prolongada y sin ingresos * | Rehacer estrategia con presupuesto, apoyo y trabajo puente | B07-C12, B07-C07 | nueva | — |
| B26-C12 | Promoción interna | Demostrar preparación para otro nivel | B03-C11, B25-C13 | mantener | B26-C08 |
| B26-C13 | Trabajo internacional | Verificar requisitos y condiciones oficiales | B07-C02, B24-C02 | mantener | B26-C09 |
| B26-C14 | Personas extranjeras en Chile: habilitación y títulos | Permiso, reconocimiento de estudios y trato desde ambas sillas | B05-C11, B22-C01 | nueva | — |
| B26-C15 | Postular con discapacidad | Decidir qué contar, pedir ajustes y usar la cuota | B12-C10, B23-C01 | nueva | — |
| B26-C16 | Reinserción tras una condena * | Antecedentes, relato proporcional y pertinencia | B22-C06 | nueva | — |
| B26-C17 | Trabajar cerca de la jubilación o después * | Comparar modalidades y efectos previsionales | B23-C02, B24-C02 | nueva | — |
| B26-C18 | Plan de evolución | Revisión trimestral de metas y evidencia | B04-C09, B25-C13 | ampliar | B26-C10 |

### B27 — Liderazgo y conflictos

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B27-C01 | Liderazgo | Conductas de liderazgo observables | B11-C10 | mantener | B20-C01 |
| B27-C02 | Delegación | Transferir resultados, autoridad y control | B27-C01 | mantener | B20-C02 |
| B27-C03 | Priorización del trabajo de un equipo | Una sola cola y reglas de orden acordadas | B27-C02 | mantener | B20-C06 |
| B27-C04 | Negociación en el trabajo | Acordar recursos y plazos entre áreas, no sueldos | B11-C07, B27-C01 | ampliar | B20-C03 |
| B27-C05 | Desacuerdos | Discrepar y cerrar sin romper la relación | B27-C04, B05-C05 | mantener | B20-C04 |
| B27-C06 | Mediar un conflicto entre terceros * | Facilitar sin decidir por las partes | B27-C05 | nueva | — |
| B27-C07 | Escalamiento | Cuándo y cómo subir un problema | B27-C03 | mantener | B20-C05 |
| B27-C08 | Feedback y bajo desempeño | Gestionar desempeño con plan y plazos | B10-C14, B02-C02 | ampliar | B20-C07 |
| B27-C09 | Cambio organizacional | Conducir un cambio leyendo la resistencia | B27-C01 | mantener | B20-C08 |
| B27-C10 | Decisiones difíciles | Decidir con costos para alguien | B27-C07, B02-C11 | mantener | B20-C09 |
| B27-C11 | Responsabilidad | Responder por lo decidido y reparar | B27-C10 | mantener | B20-C10 |

## Etapa 7 · Diseñar y conducir la selección

### B28 — Atracción y gestión del reclutamiento

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B28-C01 | Solicitud de contratación y acuerdo con la jefatura | Decidir si abrir la vacante, con presupuesto y criterios | B01-C03, B27-C03 | nueva | — |
| B28-C02 | El aviso y la propuesta de empleo | Redactar aviso claro, accesible y no discriminatorio | B28-C01, B01-C06, B22-C01 | nueva | — |
| B28-C03 | Búsqueda activa de candidaturas | Operadores, registro de origen y contacto respetuoso | B01-C06, B22-C02 | nueva | — |
| B28-C04 | Experiencia de las candidaturas y rechazo | Diseñar hitos y mensajes y medir abandono | B28-C02, B01-C11 | nueva | — |
| B28-C05 | Selección interna, movilidad y sucesión | Concurso interno, confidencialidad y devolución a quien no queda | B28-C01, B27-C08 | nueva | — |
| B28-C06 | Base de talentos y recontratación | Consentimiento, vigencia, reevaluación y borrado | B22-C02, B28-C03 | nueva | — |
| B28-C07 | Encargar una búsqueda a terceros * | Contratar consultora u OMIL con criterios y garantías | B28-C01, B22-C11 | nueva | — |
| B28-C08 | Medir reclutamiento y calidad de contratación | Plazo, costo, fuente y calidad con sus trampas | B28-C04, B02-C02 | nueva | — |

### B29 — Diseño de selección

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B29-C01 | Análisis de cargo para diseñar la selección | Del análisis a especificaciones de evaluación | B01-C03, B28-C01 | mantener | B22-C01 |
| B29-C02 | Matriz de competencias | Asignar competencias a etapas | B29-C01, B03-C12 | mantener | B22-C02 |
| B29-C03 | Preselección a escala y preguntas excluyentes | Filtros verificables y revisión de falsos negativos | B29-C02, B01-C07 | nueva | — |
| B29-C04 | Elegir y combinar métodos | Batería según validez, costo, impacto y reacción | B29-C02, B13-C04 | nueva | — |
| B29-C05 | Banco de preguntas | Redactar y probar preguntas | B29-C02, B08-C01 | mantener | B22-C03 |
| B29-C06 | Anclajes conductuales | Calibrar anclas para un proceso concreto | B29-C05, B13-C13 | mantener | B22-C04 |
| B29-C07 | Prueba de trabajo: diseñarla | Construir y pilotar la muestra de trabajo | B29-C02, B14-C01 | mantener | B22-C07 |
| B29-C08 | Puntos de corte, ponderación y empates | Fijar la integración antes de ver resultados | B29-C04, B29-C06 | nueva | — |
| B29-C09 | Ajustes razonables desde el diseño | Ofrecer, tramitar y registrar en cada etapa | B29-C04, B12-C10 | nueva | — |
| B29-C10 | Entrevistadores | Habilitar y seguir a quien puntúa | B29-C06, B02-C08 | mantener | B22-C05 |
| B29-C11 | Consistencia | Medir acuerdo entre evaluadores con proporción | B29-C10, B13-C03 | ampliar | B22-C06 |
| B29-C12 | Decidir en comité: desacuerdo y recomendados | Regla previa y conflictos declarados | B29-C08, B29-C11 | nueva | — |
| B29-C13 | Equidad | Analizar impacto adverso y reducir barreras | B29-C08 | mantener | B22-C08 |
| B29-C14 | Registro de decisiones | Dejar un acta reconstruible | B29-C12 | mantener | B22-C09 |
| B29-C15 | Validar con pocos casos | Sostener un proceso sin muestra grande | B29-C14, B13-C04 | nueva | — |
| B29-C16 | Auditoría | Muestrear trazabilidad y priorizar hallazgos | B29-C13, B29-C14 | mantener | B22-C10 |

### B30 — IA y selección

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B30-C01 | IA como apoyo | Decidir qué tareas delegar | B22-C10 | mantener | B21-C01 |
| B30-C02 | Prompts | Redactar y probar instrucciones | B30-C01 | mantener | B21-C02 |
| B30-C03 | Verificación | Procedimiento para comprobar una salida | B30-C02 | ampliar | B21-C03 |
| B30-C04 | Alucinaciones | Por qué ocurren, tipos y dónde son más probables | B30-C03 | ampliar | B21-C04 |
| B30-C05 | Privacidad al usar IA | Minimizar los datos enviados | B30-C01, B22-C02 | mantener | B21-C05 |
| B30-C06 | Sesgos de la IA | Probar diferencias por grupo | B30-C01, B29-C13 | mantener | B21-C06 |
| B30-C07 | Transparencia | Informar y explicar decisiones asistidas | B30-C06 | ampliar | B21-C07 |
| B30-C08 | Simulación con IA | Conducir un ensayo de entrevista con un asistente | B30-C02, B30-C05 | ampliar | B21-C08 |
| B30-C09 | Evaluación pedagógica | Comprobar si se aprendió sin la asistencia | B30-C08 | ampliar | B21-C09 |
| B30-C10 | Control humano | Revisión que pueda cambiar el resultado | B30-C06, B29-C14 | mantener | B21-C10 |
| B30-C11 | Postular ante filtros y entrevistadores automáticos | Saber qué se puntúa y pedir alternativa humana | B30-C07, B12-C06 | nueva | — |
| B30-C12 | Evaluar a un proveedor de herramientas de selección | Preguntas de validez, datos, auditoría y salida | B30-C10, B13-C04 | nueva | — |
| B30-C13 | Candidaturas sintéticas y suplantación | Verificación proporcional e igual para todos | B30-C10, B29-C16 | nueva | — |
| B30-C14 | Agentes que postulan y avalancha de candidaturas * | Límites a la automatización en ambos lados | B30-C10, B29-C03 | nueva | — |

### B31 — Organizaciones pequeñas y ciclo posterior a la contratación

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B31-C01 | Contratar a la primera persona * | Modalidad, costo total y obligaciones | B28-C01, B21-C01 | nueva | — |
| B31-C02 | Proceso mínimo defendible sin área de personas | Aviso, filtro, entrevista y prueba en pocas horas | B29-C04, B28-C02 | nueva | — |
| B31-C03 | Familia, conocidos y referidos en la pyme * | Mismo criterio y vínculos declarados | B31-C02 | nueva | — |
| B31-C04 | Cierre del período inicial: decidir continuidad * | Decisión con evidencia sobre quien ingresó | B29-C14, B20-C13, B25-C13 | nueva | — |
| B31-C05 | Corregir una contratación fallida * | Separar falla de inducción, cargo o selección | B31-C04, B27-C08 | nueva | — |
| B31-C06 | Retención y entrevista de salida * | Obtener causas y devolverlas al diseño | B20-C13, B28-C08 | nueva | — |
| B31-C07 | Desvinculación digna y reducción de personal * | Comunicar y apoyar dentro de la ley | B27-C11, B25-C14 | nueva | — |

## Etapa 8 · Integrar y mejorar

### B32 — Simulación y mejora

| Nuevo | Título | Aporte propio | Depende | Acción | Origen |
|---|---|---|---|---|---|
| B32-C01 | Diagnóstico | Medir el punto de partida | B11-C14, B09-C01 | mantener | B23-C01 |
| B32-C02 | Simulación breve | Hoja común de roles, reloj y devolución | B32-C01 | mantener | B23-C02 |
| B32-C03 | Simulación conductual | Ensayar una entrevista conductual completa | B32-C02, B09-C09 | ampliar | B23-C03 |
| B32-C04 | Simulación de repreguntas | Aislar y entrenar el sondeo en ambos roles | B32-C03, B10-C13 | ampliar | B23-C06 |
| B32-C05 | Simulación técnica | Ensayar resolución en voz alta | B32-C02, B14-C12 | mantener | B23-C04 |
| B32-C06 | Simulación pública | Ensayar etapas, puntajes y acta de concurso | B32-C02, B18-C08 | mantener | B23-C05 |
| B32-C07 | Simulación de panel | Practicar panel y calibrar puntajes | B32-C03, B29-C11 | mantener | B23-C07 |
| B32-C08 | Simulación de ejercicios grupales y de bandeja | Practicar conductas en ejercicios situacionales | B32-C02, B13-C15, B13-C16 | nueva | — |
| B32-C09 | Simulación de atención y oficio | Demostración presencial con seguridad | B32-C02, B13-C17, B14-C11 | nueva | — |
| B32-C10 | Simulación remota | Ensayo evaluado en condiciones remotas | B32-C02, B12-C06 | mover | B12-C10 |
| B32-C11 | Autoevaluación | Contrastar juicio propio con observadores | B32-C03 | mantener | B23-C08 |
| B32-C12 | Plan de mejora | Convertir resultados en práctica programada | B32-C11 | ampliar | B23-C09 |
| B32-C13 | Proyecto final | Recorrer un proceso ficticio completo desde ambos lados | B32-C12, B29-C16, B24-C16 | ampliar | B23-C10 |

## Clases actuales

No hay lista de retiradas: las 263 clases actuales se conservan, cada una como clase propia. Las fusiones propuestas por las auditorías quedan descartadas por decisión del dueño y reemplazadas por enfoques diferenciados.

## Solapes que se conservan y cómo se separan

| Grupo | Separación acordada |
|---|---|
| Validez y fiabilidad: introducción, psicología e instrumentos | B01 concepto sin cálculo; B02 argumento y fuentes de error; B13 cálculo e instrumentos |
| STAR y variantes (STAR-L, CAR, PAR, SOAR, SAR, BEI, CIT, 5W2H) | Cada una declara cuándo cambia algo; no hay evidencia que las distinga como métodos validados y debe decirse |
| Respuestas de 30, 60 y 90 segundos | Titular; episodio completo; decisión con alternativa |
| Logros y errores (autoconocimiento, experiencias, CV, respuesta) | Descubrir; documentar el caso; redactar; contar |
| Portafolio (dos clases) | Curar evidencia; publicarla para un lector |
| Repreguntas (cuatro clases) | Formular; entender y responder; ensayar; escuchar |
| Referencias (tres clases) | Elegir referentes; consulta en el proceso privado; alcance legal |
| Oferta, negociación e incorporación (B01, sector privado, remuneración) | Panorama; particularidades de la empresa; técnica general |
| Incorporación: organización, persona y cierre inicial | Diseñar la acogida; vivirla; decidir continuidad |
| Aviso: fuentes (B01) y redacción (atracción) | La sección sobre el aviso de la clase de fuentes se reduce a un enlace |

## Riesgos

1. **Redundancia heredada.** Al no fusionar, los solapes que señalaron las auditorías siguen siendo el principal riesgo frente a la exigencia de clases distintas. Cada clase de la tabla anterior necesita una edición que quite lo repetido y enlace a la dueña.
2. **«Mantener» no significa sin defectos.** Pendientes transversales: caso de decisión adivinable, entrada genérica de artículos del Código del Trabajo, atribuciones no contrastadas, texto legal copiado entre clases y diagramas actuales por revisar.
3. **Volumen y piso de palabras.** El estándar de 3.000 palabras mínimas aplicado a las clases nuevas y a las de tema pequeño favorece el relleno. Conviene que el dueño lo revise.
4. **Fuentes.** La marca de fuente pendiente solo señala lo que no tiene fuente localizada. Las demás clases nuevas tienen referencias que los informes vieron en parte solo en buscador: hay que abrirlas antes de redactar.
5. **Normativa cambiante o no verificada.** Ley 21.015 y su reforma, sala cuna, Reglamento de IA de la UE, jornada, estatutos sectoriales y Ley Karin requieren revisión humana con fecha.
6. **Solapes no comprobados.** Se juzgaron por títulos e informes, no leyendo las 263 clases. Antes de redactar, leer la clase vecina completa.
7. **Renumeración.** Casi todos los identificadores cambian: afecta archivos, enlaces, SVG, `CURRICULUM.md`, `tools/` y `15-tests/test_simulator.py`, que espera 263 filas. Hace falta una tabla de equivalencias (el campo `origen` la contiene) y una migración en dos pasos para no sobrescribir archivos.
8. **Alcance.** Liderazgo, gestión posterior a la contratación y regímenes sectoriales amplían el curso más allá de la selección.

## Orden sugerido de ejecución

1. Renumerar las 263 clases actuales y dejar pruebas en verde.
2. Corregir los defectos transversales y aplicar las clases por ampliar.
3. Redactar las nuevas por bloque, solo con fuente leída.

## Dudas para el dueño

- ¿Se confirma el mínimo de 3.000 palabras también para las clases nuevas breves?
- ¿Entran los regímenes especiales y las familias ocupacionales, que requieren revisión sectorial?
- ¿El proyecto final sigue contando como clase?
