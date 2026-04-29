Servicios web libres de la Sede
Electrónica del Catastro.
Versión 2. 6
CONTROL DE CAMBIOS EN EL DOCUMENTO

VERSIÓN MOTIVO DEL CAMBIO FECHA
1.
Se separan los documentos de ayuda de servicios web. Creación de
un documento único para los servicios web libres.
13 - 01 - 2014
2.
Se migran los servicios libres de tecnología ASMX a WCF
permitiendo operaciones SOAP y REST (GET y POST).
27 - 10 - 2022
2.1 Se incluyen respuestas en formato JSON (Apartado 2.3.2) 28 - 12 - 2022
2.
Se incluye la etiqueta la <dtip> Denominación de tipología (Apartado
2.1.5)
23 - 06 - 2023
2.3 Se incluye el anexo III Ejemplos de uso. 04 - 12 - 2023
2.
Se modifican los enlaces al nuevo dominio
http://www.catastro.hacienda.gob.es
22 - 05 - 2024
2.
Se ofrece la información de la finca en los datos de un inmueble
(Apartado 2.1.5, 2.1.6 y 2.1.7)
09 - 10 - 2025
2.
Se incluye la información de códigos INE en el listado de vías
(Apartado 2.1.3)
01 - 12 - 2025
Tabla de contenido
1 Introducción
2 Servicios que proporcionan datos catastrales no protegidos
2.1 Servicio de callejero y datos catastrales no protegidos.
2.1.1 Listado de PROVINCIAS
2.1.2 Listado de MUNICIPIOS de una provincia
2.1.3 Listado de VÍAS de un municipio
2.1.4 Listado de los NÚMEROS de una vía............................................................................
por su localización. 2.1.5 Consulta de DATOS CATASTRALES NO PROTEGIDOS de un inmueble identificado
por su Referencia Catastral. 2.1.6 Consulta de DATOS CATASTRALES NO PROTEGIDOS de un inmueble identificado
por polígono-parcela. 2.1.7 Consulta de DATOS CATASTRALES NO PROTEGIDOS de un inmueble identificado
2.2 Servicio de coordenadas.
2.2.1 Localización de referencia catastral por coordenadas X,Y.
2.2.2 Localización de coordenadas X,Y por referencia catastral.
2.2.3 Localización de referencias catastrales por proximidad a coordenadas X,Y.
2.3 Invocación de los servicios.
2.3.1 Introducción
2.3.2 Formato de salida JSON
2.3.3 Servicios de callejero y datos catastrales no protegidos.
2.3.4 Servicio de coordenadas..............................................................................................
Anexo I Errores en servicios web.
Anexo II Tipos de vía
3 Anexo III : Ejemplos
1 Introducción
Este documento describe los servicios web basados en el estándar SOAP (Simple

Object Access Protocol) en su versión 1.1 (http://www.w3.org/TR/2000/NOTE-SOAP-

20000508 ), que proporciona la Dirección General del Catastro a través de la sede

electrónica con información catastral no protegida y que por tanto pueden ser

accedidos por cualquier ciudadano.

Como novedad, dichos servicios se han migrado a tecnología WCF ( Windows

Communication Foundation ) permitiendo además su uso a través del protocolo HTTP

mediante REST ( Representational state transfer) con operaciones GET y POST

Los esquemas XML que definen los mensajes de respuesta de los servicios web

definidos en este documento siempre contienen campos para informar de potenciales

errores en el procesamiento de las peticiones. Esta información contiene un código y

una descripción del error. En el Anexo I de este documento se pueden encontrar los

errores generados para los diferentes servicios.

2 Servicios que proporcionan datos catastrales no protegidos
Estos servicios pueden ser invocados por cualquier ciudadano. Se han separado en

dos bloques (correspondientes a dos servicios web, con un conjunto de métodos

asociados a cada uno que proporcionan un conjunto de funcionalidades):

Callejero y datos catastrales no protegidos.
Conversor de coordenadas.
A continuación se van a describir estos servicios, con los parámetros de entrada,

salida y comportamiento. Posteriormente se describe cómo se pueden invocar estos

servicios.

2.1 Servicio de callejero y datos catastrales no protegidos.
Proporciona funcionalidades para acceder al callejero catastral (provincias,

municipios, calles, números) y a los datos no protegidos de los inmuebles (todos

excepto titularidad y valor). El acceso a este servicio se puede realizar en base a

denominaciones (de municipio, vía) o en base a los códigos de los mismos. Para ello

se han definido dos servicios web en los que la diferencia son los parámetros de

entrada, mientras que los formatos de salida son los mismos para uno y otro.

Estos servicios tienen una serie de parámetros de entrada y devuelven un XML con

la información solicitada o, en su caso, un código de error. Todos los esquemas de

los ficheros XML de respuesta están accesibles desde la página:

http://www.catastro.hacienda.gob.es/ws/esquemas.htm

2.1.1 Listado de PROVINCIAS
Proporciona un listado de todas las provincias españolas en las que tiene competencia

la Dirección general del Catastro.

Parámetros de entrada.

Ninguno

Formato de salida

El formato de salida se especifica en el esquema:

http://www.catastro.hacienda.gob.es/ws/esquemas/consulta_provinciero.xsd

<consulta_provinciero>
CABECERA
NÚMERO DE ITEMS DEVUELTOS EN LA LISTA PROVINCIAS

LISTA DE PROVINCIAS
PROVINCIA
CÓDIGO INE DE LA PROVINCIA
NOMBRE DE LA PROVINCIA

2.1.2 Listado de MUNICIPIOS de una provincia
Acceso por denominaciones:

Proporciona un listado de todos los nombres de los municipios de una provincia

(parámetro “Provincia”), así como sus códigos (de Hacienda y del INE), cuyo nombre

contiene la cadena del parámetro de entrada “Municipio”. En caso de que este último

parámetro no tenga ningún valor, el servicio devuelve todos los municipios de la

provincia.

