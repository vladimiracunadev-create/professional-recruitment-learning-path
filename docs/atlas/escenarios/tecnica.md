# Reuniones técnicas

9 escenarios ficticios. Ninguna alternativa es la única válida en todo lugar: revisa las variaciones y pregunta cuando no sepas la costumbre.

- [tecnica-01 · Pizarra: te trabas diseñando el sistema](#tecnica-01--pizarra-te-trabas-diseñando-el-sistema)
- [tecnica-02 · Programación en pareja: te toman el teclado](#tecnica-02--programación-en-pareja-te-toman-el-teclado)
- [tecnica-03 · Revisión de código: comentario duro en la mesa](#tecnica-03--revisión-de-código-comentario-duro-en-la-mesa)
- [tecnica-04 · Arquitectura: dos posturas y nadie decide](#tecnica-04--arquitectura-dos-posturas-y-nadie-decide)
- [tecnica-05 · Análisis sin culpa: señalan a una compañera](#tecnica-05--análisis-sin-culpa-señalan-a-una-compañera)
- [tecnica-06 · Prueba en coworking: ruido y entorno caído](#tecnica-06--prueba-en-coworking-ruido-y-entorno-caído)
- [tecnica-07 · Taller eléctrico: te piden saltarte el bloqueo](#tecnica-07--taller-eléctrico-te-piden-saltarte-el-bloqueo)
- [tecnica-08 · Defensa de datos: tu indicador no cuadra](#tecnica-08--defensa-de-datos-tu-indicador-no-cuadra)
- [tecnica-09 · Incidente en vivo: todos hablan a la vez](#tecnica-09--incidente-en-vivo-todos-hablan-a-la-vez)

## tecnica-01 · Pizarra: te trabas diseñando el sistema

**Nivel intermedio** · Perfil: profesional TI · Sector privado

**Contexto.** Entrevista técnica para desarrollo backend en una empresa ficticia de reservas. Te piden diseñar en la pizarra un servicio de turnos; hay una mesa en esquina con dos entrevistadores y tu silla libre (asiento 2).

**Objetivo.** Hacer visible tu razonamiento y recuperar el hilo cuando te quedas en blanco, aclarando supuestos antes de dibujar más cajas.

![Espacio de 5 por 4.5 metros, disposición angular, 3 lugares. Evaluador en 1, 3. Postulante en 2. De pie: Postulante. Puerta en el muro de abajo.](../img/tecnica-01.svg)

**Roles:** Evaluador, Postulante.

- Evaluador (lugar 1, 3): Dos personas del equipo técnico
- Postulante (lugar 2): Tu silla, para volver a conversar

**Situación.** Dibujaste tres cajas y no sabes cómo evitar que dos personas reserven el mismo turno. Llevas un rato en silencio frente a la pizarra y un entrevistador mira su reloj.

| Alternativa | Valoración | Por qué |
|---|---|---|
| Decir qué problema estás intentando resolver y pensar en voz alta dos caminos con sus costos. | ✔ Recomendable | Permite que evalúen el razonamiento y que te den una pista. No necesitas llegar a la solución óptima para mostrar criterio. |
| Pedir un momento para pensar, anotar el caso conflictivo con dos usuarios y volver a explicar. | ✔ Recomendable | Un silencio anunciado suele recibirse distinto que uno sin aviso. El ejemplo concreto ayuda a encontrar dónde debe estar el control. |
| Nombrar una tecnología conocida como solución y pasar rápido a otra caja. | ✖ Desaconsejable | Si no puedes explicar cómo resuelve la colisión, la repregunta lo mostrará y habrás perdido la ocasión de razonar. |
| Decir que ese punto no lo has trabajado y preguntar si pueden seguir desde un supuesto. | ≈ Aceptable según el contexto | Es honesto y deja avanzar a lo que sí conoces. Conviene acompañarlo de lo que investigarías, porque el punto puede ser central para el cargo. |

**Para decirlo:**

- «Estoy atascado en la doble reserva; voy a describir el caso para ordenarlo.»
- «Deme un momento para pensarlo y le cuento qué estoy comparando.»
- «¿Puedo asumir que hay una sola base de datos? Si no, cambia mi respuesta.»

**Recomendable:**

- Aclarar volumen y restricciones antes de proponer.
- Volver a mirar a quien pregunta después de escribir.

**Desaconsejable:**

- Borrar todo y empezar de nuevo sin avisar.
- Hablar de cara a la pizarra durante toda la explicación.

**Variaciones culturales e institucionales.** Algunas entrevistas esperan una conversación colaborativa y otras observan en silencio. Pregunta al inicio si puedes consultar, pedir pistas o usar notas.

**Accesibilidad.** Si no puedes estar de pie o escribir en la pizarra, pide hacerlo en papel o en un editor compartido; lo que se evalúa es el diseño, no la caligrafía.

**Preguntas de reflexión:**

- ¿Qué haces habitualmente cuando te trabas trabajando con tu equipo?
- ¿Cuál es la diferencia entre una pista útil y que te resuelvan el problema?

**Rúbrica (0 a 5):** Claridad comunicativa · Capacidad de pedir aclaraciones · Integridad y respeto por límites · Uso respetuoso del espacio.

**Clases:** [B15-C09](../../../01-learning-path/B15/B15-C09.md) · [B10-C20](../../../01-learning-path/B10/B10-C20.md) · [B14-C05](../../../01-learning-path/B14/B14-C05.md)

**Fuentes:**

- Ford, D., Barik, T., Rand-Pickett, L., & Parnin, C. (2017). The tech-talk balance: What technical interviewers expect from technical candidates. IEEE/ACM CHASE 2017, 43–48. <https://doi.org/10.1109/CHASE.2017.8>
- Behroozi, M., Shirolkar, S., Barik, T., & Parnin, C. (2020). Does stress impact technical interview performance? Proceedings of ESEC/FSE 2020, 481–492. <https://doi.org/10.1145/3368089.3409712>

## tecnica-02 · Programación en pareja: te toman el teclado

**Nivel inicial** · Perfil: primer empleo · Sector privado

**Contexto.** Primera entrevista de programación en vivo para un puesto junior en una consultora ficticia. Compartes escritorio con la persona evaluadora, sentados uno al lado del otro; tú estás en el asiento 2.

**Objetivo.** Mantenerte participando cuando otra persona interviene en tu código, preguntando qué espera de la dinámica.

![Espacio de 4 por 3 metros, disposición contiguas, 2 lugares. Evaluador en 1. Postulante en 2. Puerta en el muro de izquierda.](../img/tecnica-02.svg)

**Roles:** Evaluador, Postulante.

- Evaluador (lugar 1): Desarrolladora del equipo
- Postulante (lugar 2): Tú, con el teclado

**Situación.** Mientras depuras un error, la evaluadora acerca la mano, toma el teclado y empieza a escribir sin decir nada. Aún no terminabas de explicar lo que sospechabas.

| Alternativa | Valoración | Por qué |
|---|---|---|
| Cruzarte de brazos y esperar a que termine sin comentar. | ✖ Desaconsejable | Quedas fuera de tu propia prueba y no se ve tu razonamiento. La otra persona puede no notar que querías continuar. |
| Seguir el cambio en voz alta y preguntar qué está probando. | ✔ Recomendable | Conviertes la intervención en trabajo conjunto y entiendes si era una pista, una corrección o una forma habitual de pareja. |
| Decir con calma que tenías una hipótesis y pedir un minuto para comprobarla. | ✔ Recomendable | Es una petición razonable que muestra iniciativa. Si la persona prefiere seguir, acepta y plantea tu idea apenas haya pausa. |

**Para decirlo:**

- «¿Qué estás mirando? Yo sospechaba que el índice parte en uno.»
- «¿Me dejas probar mi idea antes? Si no funciona, seguimos con la tuya.»
- «No conocía ese atajo; ¿qué hace exactamente?»

**Recomendable:**

- Acordar al inicio quién escribe y cuándo se cambia.
- Narrar lo que haces en frases cortas.

**Desaconsejable:**

- Recuperar el teclado de un tirón.
- Fingir que entendiste el cambio.

**Variaciones culturales e institucionales.** En ciertos equipos se alterna el teclado con frecuencia y sin pedir permiso; en otros se pide siempre. La prueba puede ser también remota, donde el equivalente es que tomen el control de tu pantalla.

**Accesibilidad.** Si usas teclado adaptado, ampliador o lector de pantalla, avisa antes y prueba tu configuración. Compartir equipo ajeno puede requerir un ajuste que se pide sin explicar diagnósticos.

**Preguntas de reflexión:**

- ¿Cómo pides que te dejen intentar sin sonar a la defensiva?
- ¿Qué te cuesta más: escribir mientras te miran o explicar mientras escribes?

**Rúbrica (0 a 5):** Escucha activa · Respeto por los turnos · Capacidad de pedir aclaraciones · Claridad comunicativa.

**Clases:** [B15-C19](../../../01-learning-path/B15/B15-C19.md) · [B15-C01](../../../01-learning-path/B15/B15-C01.md) · [B11-C07](../../../01-learning-path/B11/B11-C07.md)

**Fuentes:**

- Behroozi, M., Parnin, C., & Barik, T. (2019). Hiring is broken: What do developers say about technical interviews? IEEE Symposium on Visual Languages and Human-Centric Computing (VL/HCC), 1–9. <https://doi.org/10.1109/vlhcc.2019.8818836>
- Ford, D., Barik, T., Rand-Pickett, L., & Parnin, C. (2017). The tech-talk balance: What technical interviewers expect from technical candidates. IEEE/ACM CHASE 2017, 43–48. <https://doi.org/10.1109/CHASE.2017.8>

## tecnica-03 · Revisión de código: comentario duro en la mesa

**Nivel avanzado** · Perfil: profesional TI · Sector privado

**Contexto.** Revisión presencial de un cambio en un equipo de software ficticio. Eres autor o autora del código (asiento 1); modera la líder técnica (asiento 3) y un colega con más años está al frente (asiento 4).

**Objetivo.** Separar el comentario sobre el código del tono con que se dijo, y llegar a una acción verificable.

![Espacio de 6 por 4.5 metros, disposición rectangular, 5 lugares. Colega / equipo en 1. Participante en 2, 4, 5. Moderación en 3. Puerta en el muro de derecha.](../img/tecnica-03.svg)

**Roles:** Colega / equipo, Moderación, Participante.

- Colega / equipo (lugar 1): Tú, autoría del cambio
- Moderación (lugar 3): Líder técnica
- Participante (lugar 4): Colega que critica
- Participante (lugar 2, 5): Resto del equipo

**Situación.** El colega dice: «Esto no hay por dónde mirarlo; ¿quién te enseñó a hacer consultas así?». Efectivamente hay una consulta que recorre toda la tabla, pero el resto del cambio está probado.

| Alternativa | Valoración | Por qué |
|---|---|---|
| Reconocer el problema de la consulta, pedir que muestre el caso y proponer corregirlo con una prueba. | ✔ Recomendable | Atiende lo que es cierto y deja el comentario personal sin alimento. El tono puedes abordarlo después, en privado, si se repite. |
| Pedir que los comentarios se refieran al código y luego pasar a revisar la consulta. | ✔ Recomendable | Marca un límite en el momento, algo que también protege a otros. Dicho sin ironía, no impide aprovechar la observación técnica. |
| Pedir a quien modera que la revisión siga por comentarios escritos. | ≈ Aceptable según el contexto | Baja la tensión y deja registro. Se pierde la rapidez de conversar y no resuelve el trato si el texto llega en el mismo tono. |
| Responder que su último despliegue también tuvo errores. | ✖ Desaconsejable | Traslada la discusión a las personas, el defecto queda sin corregir y el equipo aprende a no mostrar su trabajo. |

**Para decirlo:**

- «La consulta tiene ese problema; ¿qué volumen estás considerando?»
- «Prefiero que hablemos del cambio y no de quién me enseñó.»
- «Lo corrijo con un índice y una prueba de carga, y lo subo mañana.»

**Recomendable:**

- Anotar cada observación con su acción y responsable.
- Conversar el tono a solas, con un ejemplo concreto.

**Desaconsejable:**

- Defender cada línea como si todo estuviera bien.
- Escribir mensajes sobre el colega durante la reunión.

**Variaciones culturales e institucionales.** La franqueza aceptable cambia entre equipos y culturas, pero una descalificación personal no es una exigencia técnica. Hay equipos con guía escrita de revisión que conviene citar.

**Accesibilidad.** Proyecta el código con letra grande y di el número de línea al comentarlo; quien usa lector de pantalla o está lejos puede seguir en su propio equipo. El lugar 2 queda con espacio para silla de ruedas.

**Preguntas de reflexión:**

- ¿Qué observación tuya a otra persona podría haber sonado así?
- ¿Cuándo un patrón de trato deja de ser estilo y requiere escalarlo?

**Rúbrica (0 a 5):** Manejo de desacuerdos · Escucha activa · Claridad comunicativa · Calidad de las evidencias profesionales.

**Clases:** [B15-C20](../../../01-learning-path/B15/B15-C20.md) · [B11-C17](../../../01-learning-path/B11/B11-C17.md) · [B15-C22](../../../01-learning-path/B15/B15-C22.md)

**Fuentes:**

- Google. The standard of code review. Engineering Practices Documentation. <https://google.github.io/eng-practices/review/reviewer/standard.html>
- Google. How to write code review comments. Engineering Practices Documentation. <https://google.github.io/eng-practices/review/reviewer/comments.html>
- Bacchelli, A., & Bird, C. (2013). Expectations, outcomes, and challenges of modern code review. 35th International Conference on Software Engineering (ICSE), 712–721. <https://doi.org/10.1109/ICSE.2013.6606617>

## tecnica-04 · Arquitectura: dos posturas y nadie decide

**Nivel profesional** · Perfil: arquitectura de software · Sector privado

**Contexto.** Revisión de arquitectura de una plataforma de pagos ficticia, siete personas en herradura frente a una pizarra. Facilitas la sesión desde el asiento 7, junto al extremo abierto, y quedan veinte minutos.

**Objetivo.** Transformar una discusión de preferencias en una comparación con criterios, y cerrar con una decisión o con lo que falta para tomarla.

![Espacio de 7 por 6 metros, disposición herradura, 7 lugares. Participante en 1, 2, 3, 4, 5. Jefatura en 6. Moderación en 7. Puerta en el muro de abajo.](../img/tecnica-04.svg)

**Roles:** Moderación, Participante, Jefatura.

- Moderación (lugar 7): Tú, facilitas
- Participante (lugar 2, 5): Quienes defienden posturas opuestas
- Participante (lugar 1, 3, 4): Desarrollo, datos y operaciones
- Jefatura (lugar 6): Jefatura de ingeniería

**Situación.** Una persona quiere separar el sistema en servicios y otra mantenerlo en una sola aplicación. Repiten argumentos, nadie ha mencionado cuánta gente operará aquello y la jefatura dice «decidan ustedes».

| Alternativa | Valoración | Por qué |
|---|---|---|
| Proponer una prueba acotada de dos semanas sobre el módulo más discutido. | ≈ Aceptable según el contexto | Genera evidencia cuando el desacuerdo depende de algo que se puede medir. Si no defines qué resultado inclinaría la decisión, solo la aplaza. |
| Escribir en la pizarra los criterios que importan y puntuar ambas opciones con el grupo. | ✔ Recomendable | Hace explícito qué se está intercambiando: operación, plazos, escala. Permite que hablen quienes no habían entrado a la discusión. |
| Dejar que sigan hasta que una de las dos personas ceda. | ✖ Desaconsejable | Suele ganar quien tiene más resistencia o jerarquía, no el mejor argumento, y los demás dejan de aportar. |
| Pedir a operaciones que describa quién atendería una falla en cada alternativa. | ✔ Recomendable | Introduce una restricción real que cambia la conversación. Es especialmente útil si quienes discuten no operan el sistema. |

**Para decirlo:**

- «Antes de elegir, ¿qué tiene que cumplir sí o sí la solución?»
- «Te escucho decir que importa desplegar por separado; ¿lo entendí bien?»
- «Hoy decidimos esto, y queda escrito qué nos haría revisarlo.»

**Recomendable:**

- Registrar la decisión, sus motivos y alternativas descartadas.
- Dar la palabra a quien opera y a quien tiene menos antigüedad.

**Desaconsejable:**

- Imponer tu preferencia usando el rol de facilitación.
- Cerrar sin responsable ni fecha de revisión.

**Variaciones culturales e institucionales.** Hay organizaciones con un comité que aprueba y otras donde decide el equipo. Confirma quién tiene la última palabra antes de empezar la sesión, no al final.

**Accesibilidad.** Un diagrama dibujado a mano no basta: descríbelo en voz alta, nombra cada caja y compártelo después en texto para quien no pudo verlo.

**Preguntas de reflexión:**

- ¿Qué criterio estás dando por obvio y nadie ha dicho?
- ¿Cómo sabrías en seis meses que la decisión fue mala?

**Rúbrica (0 a 5):** Respeto por los turnos · Manejo de desacuerdos · Calidad de las evidencias profesionales · Escucha activa · Adaptación al contexto.

**Clases:** [B15-C08](../../../01-learning-path/B15/B15-C08.md) · [B15-C22](../../../01-learning-path/B15/B15-C22.md) · [B27-C12](../../../01-learning-path/B27/B27-C12.md)

**Fuentes:**

- Kruchten, P. (1995). The 4+1 view model of architecture. IEEE Software, 12(6), 42–50. <https://doi.org/10.1109/52.469759>
- Brown, S. The C4 model for visualising software architecture. Sitio oficial del modelo. <https://c4model.com/>
- Schulz-Hardt, S., Brodbeck, F. C., Mojzisch, A., Kerschreiter, R., Frey, D. (2006). Group decision making in hidden profile situations: Dissent as a facilitator for decision quality. Journal of Personality and Social Psychology, 91(6), 1080-1093. <https://doi.org/10.1037/0022-3514.91.6.1080>

## tecnica-05 · Análisis sin culpa: señalan a una compañera

**Nivel avanzado** · Perfil: operaciones TI · Sector privado

**Contexto.** Reunión posterior a una caída de servicio en una empresa ficticia de comercio electrónico. Ocho personas en círculo; facilitas desde el asiento 3. Un colega sordo participa en el asiento 1 con su intérprete al frente (asiento 5).

**Objetivo.** Reconducir el relato desde quién se equivocó hacia qué condiciones permitieron el error y qué se va a cambiar.

![Espacio de 6 por 5 metros, disposición circulo, 8 lugares. Participante en 1, 2, 4, 6, 7. Moderación en 3. Intérprete en 5. Jefatura en 8. Puerta en el muro de derecha.](../img/tecnica-05.svg)

**Roles:** Participante, Moderación, Intérprete, Jefatura.

- Participante (lugar 1): Colega sordo, equipo de redes
- Moderación (lugar 3): Tú, facilitas
- Intérprete (lugar 5): Frente a quien interpreta
- Participante (lugar 2, 4, 6, 7): Desarrollo, soporte y quien ejecutó el cambio
- Jefatura (lugar 8): Jefatura

**Situación.** La jefatura dice: «Seamos claros, ella corrió el comando en producción». La persona aludida está en la sala, baja la voz y deja de aportar detalles que nadie más conoce.

| Alternativa | Valoración | Por qué |
|---|---|---|
| Recordar el propósito y preguntar qué hacía posible que ese comando se ejecutara ahí sin aviso. | ✔ Recomendable | Desplaza la atención al sistema, donde están las acciones que previenen la repetición, sin negar lo que ocurrió. |
| Pedir una pausa y conversar con la jefatura antes de continuar. | ≈ Aceptable según el contexto | Sirve si el ambiente ya no permite hablar con franqueza. Tiene el costo de interrumpir y de dejar a la persona aludida esperando. |
| Avanzar al siguiente punto sin comentar para no contradecir a la jefatura. | ✖ Desaconsejable | El equipo entiende que contar errores tiene castigo y el próximo informe llegará incompleto. |
| Reconstruir la línea de tiempo con todos, incluida la persona aludida, partiendo por lo que cada uno veía. | ✔ Recomendable | Pone en común información que solo una persona tiene y muestra que las decisiones se tomaron con lo que se sabía entonces. |

**Para decirlo:**

- «Acá buscamos qué cambiar para que no dependa de que nadie se equivoque.»
- «¿Qué veías en la pantalla en ese momento?»
- «Hablemos de a uno para que la interpretación alcance a seguirnos.»

**Recomendable:**

- Fijar la regla de trabajo antes de empezar.
- Cerrar con acciones, responsables y fecha.

**Desaconsejable:**

- Escribir nombres como causa en el informe.
- Pedir disculpas públicas como cierre de la reunión.

**Variaciones culturales e institucionales.** Un análisis sin culpa no elimina responsabilidades ante dolo o incumplimientos graves, que se tratan por otra vía. En culturas muy jerárquicas conviene acordar la regla con la jefatura antes.

**Accesibilidad.** La intérprete debe quedar frente al colega y con buena luz; él debe poder verla y ver los diagramas. Deja pausas, evita hablar encima y envía el material técnico antes.

**Preguntas de reflexión:**

- ¿Qué se habría perdido si la persona aludida seguía callada?
- ¿Qué acción propuesta depende solo de «tener más cuidado»?

**Rúbrica (0 a 5):** Accesibilidad e inclusión · Respeto por los turnos · Escucha activa · Manejo de desacuerdos · Integridad y respeto por límites.

**Clases:** [B15-C12](../../../01-learning-path/B15/B15-C12.md) · [B27-C11](../../../01-learning-path/B27/B27-C11.md) · [B15-C22](../../../01-learning-path/B15/B15-C22.md)

**Fuentes:**

- Google. Postmortem culture: Learning from failure. Site Reliability Engineering (libro en línea). <https://sre.google/sre-book/postmortem-culture/>
- Milliken, F. J., Morrison, E. W., & Hewlin, P. F. (2003). An exploratory study of employee silence: Issues that employees don't communicate upward and why. Journal of Management Studies, 40(6), 1453–1476. <https://doi.org/10.1111/1467-6486.00387>
- Baron, J., & Hershey, J. C. (1988). Outcome bias in decision evaluation. Journal of Personality and Social Psychology, 54(4), 569–579. <https://doi.org/10.1037/0022-3514.54.4.569>

## tecnica-06 · Prueba en coworking: ruido y entorno caído

**Nivel intermedio** · Perfil: desarrollo frontend · Sector privado

**Contexto.** La empresa ficticia que entrevista arrienda puestos en un coworking. Rindes un ejercicio práctico desde el asiento 1, con el evaluador al otro lado de tu mesa (asiento 3) y gente conversando en la mesa vecina.

**Objetivo.** Avisar a tiempo que las condiciones impiden mostrar tu trabajo y proponer una salida concreta.

![Espacio de 9 por 5 metros, disposición coworking, 6 lugares. Postulante en 1. Evaluador en 3. Participante en 4, 5, 6. Libres: 2. Puerta en el muro de abajo.](../img/tecnica-06.svg)

**Roles:** Postulante, Evaluador, Participante.

- Postulante (lugar 1): Eres tú
- Evaluador (lugar 3): Frente a ti
- Participante (lugar 4, 5, 6): Personas ajenas al proceso

**Situación.** El proyecto de la prueba no levanta en el equipo prestado, perdiste quince de los cuarenta y cinco minutos y apenas oyes al evaluador por una reunión en la mesa de al lado.

| Alternativa | Valoración | Por qué |
|---|---|---|
| Seguir intentando en silencio para no parecer que pones excusas. | ✖ Desaconsejable | El tiempo se va en un problema que no era parte de la prueba y el evaluador puede creer que estás atascado en el ejercicio. |
| Describir el error, mostrar lo que intentaste y preguntar si se ajusta el tiempo o cambia el entorno. | ✔ Recomendable | Separa la falla técnica de tu desempeño y deja constancia. Además muestra cómo diagnosticas, que también es parte del oficio. |
| Ofrecer explicar la solución en pseudocódigo mientras se resuelve el entorno. | ≈ Aceptable según el contexto | Aprovecha el tiempo y mantiene la conversación. Es suficiente solo si el evaluador acepta que eso cuente. |
| Pedir cambiarse a una sala o a otro rincón para poder escuchar las instrucciones. | ✔ Recomendable | Es una solicitud sencilla que mejora la prueba para ambos. Si no hay otro lugar, pide que te repitan o escriban lo importante. |

**Para decirlo:**

- «El proyecto no levanta; este es el mensaje y esto ya probé.»
- «¿Descontamos este rato o seguimos en un editor en línea?»
- «Con la reunión del lado no le escucho bien; ¿podemos movernos?»

**Recomendable:**

- Probar el entorno apenas te sientes.
- Anotar la hora en que empezó la falla.

**Desaconsejable:**

- Instalar programas en el equipo sin autorización.
- Usar tu teléfono para buscar la respuesta sin preguntar si se permite.

**Variaciones culturales e institucionales.** Algunas empresas reagendan sin problema y otras solo extienden unos minutos. Los espacios compartidos tienen reglas de ruido y reserva que el anfitrión conoce mejor que tú.

**Accesibilidad.** Si el ruido ambiente te impide concentrarte o escuchar, pide el cambio como ajuste antes de la fecha; es más fácil reservar una sala que improvisarla.

**Preguntas de reflexión:**

- ¿Cuánto tiempo intentas solo antes de avisar?
- ¿Qué condiciones mínimas pedirías por escrito antes de una prueba?

**Rúbrica (0 a 5):** Preparación · Claridad comunicativa · Adaptación al contexto · Integridad y respeto por límites.

**Clases:** [B15-C04](../../../01-learning-path/B15/B15-C04.md) · [B14-C02](../../../01-learning-path/B14/B14-C02.md) · [B08-C15](../../../01-learning-path/B08/B08-C15.md)

**Fuentes:**

- Behroozi, M., Shirolkar, S., Barik, T., & Parnin, C. (2020). Does stress impact technical interview performance? Proceedings of ESEC/FSE 2020, 481–492. <https://doi.org/10.1145/3368089.3409712>
- W3C Web Accessibility Initiative. Easy checks: A first review of web accessibility. Consultado el 04-12-2026. <https://www.w3.org/WAI/test-evaluate/preliminary/>

## tecnica-07 · Taller eléctrico: te piden saltarte el bloqueo

**Nivel inicial** · Perfil: oficios · Sector privado

**Contexto.** Prueba práctica para mantención eléctrica en una planta de alimentos ficticia. Trabajas de pie junto al banco; la supervisora evalúa sentada junto al banco y el jefe de taller observa de pie a un costado.

**Objetivo.** Defender un paso de seguridad ante la presión por rapidez, explicando qué harías y a quién consultarías.

![Espacio de 6 por 5 metros, disposición separadas, 2 lugares. Evaluador en 2. De pie: Postulante, Observador. Puerta en el muro de abajo.](../img/tecnica-07.svg)

**Roles:** Evaluador, Postulante, Observador.

- Evaluador (lugar 2): Supervisora de mantención
- Postulante (de pie): Tú, junto al banco
- Observador (de pie): Jefe de taller

**Situación.** Antes de intervenir el tablero de práctica empiezas a bloquear y verificar ausencia de tensión. El jefe de taller dice: «Eso acá no lo hacemos para un cambio chico, apúrate».

| Alternativa | Valoración | Por qué |
|---|---|---|
| Explicar que no intervendrás sin verificar, mostrar cómo hacerlo y cuánto toma. | ✔ Recomendable | Es una negativa fundada y concreta. Quien evalúa seguridad suele querer ver precisamente que no cedes ahí. |
| Preguntar cuál es el procedimiento escrito de la planta para este trabajo y seguirlo en lo que exija protección. | ✔ Recomendable | Lleva la discusión a una regla verificable. Si el procedimiento permitiera menos de lo que sabes necesario para no exponerte, dilo igualmente. |
| Hacerlo como te indican para demostrar que te adaptas al equipo. | ✖ Desaconsejable | Te expones a un daño grave y muestras que la seguridad depende de quién esté mirando. Ningún puesto compensa ese riesgo. |

**Para decirlo:**

- «No voy a intervenir sin comprobar que no hay tensión; son un par de minutos.»
- «¿Me indica el procedimiento de la planta para bloquear este tablero?»
- «Si hay apuro, avisemos a producción el tiempo real que necesito.»

**Recomendable:**

- Nombrar el riesgo concreto y no una regla de memoria.
- Mantener las manos fuera mientras se discute.

**Desaconsejable:**

- Discutir sobre quién sabe más.
- Simular la verificación sin hacerla.

**Variaciones culturales e institucionales.** Cada empresa tiene permisos y procedimientos propios, y hay trabajos que exigen autorización habilitante. A veces la instrucción apurada es parte de la prueba; no puedes saberlo, así que responde como si fuera real.

**Accesibilidad.** En un taller ruidoso, confirma las instrucciones críticas mirando a quien habla y repitiéndolas; pide señales visuales o instrucciones escritas si usas protección auditiva o audífonos.

**Preguntas de reflexión:**

- ¿Qué harías si, ya contratado, esto ocurre en tu primera semana?
- ¿Cómo se dice que no sin cerrar la conversación?

**Rúbrica (0 a 5):** Integridad y respeto por límites · Claridad comunicativa · Preparación · Adaptación al contexto.

**Clases:** [B14-C11](../../../01-learning-path/B14/B14-C11.md) · [B25-C03](../../../01-learning-path/B25/B25-C03.md) · [B16-C04](../../../01-learning-path/B16/B16-C04.md)

**Fuentes:**

- Chile. Decreto 44, reglamento sobre gestión preventiva de los riesgos laborales (publicado el 27-07-2024, vigente desde el 01-02-2025), arts. 13, 15, 16 y 18. Impresión de LeyChile generada el 22-01-2025, alojada por la Subsecretaría de Previsión Social. Consultada el 07-12-2026. <https://previsionsocial.gob.cl/wp-content/uploads/2025/01/Decreto-44_27-JUL-2024.pdf>
- Health and Safety Executive (Reino Unido). New to the job: health and safety (actualizada el 01-11-2024). Leída mediante resumen de herramienta el 07-12-2026. <https://www.hse.gov.uk/vulnerable-workers/new-to-the-job.htm>

## tecnica-08 · Defensa de datos: tu indicador no cuadra

**Nivel avanzado** · Perfil: gestión de datos · Sector público

**Contexto.** Etapa de defensa oral en el concurso de una agencia pública ficticia de estadísticas locales. Expones tu ejercicio desde el asiento 2, con la comisión de tres personas al otro lado de la mesa.

**Objetivo.** Reconocer una inconsistencia detectada por la comisión, explicar su efecto y cómo la verificarías, sin improvisar una justificación.

![Espacio de 6 por 5 metros, disposición rectangular, 6 lugares. Postulante en 2. Evaluador en 4, 6. Preside en 5. Libres: 1, 3. Puerta en el muro de derecha.](../img/tecnica-08.svg)

**Roles:** Evaluador, Preside, Postulante.

- Evaluador (lugar 4, 6): Especialistas de la comisión
- Preside (lugar 5): Preside
- Postulante (lugar 2): Eres tú

**Situación.** Una integrante hace notar que la suma de las comunas de tu tabla no coincide con el total regional del resumen. Lo revisas y tiene razón; no sabes todavía por qué.

| Alternativa | Valoración | Por qué |
|---|---|---|
| Explicar que seguramente es un redondeo y continuar. | ✖ Desaconsejable | La diferencia puede ser un duplicado o un filtro mal puesto. Afirmar una causa no verificada afecta más la confianza que el error. |
| Confirmar la diferencia, decir qué conclusiones quedan en duda y cómo la rastrearías. | ✔ Recomendable | Muestra control de calidad y honestidad sobre el alcance. La comisión puede evaluar tu método aunque el número esté mal. |
| Pedir un minuto para revisar la planilla antes de responder. | ≈ Aceptable según el contexto | Es razonable si las reglas de la etapa lo permiten y hay tiempo. Si no encuentras la causa, igual debes decir qué queda pendiente. |

**Para decirlo:**

- «Tiene razón: la suma no coincide. No tengo identificada la causa.»
- «Revisaría primero registros sin comuna y duplicados, en ese orden.»
- «La tendencia podría mantenerse, pero no la afirmaría hasta cuadrar las cifras.»

**Recomendable:**

- Agradecer la observación sin exagerar.
- Distinguir qué parte del análisis no depende del total.

**Desaconsejable:**

- Cambiar la cifra de memoria durante la defensa.
- Insinuar que los datos entregados estaban mal sin haberlo comprobado.

**Variaciones culturales e institucionales.** Las bases pueden fijar tiempos estrictos, impedir material adicional o no permitir repreguntas. Revisa las del concurso al que postulas y consulta por los canales oficiales.

**Accesibilidad.** Si necesitas la tabla ampliada o en un archivo navegable con teclado, solicítalo antes por el canal de ajustes indicado en las bases.

**Preguntas de reflexión:**

- ¿Qué control habrías hecho antes de entregar?
- ¿Cómo cuentas un error propio sin quedarte pegado en él?

**Rúbrica (0 a 5):** Integridad y respeto por límites · Calidad de las evidencias profesionales · Claridad comunicativa · Capacidad de pedir aclaraciones.

**Clases:** [B14-C07](../../../01-learning-path/B14/B14-C07.md) · [B14-C12](../../../01-learning-path/B14/B14-C12.md) · [B15-C18](../../../01-learning-path/B15/B15-C18.md)

**Fuentes:**

- Chile. Decreto 69 (Hacienda), Reglamento sobre concursos del Estatuto Administrativo, publicado el 14-08-2004. BCN LeyChile. Consultado el 04-12-2026. <https://www.bcn.cl/leychile/navegar?idNorma=229098>
- Ford, D., Barik, T., Rand-Pickett, L., & Parnin, C. (2017). The tech-talk balance: What technical interviewers expect from technical candidates. IEEE/ACM CHASE 2017, 43–48. <https://doi.org/10.1109/CHASE.2017.8>

## tecnica-09 · Incidente en vivo: todos hablan a la vez

**Nivel integrador** · Perfil: soporte TI · Sector mixto

**Contexto.** Se cayó el sistema de atención de una empresa ficticia que presta servicio a un municipio ficticio. Diez personas en mesa en T; eres de primer nivel de soporte (asiento 5) y tienes los reportes de usuarios.

**Objetivo.** Hacer llegar un dato decisivo a quien coordina, en pocas palabras y por el turno correcto.

![Espacio de 9 por 7 metros, disposición t, 10 lugares. Jefatura en 1. Moderación en 2. Contraparte / cliente en 3. Participante en 4, 6, 7, 8, 9, 10. Colega / equipo en 5. De pie: Secretaría / actas. Puerta en el muro de izquierda.](../img/tecnica-09.svg)

**Roles:** Moderación, Jefatura, Contraparte / cliente, Colega / equipo, Participante, Secretaría / actas.

- Moderación (lugar 2): Coordina el incidente
- Jefatura (lugar 1): Jefatura TI
- Contraparte / cliente (lugar 3): Contraparte municipal
- Colega / equipo (lugar 5): Tú, soporte
- Participante (lugar 4, 6, 7, 8, 9, 10): Redes, base de datos, desarrollo y comunicaciones
- Secretaría / actas (de pie): Lleva la bitácora

**Situación.** El equipo discute si el problema es la base de datos. Tú sabes que las fallas empezaron solo en las sucursales con una actualización de red de anoche, pero nadie te ha preguntado y hay cuatro personas hablando.

| Alternativa | Valoración | Por qué |
|---|---|---|
| Esperar a que termine la discusión para contarlo con calma. | ✖ Desaconsejable | El dato puede ahorrar una hora de trabajo en la dirección equivocada. En un incidente, la oportunidad pesa más que la prolijidad. |
| Pedir la palabra a quien coordina y decir hecho, alcance y hora en dos frases. | ✔ Recomendable | Respeta el mando del incidente y entrega algo accionable. Después ofreces el detalle si lo piden. |
| Escribirlo en el canal del incidente y avisar en voz alta que está ahí. | ≈ Aceptable según el contexto | Deja registro con hora y evita interrumpir largo. Solo funciona si alguien está leyendo el canal, por eso conviene el aviso verbal. |
| Decírselo en voz baja a la persona de redes para que ella lo evalúe. | ≈ Aceptable según el contexto | Puede ser rápido, pero quien coordina queda sin saberlo y la hipótesis no entra a la bitácora. |

**Para decirlo:**

- «Dato nuevo: solo fallan las sucursales actualizadas anoche; la primera llamada fue a las 8:10.»
- «No sé la causa; sí sé dónde no está fallando.»
- «Lo dejo anotado en el canal con los números de ticket.»

**Recomendable:**

- Hablar en términos observables y con hora.
- Aceptar que quien coordina decida qué se investiga primero.

**Desaconsejable:**

- Hacer cambios en producción por tu cuenta.
- Prometer un plazo de solución a la contraparte.

**Variaciones culturales e institucionales.** No todos los equipos definen quién coordina; si nadie lo hace, proponer una persona para ese rol puede ser el aporte más útil. Con clientes presentes, acuerda qué se comenta delante de ellos.

**Accesibilidad.** En salas con muchas voces, un canal escrito con las decisiones ayuda a quien tiene pérdida auditiva, procesa mejor leyendo o se suma tarde.

**Preguntas de reflexión:**

- ¿Qué te frena al hablar cuando eres la persona de menor cargo?
- ¿Cómo resumirías tu dato si solo tuvieras diez palabras?

**Rúbrica (0 a 5):** Respeto por los turnos · Claridad comunicativa · Pertinencia de las intervenciones · Calidad de las evidencias profesionales · Adaptación al contexto.

**Clases:** [B15-C07](../../../01-learning-path/B15/B15-C07.md) · [B15-C12](../../../01-learning-path/B15/B15-C12.md) · [B10-C01](../../../01-learning-path/B10/B10-C01.md)

**Fuentes:**

- Stribblehill, A. (2016). Managing incidents. En B. Beyer, C. Jones, J. Petoff y N. R. Murphy (Eds.), Site reliability engineering. O'Reilly. <https://sre.google/sre-book/managing-incidents/>
- Nelson, A., Rekhi, S., Souppaya, M., & Scarfone, K. (2025). Incident response recommendations and considerations for cybersecurity risk management: A CSF 2.0 community profile (NIST SP 800-61 Rev. 3). National Institute of Standards and Technology. <https://doi.org/10.6028/NIST.SP.800-61r3>
- Morrison, E. W. (2014). Employee voice and silence. Annual Review of Organizational Psychology and Organizational Behavior, 1, 173–197. <https://doi.org/10.1146/annurev-orgpsych-031413-091328>

---

[← Reuniones con autoridades](autoridades.md) · [📐 Atlas](../README.md) · [🗺️ Malla](../../../01-learning-path/README.md) · [🏠 Portada](../../../README.md) · [Negociaciones →](negociacion.md)
