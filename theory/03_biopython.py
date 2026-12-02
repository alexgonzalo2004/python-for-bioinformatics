# BIOPYTHON (BIOINFORMÁTICA) ###
# https://biopython.org/wiki/Documentation

# INSTALACIÓN:
"""
pip install biopython
"""
# En la terminal de VS Code, no dentro del archivo .py.


# IMPORTS:
import os
from io import StringIO

from Bio.Seq import Seq
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction, molecular_weight


# 1. SEQUENCES: OBJETOS Seq

# En Biopython, Seq es el objeto básico para trabajar con secuencias biológicas.
# Permite representar secuencias de ADN, ARN y proteínas.
# Es parecido a una cadena de texto (str), pero incorpora funciones biológicas específicas.

# Crear una secuencia de ADN.
ADN = Seq("ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")
print(ADN)

# Crear una secuencia de ARN.
ARN = Seq("AUGGCCAUUGUAAUGGGCCGCUGAAAGGGUGCCCGAUAG")
print(ARN)

# Crear una secuencia de proteína.
proteina = Seq("MAIVMGR")
print(proteina)


## Obtener información de una secuencia:

# len(): devuelve la longitud de la secuencia.
print(len(ADN))

# str(): convierte el objeto Seq en una cadena de texto convencional.
print(str(ADN))

# Acceder a un nucleótido concreto mediante su posición.
print(ADN[0])  # Primer nucleótido.

# Seleccionar un fragmento de la secuencia (SLICING).
print(ADN[0:10])  # Primeros 10 nucleótidos.
print(ADN[5:15])  # Desde la posición 5 hasta la 14.

# Contar cuántas veces aparece un nucleótido o fragmento.
print(ADN.count("A"))
print(ADN.count("ATG"))


# 2. MANIPULACIÓN DE SECUENCIAS DE ADN Y ARN

## Complementaria y reverso complementaria:

# complement(): devuelve la secuencia complementaria.
# A se empareja con T y C con G.
print(ADN.complement())

# reverse_complement(): devuelve la secuencia complementaria en sentido inverso.
print(ADN.reverse_complement())

# IMPORTANTE: la cadena complementaria no es lo mismo que la reverso complementaria.


## Transcripción:

# transcribe(): convierte una secuencia de ADN en ARN.
# Sustituye T (timina) por U (uracilo).
ARN = ADN.transcribe()
print(ARN)


## Retrotranscripción:

# back_transcribe(): convierte una secuencia de ARN en ADN.
# Sustituye U (uracilo) por T (timina).
ADN = ARN.back_transcribe()
print(ADN)


## Traducción:

# translate(): traduce una secuencia de ADN o ARN a una secuencia de aminoácidos.
# Utiliza el código genético para transformar cada codón en un aminoácido.
# to_stop=True: detiene la traducción cuando encuentra un codón STOP.
proteina = ADN.translate(to_stop=True)
print(proteina)

# table=1: utiliza el código genético estándar.
# Existen otros códigos genéticos para diferentes organismos y orgánulos.
proteina = ADN.translate(table=1, to_stop=True)
print(proteina)

""" IMPORTANTE:
La traducción debe realizarse teniendo en cuenta el marco de lectura (reading frame).
Las secuencias deben estar orientadas y preparadas correctamente.
Una secuencia incompleta o con nucleótidos ambiguos puede producir resultados diferentes.
"""


# 3. ANÁLISIS BÁSICO DE SECUENCIAS

## Composición de nucleótidos:

# count(): cuenta la cantidad de veces que aparece cada nucleótido.
print(ADN.count("A"))
print(ADN.count("T"))
print(ADN.count("C"))
print(ADN.count("G"))

# Calcular el porcentaje de un nucleótido.
porcentaje_A = ADN.count("A") / len(ADN) * 100
print(porcentaje_A)


## Contenido GC:

# gc_fraction(): calcula la proporción de guanina (G) y citosina (C).
# Multiplicamos por 100 para obtener el porcentaje.
porcentaje_GC = gc_fraction(ADN) * 100
print(porcentaje_GC)