También proporciona información de si existe cartografía catastral (urbana o rústica)

de cada municipio.

Parámetros de entrada.

Provincia: Obligatorio. Denominación de una provincia según lo devuelto en el

listado de provincias.

Municipio: Opcional. Cadena con el nombre o parte del nombre del municipio.

Acceso por códigos:

Si solo se introduce el código de la provincia (parámetro “CodigoProvincia”),

proporciona un listado de todos los municipios de la misma, así como sus códigos (de

Hacienda y del INE). Si se introduce un código de municipio (parámetro

“CodigoMunicipio” para códigos de Hacienda o “CodigoMunicipioIne” si son del INE)

proporciona los datos de ese municipio.

Parámetros de entrada.

CodigoProvincia: Obligatorio.

CodigoMunicipio: Opcional. Código de catastro del municipio.

CodigoMunicipioIne: Opcional. Código del INE del municipio

Formato de salida común

El formato de salida se especifica en el esquema:

http://www.catastro.hacienda.gob.es/ws/esquemas/consulta_municipiero.xsd

<consulta_municipiero>

NÚMERO DE ÍTEMS DEVUELTOS EN LA LISTA MUNICIPIERO

LISTA QUE CONTIENE DATOS DE TODOS LOS MUNICIPIOS SEGÚN CONSULTA

