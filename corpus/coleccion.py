"""Colección curada para la herramienta de similitud.

La colección combina poemas de dominio público, canciones de tradición oral y
recetas y notas redactadas para esta evidencia.
"""

TEXTOS = [
    {
        "id": "becquer_golondrinas",
        "titulo": "Rima LIII. Volverán las oscuras golondrinas",
        "autor": "Gustavo Adolfo Bécquer",
        "tipo": "poema",
        "texto": """Volverán las oscuras golondrinas en tu balcón sus nidos a colgar, y otra vez con el ala a sus cristales jugando llamarán. Pero aquellas que el vuelo refrenaban tu hermosura y mi dicha a contemplar, aquellas que aprendieron nuestros nombres, esas no volverán. Volverán las tupidas madreselvas de tu jardín las tapias a escalar, y otra vez a la tarde aún más hermosas sus flores se abrirán. Pero aquellas cuajadas de rocío cuyas gotas mirábamos temblar y caer como lágrimas del día, esas no volverán. Volverán del amor en tus oídos las palabras ardientes a sonar. Tu corazón de su profundo sueño tal vez despertará. Pero mudo y absorto y de rodillas, como se adora a Dios ante su altar, como yo te he querido, desengáñate, así no te querrán.""",
    },
    {
        "id": "becquer_arpa",
        "titulo": "Rima VII. El arpa",
        "autor": "Gustavo Adolfo Bécquer",
        "tipo": "poema",
        "texto": """Del salón en el ángulo oscuro, de su dueña tal vez olvidada, silenciosa y cubierta de polvo veíase el arpa. Cuánta nota dormía en sus cuerdas como el pájaro duerme en las ramas, esperando la mano de nieve que sabe arrancarlas. Ay, pensé, cuántas veces el genio así duerme en el fondo del alma, y una voz, como Lázaro, espera que le diga: levántate y anda.""",
    },
    {
        "id": "becquer_poesia",
        "titulo": "Rima XXI. Poesía eres tú",
        "autor": "Gustavo Adolfo Bécquer",
        "tipo": "poema",
        "texto": """¿Qué es poesía?, dices mientras clavas en mi pupila tu pupila azul. ¿Qué es poesía? ¿Y tú me lo preguntas? Poesía eres tú.""",
    },
    {
        "id": "becquer_beso",
        "titulo": "Rima XXIII. Por una mirada, un mundo",
        "autor": "Gustavo Adolfo Bécquer",
        "tipo": "poema",
        "texto": """Por una mirada, un mundo. Por una sonrisa, un cielo. Por un beso yo no sé qué te diera por un beso.""",
    },
    {
        "id": "becquer_ardiente",
        "titulo": "Rima XI. Yo soy ardiente",
        "autor": "Gustavo Adolfo Bécquer",
        "tipo": "poema",
        "texto": """Yo soy ardiente, yo soy morena, yo soy el símbolo de la pasión. De ansia de goces mi alma está llena. ¿A mí me buscas? No es a ti, no. Mi frente es pálida, mis trenzas de oro. Puedo brindarte dichas sin fin. Yo de ternura guardo un tesoro. ¿A mí me llamas? No, no es a ti. Yo soy un sueño, un imposible, vano fantasma de niebla y luz. Soy incorpórea, soy intangible. No puedo amarte. Oh, ven, ven tú.""",
    },
    {
        "id": "dario_fatal",
        "titulo": "Lo fatal",
        "autor": "Rubén Darío",
        "tipo": "poema",
        "texto": """Dichoso el árbol, que es apenas sensitivo, y más la piedra dura porque esa ya no siente, pues no hay dolor más grande que el dolor de ser vivo, ni mayor pesadumbre que la vida consciente. Ser, y no saber nada, y ser sin rumbo cierto, y el temor de haber sido y un futuro terror. Y el espanto seguro de estar mañana muerto, y sufrir por la vida y por la sombra y por lo que no conocemos y apenas sospechamos. Y la carne que tienta con sus frescos racimos, y la tumba que aguarda con sus fúnebres ramos. Y no saber adónde vamos, ni de dónde venimos.""",
    },
    {
        "id": "nervo_paz",
        "titulo": "En paz",
        "autor": "Amado Nervo",
        "tipo": "poema",
        "texto": """Muy cerca de mi ocaso, yo te bendigo, vida, porque nunca me diste ni esperanza fallida, ni trabajos injustos, ni pena inmerecida. Porque veo al final de mi rudo camino que yo fui el arquitecto de mi propio destino. Si extraje las mieles o la hiel de las cosas, fue porque en ellas puse hiel o mieles sabrosas. Cuando planté rosales, coseché siempre rosas. Cierto, a mis lozanías va a seguir el invierno, mas tú no me dijiste que mayo fuese eterno. Hallé sin duda largas las noches de mis penas, mas no me prometiste tan solo noches buenas, y en cambio tuve algunas santamente serenas. Amé, fui amado, el sol acarició mi faz. Vida, nada me debes. Vida, estamos en paz.""",
    },
    {
        "id": "gutierrez_entonces",
        "titulo": "Para entonces",
        "autor": "Manuel Gutiérrez Nájera",
        "tipo": "poema",
        "texto": """Quiero morir cuando decline el día, en alta mar y con la cara al cielo, donde parezca un sueño la agonía y el alma un ave que remonta el vuelo. No escuchar en los últimos instantes, ya con el cielo y con la mar a solas, más voces ni plegarias sollozantes que el majestuoso tumbo de las olas. Morir cuando la luz triste retira sus áureas redes de la onda verde, y ser como ese sol que lento expira: algo muy luminoso que se pierde. Morir, y joven, antes que destruya el tiempo aleve la gentil corona, cuando la vida dice aún soy tuya, aunque sepamos bien que nos traiciona.""",
    },
    {
        "id": "marti_rosa",
        "titulo": "Cultivo una rosa blanca",
        "autor": "José Martí",
        "tipo": "poema",
        "texto": """Cultivo una rosa blanca, en julio como en enero, para el amigo sincero que me da su mano franca. Y para el cruel que me arranca el corazón con que vivo, cardo ni ortiga cultivo. Cultivo una rosa blanca.""",
    },
    {
        "id": "marti_sincero",
        "titulo": "Yo soy un hombre sincero",
        "autor": "José Martí",
        "tipo": "poema",
        "texto": """Yo soy un hombre sincero de donde crece la palma, y antes de morirme quiero echar mis versos del alma. Yo vengo de todas partes, y hacia todas partes voy. Arte soy entre las artes, en los montes, monte soy. Yo sé los nombres extraños de las yerbas y las flores, y de mortales engaños, y de sublimes dolores. He visto en la noche oscura llover sobre mi cabeza los rayos de lumbre pura de la divina belleza.""",
    },
    {
        "id": "sorjuana_necios",
        "titulo": "Hombres necios que acusáis",
        "autor": "Sor Juana Inés de la Cruz",
        "tipo": "poema",
        "texto": """Hombres necios que acusáis a la mujer sin razón, sin ver que sois la ocasión de lo mismo que culpáis. Si con ansia sin igual solicitáis su desdén, ¿por qué queréis que obren bien si las incitáis al mal? Combatís su resistencia y luego, con gravedad, decís que fue liviandad lo que hizo la diligencia. Parecer quiere el denuedo de vuestro parecer loco, al niño que pone el coco y luego le tiene miedo.""",
    },
    {
        "id": "cielito",
        "titulo": "Cielito lindo",
        "autor": "Canción tradicional mexicana",
        "tipo": "canción",
        "texto": """De la Sierra Morena, cielito lindo, vienen bajando un par de ojitos negros, cielito lindo, de contrabando. Ay, ay, ay, ay, canta y no llores, porque cantando se alegran, cielito lindo, los corazones. Ese lunar que tienes, cielito lindo, junto a la boca, no se lo des a nadie, cielito lindo, que a mí me toca. Ay, ay, ay, ay, canta y no llores, porque cantando se alegran, cielito lindo, los corazones.""",
    },
    {
        "id": "mananitas",
        "titulo": "Las mañanitas",
        "autor": "Canción tradicional mexicana",
        "tipo": "canción",
        "texto": """Estas son las mañanitas que cantaba el rey David. Hoy por ser día de tu santo te las cantamos a ti. Despierta, mi bien, despierta, mira que ya amaneció. Ya los pajarillos cantan, la luna ya se metió. Qué linda está la mañana en que vengo a saludarte. Venimos todos con gusto y placer a felicitarte. El día en que tú naciste nacieron todas las flores. En la pila del bautismo cantaron los ruiseñores.""",
    },
    {
        "id": "llorona",
        "titulo": "La Llorona",
        "autor": "Canción tradicional mexicana",
        "tipo": "canción",
        "texto": """Salías del templo un día, Llorona, cuando al pasar yo te vi. Hermoso huipil llevabas, Llorona, que la Virgen te creí. Ay de mí, Llorona, Llorona, Llorona de ayer y hoy. Ayer maravilla fui, Llorona, y ahora ni sombra soy. Todos me dicen el negro, Llorona, negro pero cariñoso. Yo soy como el chile verde, Llorona, picante pero sabroso. Si porque te quiero quieres, Llorona, tú también me has de querer. Yo te quiero y no lo niego, Llorona, aunque me cueste llorar.""",
    },
    {
        "id": "cucaracha",
        "titulo": "La cucaracha",
        "autor": "Canción tradicional mexicana",
        "tipo": "canción",
        "texto": """La cucaracha, la cucaracha, ya no puede caminar, porque no tiene, porque le falta, una pata de atrás. Las muchachas mexicanas son lindas como una flor. Una cosa me da risa: Pancho Villa sin camisa. Ya se van los maderistas porque vienen los carrancistas. La cucaracha, la cucaracha, ya no quiere caminar, porque le falta, porque no tiene, la patita principal.""",
    },
    {
        "id": "guacamole",
        "titulo": "Guacamole de molcajete",
        "autor": "Receta de muestra",
        "tipo": "receta",
        "texto": """Parte dos aguacates maduros y machácalos en el molcajete con una pizca de sal. Agrega un jitomate picado, un cuarto de cebolla blanca y una rama de cilantro fresco. Incorpora el jugo de un limón para que la pasta no se oscurezca. Prueba la sal y sirve de inmediato con totopos. Si el aguacate está verde, el guacamole queda duro y poco cremoso.""",
    },
    {
        "id": "salsa_verde",
        "titulo": "Salsa verde cocida",
        "autor": "Receta de muestra",
        "tipo": "receta",
        "texto": """Hierve seis tomates verdes con un diente de ajo y un trozo de cebolla hasta que cambien de color. Muele la mezcla con dos chiles serranos y cilantro. Agrega sal y un chorrito del agua de cocción hasta lograr una salsa ligera. Sirve la salsa verde con tacos, huevos o carne asada. Si omites el chile, el sabor queda ácido y poco picante.""",
    },
    {
        "id": "chilaquiles",
        "titulo": "Chilaquiles verdes",
        "autor": "Receta de muestra",
        "tipo": "receta",
        "texto": """Fríe tortillas cortadas en triángulos hasta que estén crujientes. Baña los totopos en salsa verde caliente y mezcla solo un minuto para que no se deshagan. Sirve con crema, queso fresco, cebolla en rodajas y un huevo estrellado. Acompaña con frijoles refritos. Si la salsa está muy espesa, aclara con un poco de caldo.""",
    },
    {
        "id": "arroz",
        "titulo": "Arroz rojo",
        "autor": "Receta de muestra",
        "tipo": "receta",
        "texto": """Sofríe una taza de arroz con ajo y un cuarto de cebolla hasta que los granos se vean blancos. Agrega dos jitomates molidos y cocina hasta que el líquido se consuma. Vierte dos tazas de caldo caliente, sal y una hoja de laurel. Tapa y cocina a fuego bajo unos dieciocho minutos. Deja reposar el arroz cinco minutos antes de soltarlo con un tenedor.""",
    },
    {
        "id": "pozole",
        "titulo": "Pozole rojo",
        "autor": "Receta de muestra",
        "tipo": "receta",
        "texto": """Cuece maíz cacahuazintle con cal hasta que el grano florezca, y enjuágalo. Hierve carne de cerdo con sal, ajo y cebolla hasta que esté suave. Muele chiles guajillo y ancho remojados, cuela el chile y fríelo un momento. Incorpora el chile al caldo y agrega el maíz. Sirve el pozole con lechuga, rábano, orégano, limón y tostadas.""",
    },
    {
        "id": "cafe",
        "titulo": "Café de olla",
        "autor": "Receta de muestra",
        "tipo": "receta",
        "texto": """Hierve agua en una olla de barro con una raja de canela y piloncillo al gusto. Cuando el piloncillo se disuelva, agrega café molido de grano grueso y retira del fuego. Tapa y deja reposar cinco minutos. Cuela el café y sírvelo muy caliente, sin leche. Si hierve demasiado después de agregar el café, la bebida queda amarga.""",
    },
    {
        "id": "jamaica",
        "titulo": "Agua de jamaica",
        "autor": "Receta de muestra",
        "tipo": "receta",
        "texto": """Enjuaga una taza de flores de jamaica y hiérvelas diez minutos en un litro de agua. Cuela el líquido y desecha las flores. Endulza con azúcar mientras la infusión está tibia y agrega otro litro de agua fría. Refrigera y sirve con hielo. Si dejas las flores demasiado tiempo, el agua queda turbia y muy ácida.""",
    },
    {
        "id": "nota_lectura",
        "titulo": "Nota: leer en voz alta",
        "autor": "Texto de muestra",
        "tipo": "nota",
        "texto": """Una biblioteca escolar abrió un taller de lectura en voz alta para estudiantes de primer año. Cada viernes eligen un poema corto y lo comentan sin calificar la dicción. El objetivo es distinguir el tema del texto de las palabras que se repiten. Las maestras reportan que el grupo participa más cuando el poema cabe en una página. El taller no sustituye la clase de literatura.""",
    },
    {
        "id": "nota_metro",
        "titulo": "Nota: tiempo de transbordo",
        "autor": "Texto de muestra",
        "tipo": "nota",
        "texto": """Un grupo de estudiantes midió el tiempo de viaje en una red de metro. Modelaron cada estación con una línea distinta como un nodo diferente. Un transbordo se representó como una arista de cuatro minutos. El camino más corto se calculó con el algoritmo de Dijkstra porque los tiempos no son negativos. El reporte separa el tiempo a bordo del tiempo caminado entre andenes.""",
    },
    {
        "id": "garcilaso_soneto_23",
        "titulo": "Soneto XXIII. En tanto que de rosa y azucena",
        "autor": "Garcilaso de la Vega (1501-1536)",
        "tipo": "poema",
        "texto": """En tanto que de rosa y azucena
se muestra la color en vuestro gesto,
y que vuestro mirar ardiente, honesto,
enciende al corazón y lo refrena;
y en tanto que el cabello, que en la vena
del oro se escogió, con vuelo presto
por el hermoso cuello blanco, enhiesto,
el viento mueve, esparce y desordena:
coged de vuestra alegre primavera
el dulce fruto, antes que el tiempo airado
cubra de nieve la hermosa cumbre.
Marchitará la rosa el viento helado,
todo lo mudará la edad ligera
por no hacer mudanza en su costumbre.""",
    },
    {
        "id": "sorjuana_engano_colorido",
        "titulo": "Este que ves, engaño colorido",
        "autor": "Sor Juana Inés de la Cruz (1648-1695)",
        "tipo": "poema",
        "texto": """Este que ves, engaño colorido,
que del arte ostentando los primores,
con falsos silogismos de colores
es cauteloso engaño del sentido;
éste, en quien la lisonja ha pretendido
excusar de los años los horrores,
y venciendo del tiempo los rigores
triunfar de la vejez y del olvido,
es un vano artificio del cuidado,
es una flor al viento delicada,
es un resguardo inútil para el hado:
es una necia diligencia errada,
es un afán caduco y, bien mirado,
es cadáver, es polvo, es sombra, es nada.""",
    },
    {
        "id": "quevedo_una_nariz",
        "titulo": "A una nariz",
        "autor": "Francisco de Quevedo (1580-1645)",
        "tipo": "poema",
        "texto": """Érase un hombre a una nariz pegado,
érase una nariz superlativa,
érase una alquitara medio viva,
érase un peje espada mal barbado;
era un reloj de sol mal encarado,
érase un elefante boca arriba,
érase una nariz sayón y escriba,
un Ovidio Nasón mal narigado.
Érase el espolón de una galera,
érase una pirámide de Egipto,
las doce Tribus de narices era;
érase un naricísimo infinito,
muchísimo nariz, nariz tan fiera
que en la cara de Anás fuera delito.""",
    },
    {
        "id": "cancion_arroz_con_leche",
        "titulo": "Arroz con leche",
        "autor": "Canción infantil anónima de tradición oral hispánica",
        "tipo": "canción",
        "texto": """Arroz con leche,
me quiero casar
con una señorita
de San Nicolás.
Que sepa coser,
que sepa bordar,
que sepa abrir la puerta
para ir a jugar.
Con ésta sí,
con ésta no,
con esta señorita
me caso yo.""",
    },
    {
        "id": "cancion_vibora_mar",
        "titulo": "A la víbora de la mar",
        "autor": "Canción infantil mexicana anónima de tradición oral",
        "tipo": "canción",
        "texto": """A la víbora, víbora de la mar,
de la mar, por aquí pueden pasar.
Los de adelante corren mucho,
y los de atrás se quedarán,
tras, tras, tras, tras.

Una mexicana que fruta vendía,
ciruela, chabacano, melón o sandía.
Verbena, verbena, jardín de matatena.
Campanita de oro, déjame pasar
con todos mis hijos menos el de atrás,
tras, tras, tras, tras.""",
    },
    {
        "id": "cancion_aserrin_aserran",
        "titulo": "Aserrín, aserrán",
        "autor": "Canción infantil anónima de tradición oral hispánica",
        "tipo": "canción",
        "texto": """Aserrín, aserrán,
los maderos de San Juan,
piden pan, no les dan;
piden queso, les dan hueso,
y les cortan el pescuezo.""",
    },
    {
        "id": "receta_calabacitas_elote",
        "titulo": "Calabacitas con elote y epazote",
        "autor": "Receta original",
        "tipo": "receta",
        "texto": """Corta en cubos tres calabacitas y desgrana una mazorca de elote. Sofríe media cebolla picada en una cucharada de aceite; añade el elote y cocina cinco minutos con un chorrito de agua. Incorpora las calabacitas, una ramita de epazote y sal. Tapa y cocina hasta que estén tiernas, pero aún firmes. Sirve como guarnición o relleno de tortillas.""",
    },
    {
        "id": "receta_sopa_lentejas",
        "titulo": "Sopa casera de lentejas",
        "autor": "Receta original",
        "tipo": "receta",
        "texto": """Enjuaga una taza de lentejas y ponlas en una olla con cinco tazas de agua, un trozo de cebolla y una hoja de laurel. Cuando hiervan, baja el fuego y cocina hasta que empiecen a suavizarse. Agrega una zanahoria en cubos y un jitomate picado; sazona con sal y termina la cocción. Retira el laurel y sirve con unas gotas de limón.""",
    },
    {
        "id": "receta_tostadas_hongos",
        "titulo": "Tostadas de hongos al comal",
        "autor": "Receta original",
        "tipo": "receta",
        "texto": """Limpia y rebana dos tazas de hongos. Saltéalos con ajo picado y una cucharadita de aceite hasta que suelten su jugo; agrega sal y una pizca de orégano. Calienta tortillas en el comal hasta que queden tostadas y úntalas con frijoles refritos. Reparte los hongos encima y acompaña con lechuga, salsa y unas gotas de limón.""",
    },
    {
        "id": "nota_azotea",
        "titulo": "Nota: cuidar un huerto en la azotea",
        "autor": "Texto original",
        "tipo": "nota",
        "texto": """Un huerto pequeño puede prosperar en recipientes siempre que tengan orificios para drenar el exceso de agua. Antes de sembrar, conviene observar cuántas horas de sol recibe cada rincón y elegir plantas adecuadas para esa luz. Regar por la mañana reduce la evaporación en días calurosos. Las hojas secas pueden convertirse en composta si se mantienen aireadas y sin residuos grasos.""",
    },
    {
        "id": "nota_biblioteca",
        "titulo": "Nota: intercambio de libros del barrio",
        "autor": "Texto original",
        "tipo": "nota",
        "texto": """En la plaza del barrio, una mesa de intercambio invita a dejar un libro y llevarse otro. Las personas organizadoras separan los ejemplares por tema y anotan cuáles necesitan reparación. No hace falta que cada visitante entregue un título para participar; la prioridad es que los libros circulen y encuentren nuevos lectores. Al cierre, el grupo guarda la mesa y comparte una lista de recomendaciones.""",
    },
    {
        "id": "nota_cielo",
        "titulo": "Nota: observar el cielo nocturno",
        "autor": "Texto original",
        "tipo": "nota",
        "texto": """Para reconocer algunas constelaciones no se necesita un telescopio: basta buscar un lugar oscuro y dejar que los ojos se acostumbren unos minutos. Un mapa celeste ayuda a ubicar estrellas brillantes, aunque su posición cambia con la hora y la estación. Conviene evitar luces intensas y consultar el pronóstico antes de salir. La observación paciente también permite notar nubes y cambios del clima.""",
    },
    {
        "id": "nota_bici",
        "titulo": "Nota: revisar la bicicleta antes de salir",
        "autor": "Texto original",
        "tipo": "nota",
        "texto": """Antes de un recorrido, una revisión breve puede prevenir contratiempos: comprueba que las llantas tengan presión suficiente, que los frenos respondan y que la cadena esté limpia. Ajusta el asiento para pedalear con comodidad y lleva luces si regresarás al anochecer. En trayectos nuevos, consulta una ruta tranquila y avisa a alguien cuál será tu destino.""",
    },
]