""" IMPORTANTE:
El contenido GC es una característica habitual en el análisis de secuencias.
Puede utilizarse para comparar regiones genómicas, genes y genomas.
"""


## Peso molecular:

# molecular_weight(): calcula el peso molecular aproximado de una secuencia.
# Calcular el peso molecular de una secuencia de ADN.
peso_ADN = molecular_weight(ADN, seq_type="DNA")
print(peso_ADN)

# Calcular el peso molecular de una secuencia de proteína.
# La traducción anterior utiliza to_stop=True para no incluir el símbolo STOP (*).
peso_proteina = molecular_weight(proteina, seq_type="protein")
print(peso_proteina)

# El resultado se expresa en Da (Daltons).


# 4. TRABAJAR CON ARCHIVOS FASTA

# FASTA es uno de los formatos más utilizados para almacenar secuencias biológicas.
# Contiene una línea de identificación que empieza por > y una o varias líneas con la secuencia.

# Ejemplo de archivo FASTA:
"""
>Gen_BRCA1
ATGCGTACGTAGCTAGCTAG

>Gen_TP53
ATGCCGTAGCTAGCTAGCTA
"""

## Leer un archivo FASTA:

# parse(): permite leer uno o varios registros de un archivo.
# Cada registro contiene información de identificación y su secuencia.

# Para que este ejemplo se pueda ejecutar sin tener un archivo externo,
# utilizamos StringIO con el contenido FASTA de ejemplo.
contenido_fasta = """>Gen_BRCA1
ATGCGTACGTAGCTAGCTAG
>Gen_TP53
ATGCCGTAGCTAGCTAGCTA
"""

for registro in SeqIO.parse(StringIO(contenido_fasta), "fasta"):
    print(registro.id)
    print(registro.seq)

# Leer un archivo FASTA con un único registro.
# read(): devuelve un único registro y genera un error si hay más de uno.
contenido_fasta_unico = """>Gen_BRCA1
ATGCGTACGTAGCTAGCTAG
"""
registro = SeqIO.read(StringIO(contenido_fasta_unico), "fasta")
print(registro.seq)


## Información de cada registro:

# id: identificador de la secuencia.
print(registro.id)

# description: descripción completa del registro.
print(registro.description)

# seq: secuencia biológica.
print(registro.seq)

# len(): longitud de la secuencia.
print(len(registro.seq))


## Guardar secuencias en un archivo FASTA:

# write(): permite guardar registros en formato FASTA.
# En este ejemplo escribimos en memoria para no crear archivos innecesarios.
salida_fasta = StringIO()
SeqIO.write(registro, salida_fasta, "fasta")
print(salida_fasta.getvalue())

# También podemos guardar varios registros en un archivo:
# registros = list(SeqIO.parse("secuencias.fasta", "fasta"))
# SeqIO.write(registros, "resultado.fasta", "fasta")


## Filtrar secuencias de un archivo FASTA:

# Ejemplo: seleccionar secuencias con una longitud superior a 15 nucleótidos.
registros_filtrados = []

for registro in SeqIO.parse(StringIO(contenido_fasta), "fasta"):
    if len(registro.seq) > 15:
        registros_filtrados.append(registro)

# Guardar las secuencias seleccionadas en memoria.
salida_filtrada = StringIO()
SeqIO.write(registros_filtrados, salida_filtrada, "fasta")
print(salida_filtrada.getvalue())

# Para trabajar con un archivo FASTA real, puedes sustituir StringIO(...) por:
# SeqIO.parse("secuencias.fasta", "fasta")
# Y guardar el resultado con:
# SeqIO.write(registros_filtrados, "secuencias_filtradas.fasta", "fasta")

""" IMPORTANTE:
FASTA es un formato muy habitual para trabajar con secuencias de ADN, ARN y proteínas.
Debes dominar especialmente SeqIO.parse(), SeqIO.read() y SeqIO.write().
"""