DENOMINACIÓN DEL MUNICIPIO SEGÚN M. DE ECONOMÍA Y HACIENDA(MEH)
CARTOGRAFÍA DIGITALIZADA QUE EXISTE ASOCIADA AL MUNICIPIO (URBANA, RUSTICA,
URBANA RUSTICA
CÓDIGOS DEL MUNICIPIO SEGÚN MEH
CÓDIGO DE LA DELEGACIÓN MEH
CÓDIGO DEL MUNICIPIO

CÓDIGOS DEL MUNICIPIO SEGÚN INE
CÓDIGO DE LA PROVINCIA
CÓDIGO DEL MUNICIPIO



</consulta_municipiero>

2.1.3 Listado de VÍAS de un municipio
Acceso por denominaciones:

Proporciona un listado de todas las vías de un municipio (parámetros “Provincia” y

“Municipio”), con los códigos según la Dirección General del Catastro (DGC) además

de los códigos según el INE (Instituto Nacional de Estadística), cuyo nombre contiene

la cadena del parámetro de entrada “NomVia” y, en caso de que el parámetro “TipoVia”

contenga información, existe coincidencia en el tipo de la vía. En caso de que el

parámetro “NomVia” no tenga ningún valor, el servicio devuelve todas las vías del

municipio del “TipoVia” indicado.

Parámetros de entrada.

Provincia: Obligatorio. Denominación de una provincia según lo devuelto en el

listado de provincias.

Municipio: Obligatorio. Denominación de un municipio según lo devuelto en el listado

de municipios.

TipoVia: Opcional. Abreviatura del tipo de vía. Ver listado de abreviaturas en el Anexo

II.

NomVia: Opcional. Cadena con el nombre o parte del nombre de la vía.

Acceso por códigos:

Si solo se introduce el código de la provincia (parámetro “CodigoProvincia”), y el

código del municipio (“CodigoMunicipio” ó “CodigoMunicipioIne”) proporciona un

listado de todas las vías del municipio. Si además se introduce un código de vía

(parámetro “CodigoVia” según los códigos de la D.G. del Catastro) proporciona los

datos de la misma.

Parámetros de entrada.

CodigoProvincia: Obligatorio.

CodigoMunicipio, CodigoMunicipioIne: Uno de los dos obligatorio. Código de catastro

o Código del INE del municipio, respectivamente.

CodigoVia: Opcional. Código de la vía según la D.G. del Catastro.

Formato de salida común

El formato de salida se especifica en el esquema:

http://www.catastro.hacienda.gob.es/ws/esquemas/consulta_callejero.xsd

<consulta_callejero>

NÚMERO DE ÍTEMS DEVUELTOS EN LA LISTA CALLEJERO

LISTA QUE CONTIENE DATOS DE TODAS LAS VÍAS SEGÚN CONSULTA

CÓDIGOS INE DEL MUNICIPIO EN QUE SE ENCUENTRA
CÓDIGO INE DE LA PROVINCIA
CÓDIGO INE DEL MUNICIPIO


IDENTIFICACIÓN DE LA VÍA
CÓDIGO DE LA VÍA SEGÚN DGC
CÓDIFICACIÓN DEL TIPO DE VÍA (ANEXO II)
DENOMINACIÓN DE LA VÍA SEGÚN DGC
IDENTIFICACIÓN DE LA VÍA SEGÚN INE

CÓDIGO DE IDENTIDAD COLECTIVA SEGÚN EL INE

CÓDIGO DE IDENTIDAD SINGULAR SEGÚN EL INE

CÓDIGO DEL NÚCLEO SEGÚN EL INE

CÓDIGO DE LA VÍA SEGÚN EL INE

SIGLA DE LA VÍA SEGÚN EL INE

DENOMINACIÓN DE LA VÍA SEGÚN EL INE




</consulta_callejero>

2.1.4 Listado de los NÚMEROS de una vía............................................................................
Acceso por denominaciones:

Proporciona, o bien la referencia catastral de la finca correspondiente al contenido del

parámetro “Numero”, en caso de que este exista, o bien se devuelve un error (“El

número no existe”) y se proporciona una lista de los números más aproximados al

solicitado, en un rango de 5 por arriba y 5 por abajo. Por ejemplo, si se solicita el

número 10, y en esa vía existen los números 2, 3, 6, 7, 9, 11, 15 y 17, se devuelve

una lista con los números 6, 7, 9, 11 y 15. Junto con la lista de números, se

proporcionan las referencias catastrales de las fincas.

Parámetros de entrada.

Provincia: Obligatorio. Denominación de una provincia según lo devuelto en el

listado de provincias.

Municipio: Obligatorio. Denominación de un municipio según lo devuelto en el listado

de municipios.

TipoVia: Obligatorio. Abreviatura del tipo de vía. Ver listado de abreviaturas en el

Anexo II.

NomVia: Obligatorio. Cadena con el nombre o parte del nombre de la vía.

Número: Obligatorio. Número del que se desea conocer la referencia catastral o

aproximación para la búsqueda.

Acceso por códigos:

Igual que el acceso por denominaciones, introduciendo códigos de provincia,

municipio y vía.

Parámetros de entrada.

CodigoProvincia: Obligatorio.

CodigoMunicipio, CodigoMunicipioIne: Uno de los dos obligatorio. Código de catastro

o Código del INE del municipio, respectivamente.

CodigoVia: Obligatorio. Código de la vía según la D.G. del Catastro.

Número: Obligatorio. Número del que se desea conocer la referencia catastral o

aproximación para la búsqueda.

Formato de salida

El formato de salida se especifica en el esquema:

http://www.catastro.hacienda.gob.es/ws/esquemas/consulta_numerero.xsd

<consulta_numerero>

NÚMERO DE ÍTEMS DEVUELTOS EN LA LISTA NUMERERO

LISTA QUE CONTIENE DATOS DE TODOS LOS NÚMEROS SEGÚN CONSULTA
IDENTIFICACIÓN DE LA FINCA Y EL NÚMERO

POSICIONES 1-7 DE LA REFERENCIA CATASTRAL (RC) DE LA FINCA
POSICIONES 8-14 DE LA RC DE LA FINCA


NÚMERO
NÚMERO DUPLICADO (SI EXISTE)



</consulta_numerero>

por su localización. 2.1.5 Consulta de DATOS CATASTRALES NO PROTEGIDOS de un inmueble identificado
identificado por su localización.

Acceso por denominaciones:

Este servicio puede devolver o bien la lista de todos los inmuebles que coinciden con

los criterios de búsqueda, proporcionando para cada inmueble la referencia catastral

y su localización (bloque/escalera/planta/puerta) o bien, en el caso de que solo

exista un inmueble con los parámetros de entrada indicados, proporciona los

siguientes datos de un inmueble:

Tipo: urbano (UR) o rústico (RU)
Referencia catastral
Domicilio tributario
Uso
Superficie
Coeficiente de participación
Antigüedad
Listado de unidades constructivas (con escalera/planta/puerta y superficie)
Datos de la finca (domicilio, tipo, superficie, información gráfica)
Superficie de los elementos comunes
Listado de subparcelas (con el código de la subparcela, cultivo, intensidad
productiva y superficie)
Por otro lado este servicio va comprobando que los contenidos de los parámetros de

entrada son correctos (existe la provincia, el municipio, el tipo de vía y la vía y el

número) en caso de que alguno no sea correcto, devuelve un error (“La provincia no

existe”, “El municipio no existe” etc.) y devuelve una lista con los candidatos igual que

en los puntos anteriores.

Parámetros de entrada.

Provincia: Obligatorio. Denominación de una provincia según lo devuelto en el

listado de provincias.

Municipio: Obligatorio. Denominación de un municipio según lo devuelto en el listado

de municipios.

TipoVia: Obligatorio. Abreviatura del tipo de vía. Ver listado de abreviaturas en el

Anexo II.

NomVia: Obligatorio. Cadena con el nombre o parte del nombre de la vía.

Número: Obligatorio. Número del que se desea conocer la referencia catastral.

En caso de que el valor de alguno de estos parámetros no exista en la base de datos

del catastro, se devuelve un error (“La provincia no existe”, “El municipio no existe”

etc.) y una lista de candidatos de acuerdo a lo descrito en los servicios anteriores.

Bloque: Opcional_._

Escalera: Opcional

Planta: Opcional

Puerta: Opcional

Acceso por códigos:

Igual que el acceso por denominaciones, introduciendo códigos de provincia,

municipio y vía. Si alguno de estos no existe, no devuelve candidatos, sino que da un

error de que no existe.

Parámetros de entrada.

CodigoProvincia: Obligatorio.

CodigoMunicipio, CodigoMunicipioIne: Uno de los dos obligatorio. Código de

catastro o Código del INE del municipio, respectivamente.

CodigoVia: Obligatorio. Código de la vía según la D.G. del Catastro.

Número: Obligatorio. Número del que se desea conocer la referencia catastral o

aproximación para la búsqueda_._

Bloque: Opcional_._

Escalera: Opcional

Planta: Opcional

Puerta: Opcional

Formato de salida

El formato de salida se especifica en el esquema:

http://www.catastro.hacienda.gob.es/ws/esquemas/consulta_dnp.xsd

Como se ha indicado anteriormente, el servicio puede devolver:

1.- Una lista con candidatos en caso de que la provincia, municipio, vía o número no

existan. El formato de salida es el indicado en los puntos anteriores.

2.- Una lista de todos los inmuebles que coinciden con los criterios de búsqueda, en

cuyo caso el formato de salida es:

<consulta_dnp>

NÚMERO DE ITEMS EN LA LISTA DE BIENES INMUEBLES

LISTA DE BIENES INMUEBLES
DATOS DE UN INMUEBLE
REFERENCIA CATASTRAL
POSICIONES 1-7 DE LA REFERENCIA CATASTRAL (RC) DEL INMUEBLE
POSICIONES 8-14 DE LA RC DEL INMUEBLE
POSICIONES 15-19 DE LA RC (CARGO)
PRIMER DÍGITO DE CONTROL DE LA RC
SEGUNDO DÍGITO DE CONTROL DE LA RC

DOMICILIO TRIBUTARIO DEL INMUEBLE (SI EXISTE) LOCALIZACIÓN DEL INE CÓDIGO DE PROVINCIA INE CÓDIGO DE MUNICIPIO INE CÓDIGO DE MUNICIPIO DGC NOMBRE DE PROVINCIA NOMBRE DE MUNICIPIO NOMBRE ENTIDAD MENOR (SI EXISTE) LOCALIZACIÓN MUNICIPAL DEL BIEN URBANO (SI EXISTE) LOCALIZACIÓN URBANA
DIRECCIÓN CÓDIGO DE LA VÍA TIPO DE VÍA NOMBRE DE VÍA PRIMER NÚMERO DE POLICÍA (SI EXISTE) PRIMERA LETRA ASOCIADA AL NÚMERO DE POLICÍA (SI EXISTE) SEGUNDO NÚMERO DE POLICÍA (SI EXISTE) SEGUNDA LETRA ASOCIADA AL NÚMERO DE POLICÍA (SI EXISTE) KILÓMETRO (SI EXISTE) DIRECCIÓN NO ESTRUCTURADA (SI EXISTE)
LOCALIZACIÓN INTERNA (SI EXISTE) BLOQUE (SI EXISTE) ESCALERA (SI EXISTE) PLANTA (SI EXISTE) PUERTA (SI EXISTE) CÓDIGO POSTAL (SI EXISTE) DISTRITO MUNICIPAL (SI EXISTE) LOCALIZACIÓN RÚSTICA ADICCIONAL (SI EXISTE) CÓDIGO DE MUNICIPIO AGREGADO (SI EXISTE) CÓDIGO DE LA ZONA DE CONCENTRACIÓN (SI EXISTE) CÓDIGO DE POLÍGONO CÓDIGO DE PARCELA NOMBRE DEL PARAJE (SI EXISTE) CÓDIGO DEL PARAJE (SI EXISTE) LOCALIZACIÓN MUNICIPAL EL BIEN RÚSTICO (SI EXISTE) LOCALIZACIÓN RÚSTICA ADICCIONAL (SI EXISTE) CÓDIGO DE MUNICIPIO AGREGADO (SI EXISTE) CÓDIGO DE LA ZONA DE CONCENTRACIÓN (SI EXISTE) CÓDIGO DE POLÍGONOfn CÓDIGO DE PARCELA
NOMBRE DEL PARAJE
CÓDIGO DEL PARAJE

LOCALIZACIÓN URBANA ADICCIONAL (SI EXISTE)

DIRECCIÓN (SI EXISTE)
CÓDIGO DE LA VÍA
TIPO DE VÍA
NOMBRE DE VÍA
PRIMER NÚMERO DE POLICÍA (SI EXISTE)
PRIMERA LETRA ASOCIADA AL NÚMERO DE POLICÍA (SI EXISTE)
SEGUNDO NÚMERO DE POLICÍA (SI EXISTE)
SEGUNDA LETRA ASOCIADA AL NÚMERO DE POLICÍA (SI EXISTE)
KILÓMETRO (SI EXISTE)
DIRECCIÓN NO ESTRUCTURADA (SI EXISTE)
LOCALIZACIÓN INTERNA (SI EXISTE) BLOQUE (SI EXISTE) ESCALERA (SI EXISTE) PLANTA (SI EXISTE) PUERTA (SI EXISTE) CÓDIGO POSTAL (SI EXISTE) DISTRITO MUNICIPAL (SI EXISTE)
..... .....
3.- Los datos no protegidos de un inmueble, en cuyo caso el formato de salida es:
<consulta_dnp>

NÚMERO DE INMUEBLES DE LOS QUE SE PROPORCIONAN DATOS
NÚMERO DE UNIDADES CONSTRUCTIVAS (INCLUYENDO ELEMENTOS COMUNES)
NÚMERODE SUBPARCELAS (CULTIVOS)




TIPO DE BIEN INMUEBLE
REFERENCIA CATASTRAL
POSICIONES 1-7 DE LA REFERENCIA CATASTRAL (RC) DEL INMUEBLE
POSICIONES 8-14 DE LA RC DEL INMUEBLE
POSICIONES 15-19 DE LA RC (CARGO)
PRIMER DÍGITO DE CONTROL DE LA RC
SEGUNDO DÍGITO DE CONTROL DE LA RC


DOMICILIO TRIBUTARIO DEL INMUEBLE (SI EXISTE) LOCALIZACIÓN DEL INE CÓDIGO DE PROVINCIA INE CÓDIGO DE MUNICIPIO INE CÓDIGO DE MUNICIPIO DGC NOMBRE DE PROVINCIA NOMBRE DE MUNICIPIO NOMBRE ENTIDAD MENOR (SI EXISTE) LOCALIZACIÓN MUNICIPAL DEL BIEN URBANO (SI EXISTE) LOCALIZACIÓN URBANA
DIRECCIÓN CÓDIGO DE LA VÍA TIPO DE VÍA
NOMBRE DE VÍA
PRIMER NÚMERO DE POLICÍA (SI EXISTE)
PRIMERA LETRA ASOCIADA AL NÚMERO DE POLICÍA (SI EXISTE)
SEGUNDO NÚMERO DE POLICÍA (SI EXISTE)
SEGUNDA LETRA ASOCIADA AL NÚMERO DE POLICÍA (SI EXISTE)
KILÓMETRO (SI EXISTE)

DIRECCIÓN NO ESTRUCTURADA (SI EXISTE)
LOCALIZACIÓN INTERNA (SI EXISTE) BLOQUE (SI EXISTE) ESCALERA (SI EXISTE) PLANTA (SI EXISTE) PUERTA (SI EXISTE) CÓDIGO POSTAL (SI EXISTE) DISTRITO MUNICIPAL (SI EXISTE) LOCALIZACIÓN RÚSTICA ADICCIONAL (SI EXISTE) CÓDIGO DE MUNICIPIO AGREGADO (SI EXISTE) CÓDIGO DE LA ZONA DE CONCENTRACIÓN (SI EXISTE) CÓDIGO DE POLÍGONO CÓDIGO DE PARCELA NOMBRE DEL PARAJE (SI EXISTE) CÓDIGO DEL PARAJE (SI EXISTE) LOCALIZACIÓN MUNICIPAL EL BIEN RÚSTICO (SI EXISTE) LOCALIZACIÓN RÚSTICA ADICCIONAL (SI EXISTE) CÓDIGO DE MUNICIPIO AGREGADO (SI EXISTE) CÓDIGO DE LA ZONA DE CONCENTRACIÓN (SI EXISTE) CÓDIGO DE POLÍGONO CÓDIGO DE PARCELA NOMBRE DEL PARAJE CÓDIGO DEL PARAJE LOCALIZACIÓN URBANA ADICCIONAL (SI EXISTE)
DIRECCIÓN (SI EXISTE) CÓDIGO DE LA VÍA TIPO DE VÍA NOMBRE DE VÍA PRIMER NÚMERO DE POLICÍA (SI EXISTE) PRIMERA LETRA ASOCIADA AL NÚMERO DE POLICÍA (SI EXISTE) SEGUNDO NÚMERO DE POLICÍA (SI EXISTE) SEGUNDA LETRA ASOCIADA AL NÚMERO DE POLICÍA (SI EXISTE) KILÓMETRO (SI EXISTE) DIRECCIÓN NO ESTRUCTURADA (SI EXISTE)
LOCALIZACIÓN INTERNA (SI EXISTE) BLOQUE (SI EXISTE) ESCALERA (SI EXISTE) PLANTA (SI EXISTE) PUERTA (SI EXISTE) CÓDIGO POSTAL (SI EXISTE) DISTRITO MUNICIPAL (SI EXISTE)
DOMICILIO TRIBUTARIO NO ESTRUCTURADO (TEXTO) DATOS ECONÓMICOS DEL INMUEBLE Residencial SUPERFICIE COEFICIENTE DE PARTICIPACIÓN
ANTIGUEDAD


FINCA
LITERAL DE DOMICILIO TRIBUTARIO
LITERAL DE TIPO DE FINCA
DATOS FÍSICOS DE LA FINCA
SUPERFICIE DE LA FINCA
SUPERFICIE DEL SOLAR

INFORMACIÓN GRÁFICA
INFORMACIÓN SOBRE EL GRÁFICO



LISTA DE UNIDADES CONSTRUCTIVAS
UNIDAD CONSTRUCTIVA
USO DE LA UNIDAD CONSTRUCTIVA

BLOQUE ESCALERA PUERTA PLANTA
SUPERFICIE DE LA UNIDAD CONSTRUCTIVA DENOMINACIÓN DE TIPOLOGÍA LISTA DE SUBPARCELAS SUBPARCELA CÓDIGO DE SUBPARCELA DATOS DE LA SUBPARCELA CALIFICACIÓN CATASTRAL DENOMINACIÓN DE LA CLASE DE CULTIVO INTENSIDAD PRODUCTIVA SUPERFICIE DE LA SUBPARCELA EN METROS CUADRADOS
por su Referencia Catastral. 2.1.6 Consulta de DATOS CATASTRALES NO PROTEGIDOS de un inmueble identificado
identificado por su Referencia Catastral.

Este servicio es idéntico al de “Consulta de DATOS CATASTRALES NO

por polígono-parcela. 2.1.7 Consulta de DATOS CATASTRALES NO PROTEGIDOS de un inmueble identificado
parámetros de entrada.

Acceso por denominaciones:

Parámetros de entrada.

Provincia: Opcional. Denominación de una provincia según lo devuelto en el listado

de provincias.

Municipio: Opcional. Denominación de un municipio según lo devuelto en el listado de

municipios.

RefCat: Obligatorio. Referencia catastral. Puede tener 14, 18 o 20 posiciones. En caso

de que sean 14 posiciones (lo que se corresponde con la referencia de una
finca), se devuelve una lista de todos los inmuebles de esa finca (es decir cuyos
14 primeros caracteres de la RC coinciden con el parámetro).
Acceso por códigos:

Parámetros de entrada.

CodigoProvincia: Opcional.

CodigoMunicipio, CodigoMunicipioIne: Opcionales. Código de catastro o Código del

INE del municipio, respectivamente.

RefCat: Obligatorio. Referencia catastral. Puede tener 14, 18 o 20 posiciones. En caso

de que sean 14 posiciones (lo que se corresponde con la referencia de una finca), se

devuelve una lista de todos los inmuebles de esa finca (es decir cuyos 14 primeros

caracteres de la RC coinciden con el parámetro).

2.1.7 Consulta de DATOS CATASTRALES NO PROTEGIDOS de un inmueble

identificado por polígono-parcela.

Este servicio es idéntico al de “Consulta de DATOS CATASTRALES NO

PROTEGIDOS de un inmueble identificado por su localización” en todo excepto en los

parámetros de entrada.

Acceso por denominaciones:

Parámetros de entrada.

Provincia: Obligatorio. Denominación de una provincia según lo devuelto en el

listado de provincias.

Municipio: Obligatorio. Denominación de un municipio según lo devuelto en el listado

de municipios.

Polígono: Obligatorio. Código del polígono.

Parcela: Obligatorio. Código de la parcela.

Acceso por códigos:

Parámetros de entrada.

CodigoProvincia: Obligatorio.

CodigoMunicipio, CodigoMunicipioIne: Uno de los dos obligatorio. Código de catastro

o Código del INE del municipio, respectivamente.

Polígono: Obligatorio. Código del polígono.

Parcela: Obligatorio. Código de la parcela.

2.2 Servicio de coordenadas.
Permite transformar coordenadas X e Y en un sistema de referencia concreto en la

referencia catastral de la parcela localizada en ese punto y al revés, proporcionan, a

partir de una RC las coordenadas geográficas X e Y, indicando el sistema de

referencia en el que está almacenado el dato en la D. G. del Catastro, del centroide

de la parcela.

2.2.1 Localización de referencia catastral por coordenadas X,Y.
A partir de unas coordenadas (X e Y) y su sistema de referencia se obtiene la

referencia catastral de la parcela localizada en ese punto así como el domicilio

(municipio, calle y número o polígono, parcela y municipio).

Parámetros de entrada.

SRS: Obligatorio. Se admiten los siguientes sistemas de coordenadas:

SRS Descripción

EPSG:4230 Geográficas en ED 50
EPSG:4326 Geográficas en WGS 80
EPSG:4258 Geográficas en ETRS
EPSG:32627 UTM huso 27N en WGS 84
EPSG:32628 UTM huso 28N en WGS 84
EPSG:32629 UTM huso 29N en WGS 84
EPSG:32630 UTM huso 30N en WGS 84
EPSG:32631 UTM huso 31N en WGS 84
EPSG:25829 UTM huso 29N en ETRS
EPSG:25830 UTM huso 30N en ETRS
EPSG:25831 UTM huso 31N en ETRS
EPSG:23029 UTM huso 29N en ED
EPSG:23030 UTM huso 30N en ED
EPSG:23031 UTM huso 31N en ED
Coordenada_X, Coordenada_Y: Obligatorios

En caso de sistema de referencia en coordenadas geográficas X-> longitud Y-> latitud

(en grado y fracción de grado). En caso de UTM, coordenadas en metros

Formato de salida

El formato de salida se especifica en el esquema:

http://www.catastro.hacienda.gob.es/ws/esquemas/consulta_coordenadas.xsd

<consulta_coordenadas>

NÚMERO DE ITEMS EN LA LISTA COORDENADAS
NÚMERO DE ITEMS EN LA LISTA DE ERRORES

LISTA DE COORDENADAS
COORDENADA
REFERENCIA CATASTRAL
POSICIONES 1-7 DE LA REFERENCIA CATASTRAL (RC) DEL INMUEBLE
POSICIONES 8-14 DE LA RC DEL INMUEBLE


COORDENADA X SOLICITADA
COORDENADA Y SOLICITADA
SISTEMA DE REFERENCIA (POR EJEMPLO EPSG:23030)


DIRECCIÓN (CALLE, NÚMERO, MUNICIPIO O POLÍGONO, PARCELA Y MUNICIPIO) DE LA
PARCELA


</consulta_coordenadas>

2.2.2 Localización de coordenadas X,Y por referencia catastral.
A partir de la RC de una parcela se obtienen las coordenadas X, Y en el sistema de

referencia en el que está almacenado el dato en la D. G. del Catastro (este se indica

en la respuesta) así como el domicilio (municipio, calle y número o polígono, parcela

y municipio).

Parámetros de entrada.

Provincia: Opcional (aunque obligatoria si se introduce el municipio). Denominación

de una provincia según lo devuelto en el listado de provincias (ver más arriba los

servicios web de callejero).

Municipio: Opcional. Denominación de un municipio según lo devuelto en el listado

de municipios (ver más arriba los servicios web de callejero).

SRS: Opcional. Indica el sistema de referencia en el que son devueltas las

coordenadas. (Ver más arriba los sistemas de referencia admitidos).

RefCat: Obligatorio. Referencia catastral. Debe tener 14 posiciones que corresponden

a la finca.

Formato de salida

El formato de salida se especifica en el esquema:

http://www.catastro.hacienda.gob.es/ws/esquemas/consulta_coordenadas.xsd

<consulta_coordenadas>

NÚMERO DE ITEMS EN LA LISTA COORDENADAS
NÚMERO DE ITEMS EN LA LISTA DE ERRORES

LISTA DE COORDENADAS
COORDENADA
REFERENCIA CATASTRAL SOLICITADA
POSICIONES 1-7 DE LA REFERENCIA CATASTRAL (RC) DEL INMUEBLE
POSICIONES 8-14 DE LA RC DEL INMUEBLE


COORDENADA X DEL CENTROIDE DE LA PARCELA(EN UTM)
COORDENADA Y DEL CENTROIDE DE LA PARCELA(EN UTM)
SISTEMA DE REFERENCIA EN EL QUE ESTÁ ALMACENADO EL DATO EN LA D.G. DEL
CATASTRO

DIRECCIÓN (CALLE, NÚMERO, MUNICIPIO O POLÍGONO, PARCELA Y MUNICIPIO) DE LA
PARCELA


</consulta_coordenadas>

2.2.3 Localización de referencias catastrales por proximidad a coordenadas X,Y.
A partir de unas coordenadas (X e Y) y su sistema de referencia se obtiene la lista de

referencias catastrales próximas a un punto así como el domicilio (municipio, calle y

número o polígono, parcela y municipio), y la distancia a dicho punto.

Parámetros de entrada.

SRS: Obligatorio. (Ver más arriba los sistemas de referencia admitidos).

Coordenada_X, Coordenada_Y: Obligatorios

En caso de sistema de referencia en coordenadas geográficas X-> longitud Y-> latitud

(en grado y fracción de grado). En caso de UTM, coordenadas en metros

Formato de salida

El formato de salida se especifica en el esquema:

http://www.catastro.hacienda.gob.es/ws/esquemas/consulta_coordenadas_distancia

s.xsd

<consulta_coordenadas_distancias>

NÚMERO DE ITEMS EN LA LISTA COORDENADAS
NÚMERO DE ITEMS EN LA LISTA DE ERRORES

<coordenadas_distancias> LISTA DE COORDENADAS
COORDENADA

COORDENADA X SOLICITADA
COORDENADA Y SOLICITADA
SISTEMA DE REFERENCIA (POR EJEMPLO EPSG:23030)

LISTA DE REFERENCIAS CATASTRALES

REFERENCIA CATASTRAL
POSICIONES 1-7 DE LA REFERENCIA CATASTRAL (RC) DEL INMUEBLE
POSICIONES 8-14 DE LA RC DEL INMUEBLE

Domicilio tributario Localización según INE Código INE de Provincia Código INE de Municipio Localización urbana
Dirección Código de vía Primer número de policía Letra del primer número de policía
DIRECCIÓN (CALLE, NÚMERO, MUNICIPIO O POLÍGONO, PARCELA Y MUNICIPIO) DE LA PARCELA Distancia
2.3 Invocación de los servicios.
2.3.1 Introducción
La especificación de los servicios está disponible en la URL del WSDL:

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.svc?singleWsdl

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejeroCodigos.svc?singleWsdl

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCoordenadas.svc?singleWsdl

El endpoint para las peticiones SOAP son:

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.svc/soap

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejeroCodigos.svc/soap

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCoordenadas.svc/soap

Para su uso mediante HTTP(S) REST (Métodos GET o POST) se ofrece un enlace

de ayuda específico:

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.svc/rest/help

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejeroCodigos.svc/rest/help

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCoordenadas.svc/rest/help

2.3.2 Formato de salida JSON
Todos los servicios devuelven los datos de salida en formato XML, si se desea

obtener la salida en formato JSON los servicios REST están disponibles en los

siguientes enlaces.

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.svc/json/help

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejeroCodigos.svc/json/help

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCoordenadas.svc/json/help

2.3.3 Servicios de callejero y datos catastrales no protegidos.
Los siete servicios de callejero y datos catastrales no protegidos accediendo por

denominación se corresponden con otros tantos métodos del servicio web al que se

puede acceder en la URL:

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.svc

Los métodos son:

ConsultaProvincia : Listado de PROVINCIAS
ConsultaMunicipio : Listado de MUNICIPIOS de una provincia
ConsultaVia : Listado de VÍAS de un municipio
ConsultaNumero : Listado de los NÚMEROS de una vía
Consulta_DNPLOC : Consulta de DATOS CATASTRALES NO PROTEGIDOS de
un inmueble identificado por su localización

Consulta_DNPRC : Consulta de DATOS CATASTRALES NO PROTEGIDOS de
un inmueble identificado por su Referencia Catastral

Consulta_DNPPP Consulta de DATOS CATASTRALES NO PROTEGIDOS de un
inmueble identificado por polígono-parcela

Los servicios de callejero y datos catastrales no protegidos accediendo por códigos

se corresponden con otros tantos métodos del servicio web al que se puede acceder

en la URL:

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejeroCodigos.svc

Los métodos son:

ConsultaProvincia : Listado de PROVINCIAS
ConsultaMunicipioCodigos : Listado de MUNICIPIOS de una provincia
ConsultaViaCodigos : Listado de VÍAS de un municipio
ConsultaNumeroCodigos : Listado de los NÚMEROS de una vía
Consulta_DNPLOC_Codigos : Consulta de DATOS CATASTRALES NO
PROTEGIDOS de un inmueble identificado por su localización

Consulta_DNPRC_Codigos : Consulta de DATOS CATASTRALES NO
PROTEGIDOS de un inmueble identificado por su Referencia Catastral

Consulta_DNPPP_Codigos: Consulta de DATOS CATASTRALES NO
PROTEGIDOS de un inmueble identificado por polígono-parcela

Estos métodos pueden ser invocados mediante 3 mecanismos: SOAP, HTTP REST

(GET y POST). En cuanto a la manera de invocarlos, se puede encontrar en las URLs

indicadas arriba.

2.3.4 Servicio de coordenadas..............................................................................................
Los dos servicios del conversor de coordenadas se corresponden con otros tantos

métodos del servicio web al que se puede acceder en la URL:

http://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCoordenadas.svc

Consulta_RCCOOR. Servicio de consulta de Referencia Catastral por
Coordenadas.
Consulta_RCCOOR_Distancia
Servicio de consulta lista de Referencias Catastrales por distancia a unas
Coordenadas.
Consulta_CPMRC. Servicio de consulta de coordenadas por Provincia,
Municipio y Referencia Catastral.
Estos métodos pueden ser invocados mediante 3 mecanismos: SOAP, HTTP REST

(GET y POST). En cuanto a la manera de invocarlos, se puede encontrar en las URLs

indicadas arriba.

Anexo I Errores en servicios web.
Los posibles errores que se producen al llamar a los servicios web son:

CODIGO
ERROR
TIPOENVIO DESCRIPCION
ERRORES GENERALES
1 MAN ERROR EN EL SERVIDOR
ERRORES EN LOCALIZACION RC. OVCSWLocalizacionRC
1 CAL ERROR EN EL SERVIDOR
2 CAL LA REFERENCIA CATASTRAL ES OBLIGATORIA
3 CAL
LA REFERENCIA CATASTRAL DEBE TENER 14,18 o 20
POSICIONES
4 CAL
LA REFERENCIA CATASTRAL NO ESTÁ
CORRECTAMENTE FORMADA
5 CAL
NO EXISTE NINGÚN INMUEBLE CON LOS PARÁMETROS
INDICADOS
6 CAL ERROR AL CONSULTAR LA REFERENCIA
7 CAL
LA REFERENCIA CATASTRAL DEBE SER UNA
COMBINACIÓN DE LETRAS Y NÚMEROS HASTA UN
TOTAL DE 20 CARACTERES.
8 CAL
EL HUSO GEOGRÁFICO DEBE SER UNA SECUENCIA DE
HASTA 10 CARACTERES.
9 CAL LA REFERENCIA CATASTRAL NO EXISTE
10 CAL ERROR AL CONSULTAR LA REFERENCIA
11 CAL LA PROVINCIA ES OBLIGATORIA
12 CAL LA PROVINCIA NO EXISTE
13 CAL
LA PROVINCIA DEBE SER UNA SECUENCIA DE HASTA
25 CARACTERES.
15 CAL ERROR AL BUSCAR LAS COORDENADAS
16 CAL
PARA ESAS COORDENADAS NO HAY REFERENCIA
DISPONIBLE
17 CAL LA REFERENCIA CATASTRAL ES OBLIGATORIA
20 CAL ERROR AL CONSULTAR EL MUNICIPIO
21 CAL EL MUNICIPIO ES OBLIGATORIO.
22 CAL EL MUNICIPIO NO EXISTE.
23 CAL
EL CÓDIGO DE MUNICIPIO DEBE SER UNA SECUENCIA
DE HASTA 3 DÍGITOS.
24 CAL
EL MUNICIPIO DEBE SER UNA SECUENCIA DE HASTA
40 CARACTERES.
31 CAL EL TIPO DE VIA ES OBLIGATORIO.
32 CAL LA VIA ES OBLIGATORIA.
33 CAL LA VÍA NO EXISTE
34 CAL
EL NOMBRE DE LA VÍA DEBE SER UNA SECUENCIA DE
HASTA 25 CARACTERES
35 CAL
EL TIPO DE VÍA DEBE SER UNA SECUENCIA DE HASTA
5 CARACTERES
36 CAL
EL CÓDIGO DE VÍA DEBE SER UNA SECUENCIA DE
HASTA 5 DÍGITOS.
41 CAL EL NÚMERO ES OBLIGATORIO.
42 CAL
EL NÚMERO DEBE SER UNA SECUENCIA DE HASTA 4
DÍGITOS.
43 CAL EL NUMERO NO EXISTE
51 CAL
EL BLOQUE DEBE SER UNA SECUENCIA DE HASTA 4
CARACTERES.
53 CAL
ERROR EN EL FORMATO DEL BLOQUE, ESCALERA,
PLANTA O PUERTA
61 CAL EL POLIGONO ES OBLIGATORIO
62 CAL LA PARCELA ES OBLIGATORIA
63 CAL
EL POLÍGONO DEBE SER UNA SECUENCIA DE HASTA 3
DÍGITOS.
64 CAL
LA PARCELA DEBE SER UNA SECUENCIA DE HASTA 5
DÍGITOS.
71 CAL ERROR AL RECUPERAR EL DOMICILIO
72 CAL NO HAY CARTOGRAFIA DISPONIBLE
73 CAL ERROR AL BUSCAR LA PARCELA
74 CAL ERROR AL GENERAR EL RETORNO
75 CAL EL CAMPO SRS ES OBLIGATORIO
76 CAL LA COORDENADA X OBLIGATORIA
77 CAL LA COORDENADA X DEBE SER UN VALOR NUMÉRICO
78 CAL LA COORDENADA Y DEBE SER UN VALOR NUMÉRICO
79 CAL LA COORDENADA Y OBLIGATORIA
Notación:

MAN Errores generales a todos los servicios web.

CAL OVCCallejero, OVCCallejeroCodigos y OVCCoordenadas

Anexo II Tipos de vía
AC ACCESO
AG AGREGADO
AL ALDEA, ALAMEDA
AN ANDADOR
AR AREA, ARRABAL
AU AUTOPISTA
AV AVENIDA
AY ARROYO
BJ BAJADA
BL BLOQUE
BO BARRIO
BQ BARRANQUIL
BR BARRANCO
CA CAÑADA
CG COLEGIO, CIGARRAL
CH CHALET
CI CINTURON
CJ CALLEJA, CALLEJON
CL CALLE
CM CAMINO, CARMEN
CN COLONIA
CO CONCEJO, COLEGIO
CP CAMPA, CAMPO
CR CARRETERA, CARRERA
CS CASERIO
CT CUESTA, COSTANILLA
CU CONJUNTO
CY CALEYA
CZ CALLIZO
DE DETRÁS
DP DIPUTACION
DS DISEMINADOS
ED EDIFICIOS
EM EXTRAMUROS
EN ENTRADA, ENSANCHE
EP ESPALDA
ER EXTRARRADIO
ES ESCALINATA
EX EXPLANADA
FC FERROCARRIL
FN FINCA
GL GLORIETA
GR GRUPO
GV GRAN VIA
HT HUERTA, HUERTO
JR JARDINES
LA LAGO
LD LADO, LADERA
LG LUGAR
MA MALECON
MC MERCADO
ML MUELLE
MN MUNICIPIO
MS MASIAS
MT MONTE
MZ MANZANA
PB POBLADO
PC PLACETA
PD PARTIDA
PI PARTICULAR
PJ PASAJE, PASADIZO
PL POLIGONO
PM PARAMO
PQ PARROQUIA, PARQUE
PR PROLONGACION, CONTINUAC.
PS PASEO
PT PUENTE
PU PASADIZO
PZ PLAZA
QT QUINTA
RA RACONADA
RB RAMBLA
RC RINCON, RINCONA
RD RONDA
RM RAMAL
RP RAMPA
RR RIERA
RU RUA
SA SALIDA
SC SECTOR
SD SENDA
SL SOLAR
SN SALON
SU SUBIDA
TN TERRENOS
TO TORRENTE
TR TRAVESIA
UR URBANIZACION
VA VALLE
VD VIADUCTO
VI VIA
VL VIAL
VR VEREDA
3 Anexo III : Ejemplos
A continuación se muestran algunos ejemplos de uso de los servicios libres

mediante las opciones disponibles:

Petición HTTP(S) por GET:
Con salida en JSON
https://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.s
vc/json/Consulta_DNPRC?RefCat=2749704YJ0624N0001DI
Con salida en XML

https://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.s
vc/rest/Consulta_DNPRC?RefCat=2749704YJ0624N0001DI
Petición HTTP(S) por POST
Con salida en XML

https://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.s
vc/rest/Consulta_DNPRC
Y entrada:

<ConsultaRest_DNPRC_In xmlns="http://www.catastro.hacienda.gob.es/">

2749704YJ0624N0001DI

</ConsultaRest_DNPRC_In>

*Importante: Es necesario indicar el namespace en la etiqueta xmlns

Petición SOAP por POST:
Endpoint:
https://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.s
vc?singleWsdl
<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
xmlns:cat="http://www.catastro.hacienda.gob.es/">
<soapenv:Header/>

<soapenv:Body>

<cat:RefCat>2749704YJ0624N0001DI</cat:RefCat>

</soapenv:Body>

</soapenv:Envelope>

Para más información se puede consultar el apartado 2.3 de éste documento.