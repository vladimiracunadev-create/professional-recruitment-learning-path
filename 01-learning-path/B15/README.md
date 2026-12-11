# B15 — Entrevistas TI

**Etapa 4 · Demostrar en evaluaciones** · 22 clases, de lo básico a lo avanzado.

<!-- navegación -->
[▶️ Empezar: B15-C01](B15-C01.md) · [📋 Índice de clases](#índice-de-clases) · [🗺️ Malla](../README.md) · [🏠 Portada](../../README.md) · [⬇️ Bloque en PDF](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/releases/latest/download/B15.pdf)

<!-- guía: inicio -->

## De qué trata este bloque

En una entrevista de tecnología rara vez basta con saber hacer algo: alguien observa cómo llegas a una respuesta, qué preguntas antes, qué das por cierto y qué haces cuando no sabes. Este bloque no enseña a programar, administrar redes ni diseñar productos. Enseña a prepararte para que te pregunten por esas cosas y a responder de manera que quien escucha pueda seguir tu razonamiento y comprobarlo.

Sirve para perfiles muy distintos: desarrollo, bases de datos y análisis, gobernanza de datos y reportería, interfaces y móvil, calidad, infraestructura, soporte, arquitectura, seguridad, operación, inteligencia artificial, análisis funcional, producto y cargos con mayor responsabilidad. Incluye además las reuniones técnicas con varios interlocutores, la sesión de código en vivo, la revisión de un cambio ajeno y la conversación sobre proyectos. No necesitas las veintidós clases: cada familia de cargo tiene su ruta. También sirve a quien entrevista, porque las clases proponen cómo puntuar una respuesta por conductas observables, sin premiar la fluidez, la memorización de nombres de herramientas o la antigüedad.

Al terminar, deberías sustituir la reacción de recitar o saltar a una solución por un recorrido visible: acotar, declarar supuestos, comprobar, comparar opciones, nombrar lo que se sacrifica y decir qué evidencia te haría cambiar de idea. Y podrás separar con honestidad lo que has operado en un trabajo real, lo que solo practicaste y lo que desconoces. Esa distinción protege tu credibilidad cuando llegan las repreguntas.

El bloque continúa [B14](../B14/README.md), que trató la prueba que se resuelve y se entrega; aquí el foco es la conversación en vivo y las preguntas sobre tu experiencia. Después viene [B16](../B16/README.md), que mira cómo se evalúa en distintas familias ocupacionales. La resolución general de casos de negocio queda para [B17](../B17/README.md).

## Mapa del bloque

![Diagrama con forma de plano de metro. Una estación inicial común, C01 programación, enseña a conversar mientras se resuelve. De ella salen cuatro líneas. La línea de construcción pasa por C19 programación en vivo, C20 revisión de código, C04 interfaces, C05 calidad, C08 arquitectura y C09 diseño de sistemas. La línea de datos pasa por C02 bases de datos, C03 datos, C18 gobernanza y reportería y C13 inteligencia artificial. La línea de operación pasa por C06 redes, C07 soporte, C10 seguridad, C11 DevOps y C12 incidentes. La línea de negocio pasa por C14 análisis funcional, C15 producto, C16 comunicación, C21 gestión de proyectos y C22 reuniones técnicas. Todas llegan a C17, liderazgo técnico.](img/mapa.svg)

**Cómo leer la figura.** C01 es la parada que conviene a todos, porque instala la forma de pensar en voz alta. Luego eliges la línea más cercana a tu cargo y, si te queda tiempo, haces transbordo: un puesto de desarrollo suele cruzarse con datos y seguridad; uno de soporte, con redes e incidentes. C17 está al final porque supone que ya tienes episodios propios que contar.

## Qué sabrás hacer al terminar

- Aclarar un pedido vago con preguntas que cambian la respuesta, antes de proponer código, arquitectura o producto.
- Explicar una decisión técnica con su alternativa descartada, su costo y la condición que la haría cambiar.
- Comprobar lo que afirmas: pruebas, filas contadas antes y después de una unión, una comprobación que separa hipótesis.
- Diagnosticar una falla por orden, priorizando reducir el daño y comunicando lo que aún no sabes.
- Hacer cuentas a mano (tráfico, almacenamiento, presupuesto de error, precisión, plazo de recuperación) mostrando unidades y supuestos.
- Explicar quién responde por un dato, cómo se controla su calidad y cómo llega a un reporte periódico.
- Traducir una situación técnica a la decisión que debe tomar alguien no técnico.
- Resolver con reloj dejando una versión que corre, y revisar un cambio ajeno ordenando los hallazgos por riesgo.
- Mostrar alcance, plazo, riesgo y avisos de un proyecto con decisiones fechadas.
- Explicar y discutir una solución en pizarra con interlocutores de distinto rol, y revisar un diseño entre varios sin convertirlo en juicio personal.
- Contar un episodio propio delimitando tu aporte, sin inflar la experiencia ni revelar información reservada.

## Ideas que atraviesan el bloque

**Preguntar antes de resolver.** Si una reserva que termina a las 10:00 choca con otra que empieza a esa hora, si "ventas" son pedidos o pagos, si "urgente" es riesgo para personas: la respuesta cambia. La tensión está en que preguntar sin fin también oculta capacidad; se pregunta lo que altera el resultado y lo demás se declara como supuesto.

**La evidencia acota la conclusión.** Que un nombre resuelva no demuestra que el destino responda; que una alerta se apague no demuestra recuperación; que un total suba no demuestra que cada grupo mejore. Buena parte de las clases consiste en no pedirle a una comprobación más de lo que dice.

**Toda opción cobra algo.** Un índice acelera lecturas y encarece escrituras, un servicio separado desacopla y añade fallas de red, un umbral de alerta cambia un error por otro. Defender la simplicidad es una decisión, no una falta de ambición, y se defiende igual que cualquier otra.

**Las personas están dentro del sistema.** Quien usa solo teclado, quien llama a la mesa de ayuda con un camión esperando, quien debe decidir una inversión. La accesibilidad, la comunicación y la seguridad no son adornos posteriores.

**Honestidad sobre el nivel.** "No lo he hecho, así lo averiguaría" es una respuesta válida y comprobable. Compite con la presión por parecer experto.

## Recorrido

### Tramo 1 · Conversar sobre código y datos (C01 a C03; C18 si tu cargo es de datos)

**Pregunta de control:** ¿puedes explicar en voz alta cómo sabes que un resultado cuenta lo que dice contar? Para cargos de datos, [C18](B15-C18.md) añade: ¿quién responde por ese dato y qué haces cuando llega mal?

Para cargos de desarrollo, [C19](B15-C19.md) y [C20](B15-C20.md) llevan lo anterior a una sesión con reloj y a un cambio escrito por otra persona.

### Tramo 2 · Lo que toca a quien usa (C04 y C05)

**Pregunta de control:** ante una pantalla que falla a veces, ¿sabes reproducirla, ubicar el dato responsable e informarlo para que otra persona la corrija?

### Tramo 3 · Redes y atención (C06 y C07)

**Pregunta de control:** ¿cuál es la primera comprobación que separa tus hipótesis y qué dirías a la persona mientras tanto?

### Tramo 4 · Diseñar y proteger (C08 a C10)

**Pregunta de control:** ¿qué cualidad priorizas, qué sacrificas y qué riesgo queda?

### Tramo 5 · Operar sistemas (C11 y C12)

**Pregunta de control:** si un despliegue rompe los pagos, ¿qué haces primero, con qué señal decides revertir y qué registras?

### Tramo 6 · Modelos, necesidades y producto (C13 a C15)

**Pregunta de control:** ¿qué problema existe, para quién, con qué evidencia y cómo sabrás que quedó resuelto?

### Tramo 7 · Explicar y liderar (C16, C21, C22 y C17)

**Pregunta de control:** ¿qué decisión permite tu explicación y qué parte del episodio que cuentas fue realmente tuya?

## Clase por clase

### [B15-C01 · Programación](B15-C01.md)

Resolver con alguien mirando es una habilidad distinta de programar a solas. La clase propone un recorrido flexible: aclarar con ejemplos y casos límite, plantear una solución simple, programarla, probarla y mejorarla, hablando de las decisiones y no de cada tecla. Cubre preguntas de fundamentos, elección de estructuras de datos y su costo, depuración con evidencia, revisión de código ajeno y qué decir ante un bloqueo. El ejemplo ficticio de reservas que se solapan muestra por qué preguntar por los extremos cambia el código. Sales con una ficha de tres respuestas, código con pruebas y autoevaluación.

### [B15-C02 · Bases de datos](B15-C02.md)

¿Se puede confiar en lo que devuelve una consulta? Practicas con `sqlite3` uniones y agregaciones contando filas antes y después, el comportamiento de `NULL`, claves y restricciones, normalización, consultas con parámetros, índices leídos desde un plan, transacciones y concurrencia. La idea central del modelado es guardar cada hecho una vez y dejar que el motor impida datos imposibles. Un caso de préstamos de biblioteca obliga a fijar el resultado esperado antes de escribir SQL. Tu entregable es un esquema inventado con consultas verificadas y repreguntas respondidas. Quien entrevista puede puntuar así el razonamiento y no la memoria de sintaxis.

### [B15-C03 · Datos](B15-C03.md)

"Las ventas bajaron 20 %, investígalo". La respuesta empieza por la decisión que está en juego y sigue por la definición de la métrica, la calidad, el análisis y el mensaje. Ves el cruce que multiplica filas, las cargas que pueden repetirse sin duplicar, la inversión de una comparación al juntar grupos (paradoja de Simpson) y la distancia entre correlación y causa o entre significación estadística e importancia práctica. Se distinguen, como orientación, los énfasis de análisis, ingeniería de datos e inteligencia de negocio. Produces consultas comentadas y un mensaje de pocas líneas.

### [B15-C04 · Frontend, móvil y accesibilidad web](B15-C04.md)

Muchas personas saben construir pantallas y se traban al explicar por qué fallan. Aquí se separan pedir una actualización, renderizar y confirmar los cambios; se decide qué componente posee cada dato y qué se puede derivar; se diagnostica estado que se pierde por posición o identidad, y se anticipa qué ocurre en Android cuando la pantalla se recrea. La accesibilidad se revisa con un subconjunto de criterios de WCAG 2.2 y una prueba con teclado, declarando lo no cubierto. Entregas una ficha de revisión con árbol de componentes y hallazgos reproducibles.

### [B15-C05 · QA y pruebas de software](B15-C05.md)

Aquí pruebas lo que hicieron otros, con información incompleta. La clase prepara tres productos: un plan breve según daño posible y cambios recientes, criterios de aceptación con contexto, acción y resultado observable, y un informe de defecto que separe lo observado de la hipótesis. Distingue error, defecto y falla, también severidad y prioridad, y sigue un defecto por rechazo, duplicado, verificación y reapertura. La consigna de práctica, publicar mañana la cancelación de reservas con dos horas disponibles, obliga a decir qué riesgo queda. Queda como entregable una carpeta con plan, criterios, casos e informe.

### [B15-C06 · Redes, sistemas e infraestructura](B15-C06.md)

"El sistema no carga" admite muchas causas, y reiniciar no las distingue. Sigues el recorrido de una petición por las capas de enlace, internet, transporte y aplicación, con la resolución de nombres a la vista, y asocias a cada punto una prueba y lo que permite concluir. Diferencias un nombre que no resuelve, un destino mudo, una conexión rechazada y un error de la aplicación; luego miras proceso, puerto, registros y recursos sin cambiar nada antes de entender. El resultado es una hoja de diagnóstico, practicada solo en equipos propios o autorizados.

### [B15-C07 · Soporte y mesa de ayuda](B15-C07.md)

Hay un problema técnico y una persona que no puede trabajar. La simulación entrena a convertir un reclamo vago en acción, resultado, alcance y momento; a guiar pruebas sin poner en riesgo a nadie; a priorizar combinando impacto y urgencia, y a reconocer cuándo el pedido mismo es la amenaza, como un cambio apurado del segundo factor. Termina con escalamiento que no obligue a repetir preguntas, cierre confirmado por quien reportó y conocimiento registrado. Armas un expediente de ticket ficticio. La clase no enseña a administrar un producto concreto: entrena la conversación y la memoria que deja el ticket.

### [B15-C08 · Arquitectura](B15-C08.md)

La pregunta es cómo organizas un sistema y por qué. Practicas vistas distintas según la duda del público, límites de módulo definidos por la decisión que ocultan, atributos de calidad escritos como escenarios, la comparación entre monolito y servicios, integración sincrónica o asincrónica, consistencia y registro de decisiones. En el caso de la cooperativa ficticia de reparto, antes de separar nada se averigua cuándo corre el cálculo lento y si se necesita al instante. Entregas dos páginas con diagrama etiquetado, escenarios, opciones y decisión. Reconocer lo que no has construido también forma parte de la respuesta.

### [B15-C09 · Diseño de sistemas](B15-C09.md)

Una ronda de cuarenta y cinco minutos para esbozar lo que un equipo pensaría durante semanas. Con un guion de tiempos, acotas requisitos y exclusiones, estimas tráfico, almacenamiento y concurrencia a mano, defines interfaz y modelo antes de dibujar cajas y partes del diseño más simple. Solo entonces entran caché, réplicas, particiones y colas, junto con consistencia, disponibilidad en números y la cola de latencias. El acortador de enlaces del ejemplo usa cifras inventadas. Tu ficha incluye cálculos con unidades, dos compromisos y tres riesgos. Quien selecciona recibe una rúbrica basada en evidencia observable.

### [B15-C10 · Seguridad](B15-C10.md)

El enfoque es solo defensivo y parte de una regla: se prueba únicamente lo propio o lo autorizado con alcance definido. Distingues autenticación de autorización y cifrado de *hashing*; razonas la cadena activo, amenaza, control, verificación y riesgo restante; corriges una inyección y una falta de control de acceso con pruebas negativas, y describes los primeros pasos ante un incidente sin destruir evidencia ni excederte. El caso de informes veterinarios con enlaces correlativos muestra que un identificador difícil de adivinar no autoriza a nadie. Entregas una ficha con amenazas, un control probado y el riesgo restante.

### [B15-C11 · DevOps](B15-C11.md)

Bajo ese nombre caben trabajos muy diferentes, así que primero se lee el aviso. La respuesta se arma como el viaje de un cambio: contexto, flujo, señales, recuperación y aprendizaje. Separas integración, entrega y despliegue continuos; escribes una compuerta de despliegue y un reintento que no empeore la falla; calculas un presupuesto de error y decides si avanzar, esperar o revertir. Las métricas de entrega se estudian junto con su mal uso. Además declaras qué has operado y qué solo has practicado. El entregable son respuestas dichas en voz alta, con supuestos escritos y autoevaluación.

### [B15-C12 · Incidentes](B15-C12.md)

Dos formas de preguntar, "cuénteme de una caída" y "los pagos están fallando ahora", piden memoria honesta y razonamiento bajo presión. El orden va de detectar y evaluar a mitigar, diagnosticar, recuperar y aprender, con roles de coordinación, operación y comunicación. Mitigación no es corrección, y la última persona que tocó algo no es una causa raíz. Con una línea de tiempo inventada de un servicio de reservas calculas tramos, impacto y presupuesto consumido. Entregas mensajes de estado y una revisión posterior sin culpables. Si narras un caso propio, separa tu aporte del equipo y omite lo reservado.

### [B15-C13 · IA](B15-C13.md)

Antes de nombrar un modelo hay que saber si hace falta. La clase separa los cargos que entrenan, integran o usan IA, exige comparar con una línea base, calcula precisión y exhaustividad según el costo de cada error, busca fugas de información que inflan una evaluación y plantea cómo vigilar el sistema con respaldo humano, incluidos los que generan texto. En el ejemplo de priorizar solicitudes de mantenimiento, importa quién puso la etiqueta de urgencia y cuándo. El producto es un diseño de dos páginas con lo que no sabes.

### [B15-C14 · Análisis de negocio y funcional](B15-C14.md)

"Que no haya más problemas con las reservas" no es un requisito. Aprendes a saber a quién preguntar, a pasar del relato de un episodio al detalle y a separar necesidad, solución propuesta, regla de negocio, requisito, restricción y criterio de aceptación. Las historias, escenarios, tablas de decisión y estados destapan contradicciones que una frase amplia esconde. Lo que no se confirma queda marcado como pendiente, con destinatario. Tu carpeta de dos páginas reúne guion, glosario, reglas, historias y preguntas abiertas. Al final reescribes la solución apresurada que propusiste al comenzar.

### [B15-C15 · Producto y experiencia de usuario](B15-C15.md)

La trampa ante "¿cómo mejoraría esta función?" es listar ideas. En su lugar formulas un problema con persona, situación, evidencia y consecuencia; escribes una hipótesis que pueda resultar falsa; eliges el prototipo más barato que responda la duda; observas a personas haciendo tareas; derivas métricas desde objetivos, con una de resguardo, y evalúas si un experimento controlado es viable. El abandono de reservas de un taller inventado enseña a localizar la caída sin concluir su causa. También decides de antemano cuándo abandonar la idea. La ficha final reúne todo eso en una página sobre un producto inventado.

### [B15-C16 · Comunicación con negocio](B15-C16.md)

Explicar cómo funciona algo no alcanza si quien escucha no puede decidir nada con ello. El método fija audiencia, decisión, consecuencia y pedido; pone el mensaje antes del detalle, traduce medidas técnicas a unidades que importan, calcula beneficios, costos y recuperación, y comunica riesgo sin alarmar ni adormecer. También prepara el "no" o el "sí, con condiciones" y las malas noticias por escrito. Para justificar la automatización de un informe semanal separas cifras medidas, estimadas y supuestas. Se completa con respuestas de entrevista sobre desacuerdos, negativas y prioridades, apoyadas en evidencia propia y sin atribuirte decisiones que fueron de otras personas.

### [B15-C17 · Liderazgo técnico y entrevista senior](B15-C17.md)

Cuando sube la responsabilidad, preguntan cómo decides entre respuestas razonables, cómo haces avanzar a quienes no dependen de ti y qué pasó cuando te equivocaste. El nivel se describe por alcance, ambigüedad e influencia, no por título. Trabajas decisiones registradas, influencia sin autoridad, revisión de código ajeno, mentoría, delegación y una pauta por nivel que no premie estilo ni años. Como cierre del bloque haces un mapa de seis episodios con tu parte y la de otros, útil también si recién empiezas y quieres saber qué evidencia construir. Todo se anonimiza.

### [B15-C18 · Gobernanza de datos y reportería en la entrevista](B15-C18.md)

"La cifra de este mes no coincide con la que se entregó" no se resuelve solo con otra consulta. La clase mira el sistema que produce un reporte una y otra vez: quién decide qué significa cada dato, qué control hay entre la fuente y la publicación, qué dice la ficha de catálogo, cómo se reconstruye una cifra antigua y cómo se corrige una ya publicada. Incluye código pequeño con pruebas que bloquea o advierte antes del cierre. El centro de talleres del ejemplo es inventado. Entregas matriz de roles, ficha, controles y una respuesta hablada ante la discrepancia.

### [B15-C19 · Programación en vivo](B15-C19.md)

C01 enseña a conversar mientras resuelves; esta clase gobierna la sesión completa. Repartes el tiempo con puntos de control, escribes casos de prueba antes del cuerpo, identificas de qué tipo es un bloqueo y sales de él con un límite, recibes una pista sin ignorarla y recortas alcance a la vista. Cuatro casos inventados de 15, 30, 45 y 60 minutos (asistencias, límite de solicitudes, conciliación de pagos y reservas que vencen) traen código ejecutado, pistas graduadas y rúbrica. Quien entrevista aprende a calibrar la duración y a registrar qué ayuda entregó.

### [B15-C20 · Revisión de código y defensa de decisiones técnicas](B15-C20.md)

Te entregan un cambio ajeno: ¿qué dices primero? El embudo ordena corrección, seguridad, diseño, pruebas y estilo según la consecuencia de no verlo. Practicas reconstruir la intención, demostrar un defecto con un caso que falla, escribir comentarios con severidad y propuesta, y defender tu corrección diciendo qué cuesta y qué la cambiaría. El ejemplo de un descuento en pedidos esconde un límite mal puesto, un error convertido en cero y un acceso sin control. Entregas una carpeta de revisión. Quien selecciona recibe una forma de puntuar que no premia la cantidad de comentarios.

### [B15-C21 · Gestión de proyectos en la entrevista técnica](B15-C21.md)

"Cuénteme un proyecto" se responde con cuatro frentes: qué entraba y qué no, cómo se llegaba a la fecha, qué podía fallar y quién se enteraba. La clase añade decisiones fechadas, separando lo que sabías entonces de lo que sabes ahora. Calculas una ruta crítica, estimas un plazo como rango a partir del avance pasado y preparas el mensaje de un atraso con opciones. No exige haber sido jefatura: se delimita si lideraste, coordinaste o ejecutaste. Entregas un tablero de una página de un caso propio anonimizado o ficticio rotulado.

### [B15-C22 · Reuniones técnicas: pizarra, arquitectura y revisión entre varios](B15-C22.md)

A una misma pizarra le preguntan cosas distintas quien opera, quien paga, quien prueba y quien cuida los datos. La clase propone cuatro franjas (problema, esquema, decisiones y pendientes), una forma de contestar en el nivel de cada rol sin perder el hilo, frases para decir "no sé" o cambiar de opinión, reglas para criticar el trabajo y no a la persona, y pautas para quien conduce y quien evalúa. Se apoya en estudios sobre bocetos de diseño y revisión de código, y deja el contenido técnico a C08, C09, C19 y C20.

## Cómo estudiarlo

- Empieza por C01 aunque tu cargo no sea de desarrollo: la práctica de pensar en voz alta se usa en casi todo lo demás.
- Elige después una ruta. Desarrollo: C19, C20, C02, C05, C08, C09 y C10. Datos e IA: C02, C03, C13, C16 y C18. Interfaces: C04, C05 y C15. Infraestructura y soporte: C06, C07, C10, C11 y C12. Análisis y producto: C03, C14, C15, C16 y C21. Cargo senior: tu ruta técnica, C21, C22 y C17.
- Si dominas el contenido técnico, salta a la práctica y a la mirada de quien entrevista: lo que se entrena es la respuesta hablada, no la lectura.
- Graba tus respuestas y repítelas ante repreguntas de otra persona. Usa escenarios inventados y no cuentes detalles reservados de un empleador.
- Como entregable integrador, arma una carpeta privada con tres fichas de tu ruta, sus autoevaluaciones y dos episodios propios delimitados.

## Límites

No es un curso de ningún lenguaje, base de datos, nube ni biblioteca, y no certifica competencia. Los ejemplos son pequeños y de cifras inventadas: SQLite no representa a todos los motores y el código de arquitectura u operación no demuestra comportamiento distribuido. La documentación de bibliotecas, estándares de accesibilidad y guías de seguridad cambia; revisa la versión vigente. Las pautas de puntuación son propuestas del curso sin validación como instrumentos de selección. Los formatos de entrevista varían entre equipos y países, y quien necesite ajustes por discapacidad o salud debe poder pedirlos según las reglas aplicables.

<!-- fuentes: behroozi2020, ford2017, campion1997, roth2005, sretroubleshooting2016, parnas1972, wcag22, wang1996, sre_postmortem, b15e_bacchelli2013, b15e_kanban -->

<!-- guía: fin -->

## Índice de clases

| Clase | Tema |
|---|---|
| [B15-C01](B15-C01.md) | Programación |
| [B15-C02](B15-C02.md) | Bases de datos |
| [B15-C03](B15-C03.md) | Datos |
| [B15-C04](B15-C04.md) | Frontend, móvil y accesibilidad web |
| [B15-C05](B15-C05.md) | QA y pruebas de software |
| [B15-C06](B15-C06.md) | Redes, sistemas e infraestructura |
| [B15-C07](B15-C07.md) | Soporte y mesa de ayuda |
| [B15-C08](B15-C08.md) | Arquitectura |
| [B15-C09](B15-C09.md) | Diseño de sistemas |
| [B15-C10](B15-C10.md) | Seguridad |
| [B15-C11](B15-C11.md) | DevOps |
| [B15-C12](B15-C12.md) | Incidentes |
| [B15-C13](B15-C13.md) | IA |
| [B15-C14](B15-C14.md) | Análisis de negocio y funcional |
| [B15-C15](B15-C15.md) | Producto y experiencia de usuario |
| [B15-C16](B15-C16.md) | Comunicación con negocio |
| [B15-C17](B15-C17.md) | Liderazgo técnico y entrevista senior |
| [B15-C18](B15-C18.md) | Gobernanza de datos y reportería en la entrevista |
| [B15-C19](B15-C19.md) | Programación en vivo |
| [B15-C20](B15-C20.md) | Revisión de código y defensa de decisiones técnicas |
| [B15-C21](B15-C21.md) | Gestión de proyectos en la entrevista técnica |
| [B15-C22](B15-C22.md) | Reuniones técnicas: pizarra, arquitectura y revisión entre varios |

## Fuentes del bloque

- Behroozi, M., Shirolkar, S., Barik, T., & Parnin, C. (2020). Does stress impact technical interview performance? Proceedings of ESEC/FSE 2020, 481–492. <https://doi.org/10.1145/3368089.3409712>
- Ford, D., Barik, T., Rand-Pickett, L., & Parnin, C. (2017). The tech-talk balance: What technical interviewers expect from technical candidates. IEEE/ACM CHASE 2017, 43–48. <https://doi.org/10.1109/CHASE.2017.8>
- Campion, M. A., Palmer, D. K., & Campion, J. E. (1997). A review of structure in the selection interview. Personnel Psychology, 50, 655–702. <https://doi.org/10.1111/j.1744-6570.1997.tb00709.x>
- Roth, P. L., Bobko, P., & McFarland, L. A. (2005). A meta-analysis of work sample test validity: Updating and integrating some classic literature. Personnel Psychology, 58(4), 1009–1037. <https://doi.org/10.1111/j.1744-6570.2005.00714.x>
- Jones, C. (2016). Effective troubleshooting. En B. Beyer, C. Jones, J. Petoff y N. R. Murphy (Eds.), Site reliability engineering. O'Reilly. <https://sre.google/sre-book/effective-troubleshooting/>
- Parnas, D. L. (1972). On the criteria to be used in decomposing systems into modules. Communications of the ACM, 15(12), 1053–1058. <https://doi.org/10.1145/361598.361623>
- World Wide Web Consortium (W3C). Web Content Accessibility Guidelines (WCAG) 2.2. Recomendación. <https://www.w3.org/TR/WCAG22/>
- Wang, R. Y., & Strong, D. M. (1996). Beyond accuracy: What data quality means to data consumers. Journal of Management Information Systems, 12(4), 5–33. <https://doi.org/10.1080/07421222.1996.11518099>
- Google. Postmortem culture: Learning from failure. Site Reliability Engineering (libro en línea). <https://sre.google/sre-book/postmortem-culture/>
- Bacchelli, A., & Bird, C. (2013). Expectations, outcomes, and challenges of modern code review. 35th International Conference on Software Engineering (ICSE), 712–721. <https://doi.org/10.1109/ICSE.2013.6606617>
- Kanban Guides. The Kanban Guide (versión de mayo de 2025; consultada el 09-12-2026). <https://kanbanguides.org/english/>

Cada clase tiene además su propia sección de fuentes.

---

[← B14](../B14/README.md) · [🗺️ Malla](../README.md) · [🧭 Rutas](../../docs/RUTAS.md) · [📖 Glosario](../../docs/GLOSARIO.md) · [🏠 Portada](../../README.md) · [▶️ Empezar: B15-C01](B15-C01.md) · [B16 →](../B16/README.md)