# 5. TRABAJAR CON ARCHIVOS GENBANK

# GenBank es un formato que almacena secuencias biológicas junto con anotaciones.
# Puede contener información sobre genes, CDS, proteínas, localización y referencias bibliográficas.

## Leer un archivo GenBank:

# Esta parte necesita un archivo GenBank real llamado "secuencia.gb".
# Si no está en la misma carpeta que este script, se omite para evitar un error.
if os.path.exists("secuencia.gb"):
    registro_genbank = SeqIO.read("secuencia.gb", "genbank")

    # Obtener la secuencia.
    print(registro_genbank.seq)

    # Obtener el identificador.
    print(registro_genbank.id)

    # Obtener la descripción.
    print(registro_genbank.description)

    # Obtener las anotaciones generales.
    print(registro_genbank.annotations)

    # Obtener el organismo.
    print(registro_genbank.annotations.get("organism", "Organismo no indicado"))


    ## Consultar características (features):

    # features: contiene las características anotadas de la secuencia.
    # Por ejemplo, genes, regiones codificantes (CDS) y otras regiones funcionales.

    for feature in registro_genbank.features:
        print(feature.type)
        print(feature.location)

    # Filtrar únicamente las regiones codificantes (CDS).
    for feature in registro_genbank.features:
        if feature.type == "CDS":
            print(feature.location)
            print(feature.qualifiers)
else:
    print("No se ha encontrado 'secuencia.gb'. Se omite el ejemplo GenBank.")

""" IMPORTANTE:
GenBank es especialmente útil cuando necesitas trabajar con secuencias
que ya contienen anotaciones biológicas.
FASTA almacena principalmente secuencias, mientras que GenBank incorpora
información adicional sobre su organización y características.
"""


# 6. ALINEAMIENTO DE SECUENCIAS

# Los alineamientos permiten comparar secuencias de ADN, ARN o proteínas.
# Son fundamentales para estudiar similitud, conservación y posibles relaciones evolutivas.

from Bio.Align import PairwiseAligner

# Crear dos secuencias para comparar.
secuencia1 = Seq("ATGCCGTAGCTAG")
secuencia2 = Seq("ATGCCGTAGATAG")

# Crear el alineador.
alineador = PairwiseAligner()

# Configurar el tipo de alineamiento.
# global: intenta alinear las secuencias completas.
alineador.mode = "global"

# Establecer puntuaciones.
alineador.match_score = 2
alineador.mismatch_score = -1
alineador.open_gap_score = -2
alineador.extend_gap_score = -0.5

# Realizar el alineamiento.
alineamientos = alineador.align(secuencia1, secuencia2)

# Mostrar la puntuación del mejor alineamiento.
print(alineamientos[0].score)

# Mostrar el mejor alineamiento.
print(alineamientos[0])


## Alineamiento local:

# local: busca la región de mayor similitud entre las dos secuencias.
alineador.mode = "local"

alineamientos = alineador.align(secuencia1, secuencia2)
print(alineamientos[0])

""" DIFERENCIA:
global: compara las secuencias completas.
local: identifica las regiones que presentan mayor similitud.
"""


# 7. TRABAJAR CON BASES DE DATOS BIOLÓGICAS (NCBI)

# NCBI es una base de datos que permite acceder a información biológica.
# Entrez permite consultar sus bases de datos desde Python.

from Bio import Entrez

# Para ejecutar consultas reales, cambia esta variable a True
# e indica tu correo electrónico en Entrez.email.
EJECUTAR_CONSULTA_NCBI = False

