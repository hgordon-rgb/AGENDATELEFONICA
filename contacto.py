class Contacto:

    def __init__(self, nombre, telefono, correo,
                 categoria, edad, favorito):

        # Atributos encapsulados
        self.__nombre = nombre
        self.__telefono = telefono
        self.__correo = correo
        self.__categoria = categoria
        self.__edad = edad
        self.__favorito = favorito

    def obtener_datos(self):
        return (
            self.__nombre,
            self.__telefono,
            self.__correo,
            self.__categoria,
            self.__edad,
            "Sí" if self.__favorito else "No"
        )

    def obtener_nombre(self):
        return self.__nombre

    def obtener_categoria(self):
        return self.__categoria

    def es_favorito(self):
        return self.__favorito

    def obtener_edad(self):
        return self.__edad