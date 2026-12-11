# B14 — Evaluaciones técnicas

**Etapa 4 · Demostrar en evaluaciones** · 15 clases, de lo básico a lo avanzado.

<!-- navegación -->
[▶️ Empezar: B14-C01](B14-C01.md) · [📋 Índice de clases](#índice-de-clases) · [🗺️ Malla](../README.md) · [🏠 Portada](../../README.md) · [⬇️ Bloque en PDF](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/releases/latest/download/B14.pdf)

<!-- guía: inicio -->

## De qué trata este bloque

Una prueba técnica es una porción de trabajo hecha en condiciones que no elegiste: un encargo escrito con prisa, un reloj, datos con defectos y alguien que revisará sin que estés al lado. Muchas entregas no fallan por falta de conocimiento, sino porque resuelven un problema distinto del pedido, se quedan sin tiempo antes de verificar, dan por cierto algo que nadie dijo o no se pueden ejecutar en otra máquina. Este bloque ataca esos puntos uno por uno.

Además de la entrega, el bloque trata las condiciones en que se rinde: los encargos para resolver en casa, las pruebas breves con reloj y las reglas sobre herramientas, incluida la asistencia de inteligencia artificial.

Está pensado para quien postula y debe rendir una evaluación, sea de programación, de oficina, comercial o de oficio, y para quien selecciona y necesita diseñarla de modo que mida una conducta del cargo, y no la capacidad de adivinar intenciones o de disponer de más horas libres. Las dos miradas aparecen a lo largo de las clases porque el mismo método sirve para escribir un enunciado y para leerlo.

Al terminarlo cambia sobre todo tu manera de entregar. En lugar de enviar un archivo y esperar que se entienda, sabrás acompañarlo de lo que supusiste, lo que comprobaste, lo que quedó fuera y lo que haría cambiar tu respuesta. También sabrás sostenerlo en una conversación y convertir el resultado, con oferta o sin ella, en una práctica concreta.

Dentro de la etapa 4, dedicada a demostrar lo que sabes, el bloque viene después de las [evaluaciones psicolaborales (B13)](../B13/README.md) y se ocupa de las tareas con producto observable. Algunas ideas se apoyan en lo visto mucho antes, como que un requisito debe ser razonable y comprobable ([B01-C04](../B01/B01-C04.md)). Lo que sigue es [B15](../B15/README.md), dedicado a las entrevistas de tecnología, donde el razonamiento ya no viaja en un archivo sino que se expone en una conversación.

## Mapa del bloque

![Diagrama del recorrido de una evaluación técnica. La franja superior muestra cinco formatos y condiciones: pruebas sin material (C03), muestras de trabajo de oficina (C10), prueba presencial de oficio (C11), encargos para casa y pruebas breves (C13) y herramientas autorizadas e inteligencia artificial (C14). En el centro, la línea de entrega va de leer el enunciado (C01) a administrar el tiempo (C02), declarar supuestos (C04) y diseñar (C05). Debajo, cuatro controles sostienen la entrega: pruebas (C06), calidad de datos (C07), documentación (C08) y reproducibilidad (C09). La salida es la defensa oral (C12) y la mejora (C15), desde la cual una flecha regresa a C01.](img/mapa.svg)

**Cómo leer la figura.** La fila central es el orden en que ocurre una tarea que te llevas a casa: entender, repartir las horas, fijar lo que das por cierto y decidir qué construir. La fila de abajo reúne lo que convierte una solución en una entrega revisable. La franja superior no es un paso más: son otros formatos de evaluación, donde se aplica la misma disciplina con restricciones distintas. La flecha de regreso desde C15 indica que lo aprendido vuelve a la lectura del siguiente encargo.

## Qué sabrás hacer al terminar

- Convertir un enunciado en una lista de exigencias verificables y redactar consultas que aclaren sin pedir la solución.
- Presupuestar el tiempo con reserva, alcance mínimo y reglas de recorte decididas de antemano.
- Decidir, en una prueba con descuento por error, cuándo responder y cuándo omitir, calculando el umbral.
- Separar hechos, supuestos y decisiones, y mostrar cuánto cambia tu conclusión si un supuesto falla.
- Entregar una solución con pruebas, revisión de datos, README y verificación desde una copia limpia.
- Resolver una muestra de trabajo de oficina o una estación de oficio reconociendo qué puedes decidir tú y cuándo escalar o detenerte.
- Acotar un encargo para casa, fijar tu tope de horas y entregar un paquete que otra persona pueda abrir y comprobar, o resolver una prueba breve sin perder lo seguro por insistir en lo difícil.
- Averiguar qué herramientas permite una prueba, declarar la ayuda usada y demostrar qué decidiste tú.
- Defender tus decisiones distinguiendo lo verificado, lo supuesto y lo desconocido.
- Revisar tu entrega con una rúbrica y transformar una brecha en un ejercicio con criterio de logro.

## Ideas que atraviesan el bloque

**Lo implícito es el principal riesgo.** El enunciado calla cosas y tú las completas sin notarlo. Por eso reaparecen la matriz de exigencias, el registro de supuestos y la sección de límites del README: son tres formas de hacer visible lo que de otro modo quedaría en tu cabeza. La tensión está en la proporción: listar todo es imposible y llena la entrega de ruido, así que se declara con detalle lo que puede mover la conclusión.

**Completo y acotado antes que ambicioso y roto.** El tiempo obliga a mostrar qué consideras indispensable. El alcance mínimo y la rebanada completa (un camino delgado desde la entrada hasta la salida) dan algo que funciona temprano. Compite con las ganas de impresionar con estructura que nadie pidió.

**Correcto no es lo mismo que adecuado.** Las pruebas dicen si el código hace lo que declaraste; la revisión de datos pregunta si lo que entra sirve; la reproducibilidad, si otra persona puede levantar el conjunto. Pasar una de las tres no dice nada de las otras.

**La evidencia pesa más que la afirmación.** Un caso de prueba con resultado esperado, una conciliación de filas, un control cruzado de una cifra o una lista de inspección permiten que alguien juzgue sin confiar en tu palabra.

**La prueba también es un instrumento.** Quien selecciona fija duración, regla de puntaje, entorno y pauta, y esas decisiones cambian lo que se observa. Conviene escribirlas antes de revisar y aplicarlas igual a todas las personas.

## Recorrido

### Tramo 1 · Antes de producir (C01 a C03)

Leer, presupuestar y, cuando no hay material, preparar la memoria y la regla de respuesta. **Pregunta de control:** ¿puedes decir en una frase qué decisión debe permitir tu entrega y cuál es la versión mínima que enviarías si el tiempo se corta?

### Tramo 2 · Decidir qué construir (C04 y C05)

Se declara lo que no está dicho y se elige la estructura más simple que cumple. **Pregunta de control:** si el supuesto más incierto resulta falso, ¿qué pieza cambias y cuál queda igual?

### Tramo 3 · Volver revisable la solución (C06 a C09)

Comprobaciones, datos, documentos y entorno. **Pregunta de control:** ¿podría alguien que no te conoce ejecutar tu carpeta, obtener la misma cifra y saber hasta dónde confiar en ella?

### Tramo 4 · Otros formatos y condiciones (C10, C11, C13 y C14)

La bandeja, la cotización, la planilla, la estación de trabajo, el encargo para casa y la consigna sobre herramientas. **Pregunta de control:** ¿sabes qué decisión excede tu atribución o tu habilitación y qué dirías exactamente en ese momento?

### Tramo 5 · Sostener y mejorar (C12 y C15)

La conversación posterior y el cierre integrador. **Pregunta de control:** ¿qué brecha observable vas a trabajar y en qué tarea distinta comprobarás que cambió?

## Clase por clase

### [B14-C01 · Lectura del enunciado](B14-C01.md)

El error más caro ocurre antes de empezar: resolver otra cosa. La clase distingue objetivo, entregable, restricción, criterio de evaluación y condición de uso, y separa la ambigüedad (dos lecturas razonables) del vacío (un dato que falta). Enseña a leer dos veces con intenciones distintas, a poner una exigencia por fila, a reconocer enunciados contradictorios y a preguntar sin pedir la respuesta. Aquí nace el caso ficticio de Reparto Alerce, donde Dani debe calcular entregas a tiempo por ruta y recomendar dónde intervenir. Tu producto es una ficha de lectura de una página; esa matriz es la materia prima para planificar las horas en C02.

### [B14-C02 · Gestión del tiempo](B14-C02.md)

¿Qué envías si no alcanza para todo? Para responderlo hay que distinguir tres relojes: el plazo, el tiempo de dedicación pedido y la duración que estimas. Se estima con rangos, se reserva primero la verificación, la redacción y el envío, y se arma una escalera de entregas con puntos de revisión y reglas de recorte fijadas en frío. En el ejemplo, Dani reparte 240 minutos antes de gastarlos. También se aborda cómo declarar con honestidad lo usado y cómo diseñar, desde la selección, una prueba de duración razonable. Sales con un presupuesto y, después, el registro real para compararlos.

### [B14-C03 · Pruebas de conocimiento sin material](B14-C03.md)

Sin apuntes ni buscador, saber dónde está la información no sirve. La primera mitad trata la preparación: delimitar el temario desde la convocatoria sin buscar preguntas reales, convertir lectura en preguntas de recuperación y espaciar los repasos según la fecha. La segunda trata la decisión ante cada ítem: si el error descuenta *p* puntos, responder conviene en promedio cuando tu probabilidad de acierto supera *p / (1 + p)*, y un puntaje de corte puede modificar la elección. Noor, persona ficticia, aplica ambas cosas a una prueba de bodega. Entregas una hoja de preparación con temario, preguntas, calendario y un ensayo.

### [B14-C04 · Supuestos](B14-C04.md)

Una frase como "8 de 10 pedidos llegaron a tiempo" descansa sobre muchas cosas que nadie comprobó. Aprendes a etiquetar hechos, supuestos, decisiones y preguntas abiertas, a buscarlos en datos, reglas, usuarios y entorno, y a priorizarlos por efecto e incertidumbre para saber si preguntar, declarar o detenerte. La prueba de sensibilidad muestra si la conclusión se sostiene al cambiar uno de ellos. El resultado es un registro con consecuencia, forma de verificación y condición de cambio, más un párrafo sobre el supuesto que carga el peso. El diseño de C05 debe permitir cambiarlo sin rehacer todo.

### [B14-C05 · Diseño de solución](B14-C05.md)

Diseñar es elegir piezas, responsabilidades y relaciones, y también lo que se deja fuera. El método parte de la salida que necesita quien decide y retrocede hasta los datos; luego se construye en sentido contrario, empezando por una rebanada completa en Python que después se amplía. Las alternativas se comparan con criterios explícitos para quedarse con la más simple que cumple, y se advierte contra el sobrediseño. Vale igual para una planilla o un procedimiento. Produces una página de diseño (y código si el cargo lo pide) cuyas piezas serán lo que pruebes en C06.

### [B14-C06 · Pruebas](B14-C06.md)

"Lo revisé mirando" es el punto de partida habitual. La alternativa es escribir, antes de ver la salida, una entrada, el resultado esperado y la razón de esperarlo. Se trabajan casos normales, de borde y de error con `unittest`, propiedades que deben cumplirse para muchas entradas, el problema del oráculo y lo que la cobertura no demuestra: ejecutar una línea no es comprobar un comportamiento. El ejemplo del recargo por devolución tardía muestra cómo una ambigüedad del enunciado se vuelve un caso. Terminas sabiendo decir qué verificaste y qué no.

### [B14-C07 · Calidad de datos](B14-C07.md)

El código puede ser correcto y la cifra, falsa. Antes de sumar conviene perfilar filas, vacíos, formatos y repetidos, y escribir reglas ligadas al uso. La clase diferencia validez de exactitud, explica que un valor raro no es necesariamente un error y que los vacíos significan cosas distintas, y exige conciliar: toda fila que entra debe aparecer aceptada, apartada o marcada. Gabi, en un ejemplo ficticio de ventas por sucursal, termina informando cuánto depende el total de sus decisiones. Esas exclusiones, con su motivo, pasan directamente a la documentación de C08.

### [B14-C08 · Documentación](B14-C08.md)

Mientras revisan tu trabajo no estás para explicarlo. Aquí se reparte cada cosa en su lugar: el README para ejecutar y orientarse, los comentarios para el porqué, los docstrings para el uso, un registro de decisiones para las opciones descartadas, y una declaración honesta de límites y de ayuda recibida. Los ejemplos comprobables con `doctest` y una revisión automática del README atrapan descuidos, aunque no reemplazan la lectura. Se muestra además cómo traducir una frase técnica para quien decide. El entregable es un documento breve y exacto, que C09 pondrá a prueba en un entorno limpio.

### [B14-C09 · Reproducibilidad](B14-C09.md)

Funciona en tu computador; falta saber si funciona en otro. La clase separa repetir (misma máquina), reproducir (mismos datos y código en un entorno preparado desde la entrega) y replicar (poner a prueba la conclusión con datos nuevos). Con Python y `uv` declaras versión, dependencias y archivo de bloqueo; identificas los datos, controlas el azar y el orden, y verificas desde una copia limpia. El Almacén Boreal, inventado, sirve para ver rutas relativas, codificación explícita y semillas. También se aplica a planillas. Entregas la carpeta y el registro de esa verificación.

### [B14-C10 · Muestras de trabajo administrativas y comerciales](B14-C10.md)

No toda prueba técnica se programa: puede ser ordenar una bandeja, cotizar, contestar un reclamo o cruzar listados que no cuadran. Se identifica destinatario, producto, restricciones y atribución; se prioriza con razones, se verifica cada cifra por un camino distinto y se escala lo que no te toca decidir. Incluye una sección práctica de Excel y automatización de tareas administrativas, con búsquedas, sumas condicionales, tablas dinámicas, Power Query y precauciones con macros. En el caso de la cooperativa ficticia Boldo, Ximena debe cotizar sin prometer existencias que aún no han llegado ni exceder el descuento autorizado. Desde la otra silla, como quien selecciona, diseñas una pauta que dos revisores puedan aplicar de forma parecida.

### [B14-C11 · Prueba práctica presencial de oficio](B14-C11.md)

Con herramientas que pueden dañar, importa el producto y también el camino. La preparación empieza preguntando qué se hará, con qué y quién supervisa; sigue con la inspección del puesto, la ejecución diciendo los controles, la detención ante un riesgo y el cierre seguro. Se distingue peligro de control, y habilitación de experiencia. Para seleccionar, se propone una estación con condiciones de término definidas antes y una pauta de conductas observables. La clase no enseña a ejecutar ningún oficio: produce una ficha de estación para una tarea ficticia de bajo riesgo.

### [B14-C12 · Defensa oral](B14-C12.md)

Explicar una entrega no es pelear por ella. Preparas una presentación en cinco bloques y una demostración que no dependa de la suerte, y practicas respuestas que van de la conclusión a la evidencia y de ahí a su alcance. Las preguntas pueden pedir justificación, un caso límite o un cambio de requisito; cada decisión se defiende nombrando la alternativa descartada y su costo. Quien evalúa aprende a repreguntar y puntuar con criterios iguales. Entregas un guion de una página, tres decisiones argumentadas y un ensayo grabado o con acta.

### [B14-C13 · Pruebas para resolver en casa](B14-C13.md)

Sin nadie mirando, una prueba anunciada como de tres horas puede ocupar un fin de semana. La clase separa el encargo asíncrono de la prueba cronometrada, enseña a leer las condiciones, a declarar qué harás y qué no, a fijar un tope con cortes decididos de antemano y a empaquetar una entrega que se abra sin tu ayuda. Para las pruebas breves propone tres pasadas y un margen propio. También conecta la defensa posterior con la [propiedad de las tareas](../B22/B22-C09.md): cuándo preguntar qué se hará con tu trabajo. Rosario y Joaquín, personajes ficticios, muestran ambos formatos, y quien selecciona recibe una lista para pedir una carga proporcionada.

### [B14-C14 · Con y sin asistencia de IA: herramientas autorizadas en una prueba](B14-C14.md)

La misma ayuda puede estar permitida en un proceso, requerir declaración en otro y estar prohibida en un tercero. Aprendes a clasificar cada uso según la consigna, a preguntar cuando calla, a rendir sin asistencia, a conducir un asistente autorizado sin entregarle el problema ni datos confidenciales y a verificar lo que decide el resultado. La declaración de uso responde qué se usó, para qué, cómo se comprobó y qué decidiste tú. No enseña a esquivar controles. Quien selecciona encuentra cómo escribir una consigna y una pauta coherentes con lo que quiere observar. El entregable pasa de clasificar usos a diseñar la misma prueba con y sin asistencia.

### [B14-C15 · Mejora](B14-C15.md)

El cierre del bloque convierte una entrega, aceptada o no, en el siguiente ejercicio. Haces una retrospectiva breve, usas una rúbrica citando evidencia, lees comentarios sin tomarlos como veredicto sobre ti, eliges una brecha y compruebas la transferencia en una tarea nueva, para no confundir mejora con memoria. También se revisa la prueba como instrumento: instrucciones, carga, criterios y resultados. El ejemplo integrador de una biblioteca ficticia recorre todo el ciclo, y tu portafolio final reúne enunciado, plan, supuestos, diseño, pruebas, datos, README, copia limpia, defensa y ficha de mejora.

## Cómo estudiarlo

- Sigue en orden C01, C02, C04 y C05: comparten el caso de Reparto Alerce y cada una usa lo producido antes.
- Si ya programas con pruebas y control de entorno, lee de C06 y C09 las secciones avanzadas y la práctica, y dedica el tiempo a C04, C07 y C08, que suelen decidir si la cifra se puede creer.
- Si tu cargo no es técnico en sentido informático, la ruta útil es C01, C02, C04, C07, C10 u C11 según el caso, C13, C14, C12 y C15. En C03 entra solo si te anunciaron una prueba sin material.
- C13 y C14 conviene leerlas antes de aceptar o rendir una prueba real: fijan las condiciones bajo las cuales aplicas todo lo demás.
- El entregable integrador es el portafolio de C15. Constrúyelo desde el principio guardando lo que produces en cada clase, siempre con datos inventados.
- Antes de usar cualquier ayuda en una prueba real, lee las condiciones del proceso sobre herramientas, autoría y confidencialidad.

## Límites

El bloque trabaja tareas pequeñas de selección. No cubre pruebas de rendimiento, seguridad o sistemas distribuidos, contenedores, imputación estadística ni arquitectura de sistemas grandes. No sustituye la capacitación de un oficio, el procedimiento del lugar ni la asesoría en prevención de riesgos, y C11 declara qué normativa chilena no se revisó en su texto completo. Las rúbricas, esquemas de priorización y estructuras de defensa son propuestas del curso, no instrumentos validados. Las obligaciones sobre datos personales, accesibilidad o propiedad de lo entregado dependen del país y la fecha: consulta el texto oficial vigente. Nada de esto asegura el resultado de un proceso.

<!-- fuentes: roth2005, standards2014, hausknecht2004, nuseibeh2000, wang1996, sandve2013, barr2015, kluger1996, b12n_tippins2006, b21a_nist_ai600 -->

<!-- guía: fin -->

## Índice de clases

| Clase | Tema |
|---|---|
| [B14-C01](B14-C01.md) | Lectura del enunciado |
| [B14-C02](B14-C02.md) | Gestión del tiempo |
| [B14-C03](B14-C03.md) | Pruebas de conocimiento sin material |
| [B14-C04](B14-C04.md) | Supuestos |
| [B14-C05](B14-C05.md) | Diseño de solución |
| [B14-C06](B14-C06.md) | Pruebas |
| [B14-C07](B14-C07.md) | Calidad de datos |
| [B14-C08](B14-C08.md) | Documentación |
| [B14-C09](B14-C09.md) | Reproducibilidad |
| [B14-C10](B14-C10.md) | Muestras de trabajo administrativas y comerciales |
| [B14-C11](B14-C11.md) | Prueba práctica presencial de oficio |
| [B14-C12](B14-C12.md) | Defensa oral |
| [B14-C13](B14-C13.md) | Pruebas para resolver en casa |
| [B14-C14](B14-C14.md) | Con y sin asistencia de IA: herramientas autorizadas en una prueba |
| [B14-C15](B14-C15.md) | Mejora |

## Fuentes del bloque

- Roth, P. L., Bobko, P., & McFarland, L. A. (2005). A meta-analysis of work sample test validity: Updating and integrating some classic literature. Personnel Psychology, 58(4), 1009–1037. <https://doi.org/10.1111/j.1744-6570.2005.00714.x>
- American Educational Research Association, American Psychological Association, & National Council on Measurement in Education. (2014). Standards for Educational and Psychological Testing. <https://www.testingstandards.net/>
- Hausknecht, J. P., Day, D. V., & Thomas, S. C. (2004). Applicant reactions to selection procedures: An updated model and meta-analysis. Personnel Psychology, 57(3), 639–683. <https://doi.org/10.1111/j.1744-6570.2004.00003.x>
- Nuseibeh, B., & Easterbrook, S. (2000). Requirements engineering: A roadmap. Proceedings of the Conference on The Future of Software Engineering, 35–46. <https://doi.org/10.1145/336512.336523>
- Wang, R. Y., & Strong, D. M. (1996). Beyond accuracy: What data quality means to data consumers. Journal of Management Information Systems, 12(4), 5–33. <https://doi.org/10.1080/07421222.1996.11518099>
- Sandve, G. K., Nekrutenko, A., Taylor, J., & Hovig, E. (2013). Ten simple rules for reproducible computational research. PLoS Computational Biology, 9(10), e1003285. <https://doi.org/10.1371/journal.pcbi.1003285>
- Barr, E. T., Harman, M., McMinn, P., Shahbaz, M., & Yoo, S. (2015). The oracle problem in software testing: A survey. IEEE Transactions on Software Engineering, 41(5), 507–525. <https://doi.org/10.1109/TSE.2014.2372785>
- Kluger, A. N., & DeNisi, A. (1996). The effects of feedback interventions on performance: A historical review, a meta-analysis, and a preliminary feedback intervention theory. Psychological Bulletin, 119(2), 254–284. <https://doi.org/10.1037/0033-2909.119.2.254>
- Tippins, N. T., Beaty, J., Drasgow, F., Gibson, W. M., Pearlman, K., Segall, D. O., & Shepherd, W. (2006). Unproctored internet testing in employment settings. Personnel Psychology, 59(1), 189–225. <https://doi.org/10.1111/j.1744-6570.2006.00909.x>
- National Institute of Standards and Technology. (2024). Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1). <https://doi.org/10.6028/NIST.AI.600-1>

Cada clase tiene además su propia sección de fuentes.

---

[← B13](../B13/README.md) · [🗺️ Malla](../README.md) · [🧭 Rutas](../../docs/RUTAS.md) · [📖 Glosario](../../docs/GLOSARIO.md) · [🏠 Portada](../../README.md) · [▶️ Empezar: B14-C01](B14-C01.md) · [B15 →](../B15/README.md)
