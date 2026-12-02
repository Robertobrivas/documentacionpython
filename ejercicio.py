from collections.abc import Sequence
# EJERCICIO: documentar código Python
#
# Tareas:
#   1. Añade type hints a todas las funciones y métodos.
#   2. Escribe un docstring estilo Google en el módulo, en cada función,
#      en cada clase y en cada método público.
#   3. Incluye una sección Example con doctest en al menos 3 funciones/métodos.
#   4. Comprueba tu trabajo:
#        - Pasa el ratón sobre una función en VS Code.
#        - python -c "import ejercicio; help(ejercicio.Alumno)"
#        - python -m doctest -v ejercicio.py


def calcular_media(notas:Sequence[float])->float:
    """calcula la media de las notas.

    Args:
        notas: lista de las notas del alumno

    Returns:
        Devuelve la media de las notas del alumno

    Example:
        >>> calcular_media([5.5,5.5,4.5])
        5.16
    """
    if not notas:
        raise ValueError("La lista de notas no puede estar vacía")
    return round(sum(notas) / len(notas), 2)


def es_aprobado(nota:float, minimo:float=5.0)->float:
    """Define si una nota esta aprobada teniendo en cuenta el minimo.

    Args:
        nota: la nota de la asignatura
        minimo: el minimo que se acepta como aprobado

    Returns:
        devuelve true o false si la nota esta aprobada o no
    
    Example:
        >>> es_aprobado(6.7,5.0)
        true
    
    """
    return nota >= minimo


def clasificar_nota(nota:float)->str:
    """clasifica la nota.

    Args:
        nota: la nota de la asignatura
    
    Returns:
        devuelve el valor en string de la nota si esta aprobada, suspensa,etc
    
    Example:
        >>> clasificar_nota(6.7)
        "Aprobado"
    
    """
    if not 0 <= nota <= 10:
        raise ValueError("La nota debe estar entre 0 y 10")
    if nota < 5:
        return "Suspenso"
    if nota < 7:
        return "Aprobado"
    if nota < 9:
        return "Notable"
    return "Sobresaliente"


class Alumno:
    """Representa a un alumno con sus notas

    Attributes:
        nombre: nombre del alumno
        notas: notas del alumno en una lista

    Example:
        >>> alumno=Alumno("Rober",[7,9,10,2])
        >>> alumno.agregar_nota(8)
        >>> alumno.media()
        7
    """
    def __init__(self, nombre, notas=None):
        """Crea un alumno

        Args:
            nombre: nombre del alumno
            notas: notas iniciales del alumno sino se indica empieza sin notas
        """
        self.nombre = nombre
        self.notas = notas if notas is not None else []

    def agregar_nota(self, nota:float):
        """Agrega una nota al alumno

        Args:
            nota: la nota a añadir
        
        Raises:
            ValueError: si las notas no estan entre 0 y 10

        Example:
            >>> agregar_nota(6.7)

        
        """
        if not 0 <= nota <= 10:
            raise ValueError("La nota debe estar entre 0 y 10")
        self.notas.append(nota)

    def media(self) ->float:
        """calcula la media de notas de un alumno
        
        Returns:
            devuelve la media de las notas del alumno
        
        
        """
        return calcular_media(self.notas)

    def esta_aprobado(self):
        """define si la nota esta aprobada

        Returns:
            retorna true o false de la media.
        
        Examples:
            >>> esta_aprobado()
            true
        """
        return es_aprobado(self.media())


class Aula:
    """Representa a un aula de alumnos
   
       Attributes:
           nombre: nombre de la clase
           alumnos: lista de los alumnos de la clase
   
       Example:
           >>> aula=Aula("DAM")
           >>> aula.matricular("Rober")
           >>> aula.buscar_alumno("Rober")
           "Rober"
           >>> aula.mejor_alumno()
           10
    """
    def __init__(self, nombre):
        self.nombre = nombre
        self.alumnos = []

    def matricular(self, alumno):
        """matricula a un alumno en el aula

        Args:
            alumno: el alumno que se añade al aula
        
        Example:
            >>> aula.matricular("Rober")
        """
        self.alumnos.append(alumno)

    def buscar_alumno(self, nombre:str):
        """busca un alumno en el aula y lo devuelve

        Args:
            nombre: el nombre del alumno a buscar

        Returns:
            retorna el nombre del alumno si esta en el aula
        
        Example:
            >>> aula.buscar_alumno("rober")
            rober
        
        """
        for alumno in self.alumnos:
            if alumno.nombre.lower() == nombre.lower():
                return alumno
        return None

    def mejor_alumno(self):
        """retorna el alumno con su nota media
        Returns:
            retorna el nombre del alumno y su nota media
        
        
        """
        if not self.alumnos:
            return None
        return max(self.alumnos, key=lambda alumno: alumno.media())