if EJECUTAR_CONSULTA_NCBI:
    # Es obligatorio indicar un correo electrónico de contacto.
    Entrez.email = "tu_correo@ejemplo.com"

    ## Buscar registros:

    # esearch(): permite buscar registros en una base de datos.
    # db="nucleotide": busca secuencias de nucleótidos.
    # term="BRCA1[Gene] AND human[Organism]": busca el gen BRCA1 en humanos.

    busqueda = Entrez.esearch(
        db="nucleotide",
        term="BRCA1[Gene] AND human[Organism]",
        retmax=5
    )

    resultado = Entrez.read(busqueda)
    busqueda.close()

    # Obtener los identificadores de los registros encontrados.
    ids = resultado["IdList"]
    print(ids)

    if ids:
        ## Descargar información de un registro:

        # efetch(): permite recuperar los registros encontrados.
        # rettype="fasta": descargar las secuencias en formato FASTA.
        # retmode="text": obtener la información como texto.

        archivo = Entrez.efetch(
            db="nucleotide",
            id=ids[0],
            rettype="fasta",
            retmode="text"
        )

        # Leer la secuencia descargada.
        registro_ncbi = SeqIO.read(archivo, "fasta")
        archivo.close()

        print(registro_ncbi.id)
        print(registro_ncbi.seq)
    else:
        print("La búsqueda no ha devuelto registros.")
else:
    print("Consulta NCBI desactivada. Para ejecutarla, revisa EJECUTAR_CONSULTA_NCBI y Entrez.email.")

""" IMPORTANTE:
Para utilizar Entrez es necesario cumplir las normas de acceso del NCBI.
Se recomienda identificar las consultas mediante un correo electrónico,
limitar las peticiones y utilizar la API de forma responsable.
"""


# 8. TRABAJAR CON ESTRUCTURAS PROTEICAS (PDB)

# Bio.PDB permite trabajar con estructuras tridimensionales de proteínas.
# Es especialmente útil en biología estructural y análisis de interacciones moleculares.

from Bio.PDB import PDBParser

## Leer un archivo PDB:

# Crear el parser.
parser = PDBParser(QUIET=True)

# Leer el archivo PDB.
# Este ejemplo necesita un archivo llamado "estructura.pdb" en la misma carpeta.
if os.path.exists("estructura.pdb"):
    estructura = parser.get_structure("proteina", "estructura.pdb")

    # Una estructura contiene modelos, cadenas, residuos y átomos.


    ## Obtener información de la estructura:

    # Obtener todos los modelos.
    for modelo in estructura:
        print(modelo.id)

    # Obtener las cadenas de cada modelo.
    for modelo in estructura:
        for cadena in modelo:
            print(cadena.id)

    # Obtener los residuos de una cadena.
    for modelo in estructura:
        for cadena in modelo:
            for residuo in cadena:
                print(residuo.resname)
                print(residuo.id)

    # Obtener los átomos de una cadena.
    for modelo in estructura:
        for cadena in modelo:
            for residuo in cadena:
                for atomo in residuo:
                    print(atomo.name)
                    print(atomo.coord)
else:
    print("No se ha encontrado 'estructura.pdb'. Se omite el ejemplo PDB.")

""" IMPORTANTE:
La estructura jerárquica de Bio.PDB es:
Structure → Model → Chain → Residue → Atom.

Esto permite analizar la organización tridimensional de las proteínas,
sus residuos y las coordenadas espaciales de sus átomos.
"""


# 9. RESUMEN DE LAS FUNCIONES MÁS IMPORTANTES

# Seq(): crear secuencias biológicas.
# len(): obtener la longitud de una secuencia.
# count(): contar nucleótidos, aminoácidos o fragmentos.
# complement(): obtener la secuencia complementaria.
# reverse_complement(): obtener la reverso complementaria.
# transcribe(): transcribir ADN a ARN.
# back_transcribe(): convertir ARN en ADN.
# translate(): traducir ADN o ARN a proteína.
# gc_fraction(): calcular el contenido GC.
# molecular_weight(): calcular el peso molecular.
# SeqIO.parse(): leer varios registros de un archivo biológico.
# SeqIO.read(): leer un único registro.
# SeqIO.write(): guardar registros en archivos biológicos.
# PairwiseAligner(): realizar alineamientos de secuencias.
# Entrez.esearch(): buscar registros en bases de datos del NCBI.
# Entrez.efetch(): recuperar registros del NCBI.
# PDBParser(): leer estructuras tridimensionales de proteínas.
