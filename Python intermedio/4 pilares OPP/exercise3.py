"""
Herencia múltiple en Python

La herencia múltiple es un concepto de la programación orientada a objetos que permite que una clase herede atributos y 
métodos de dos o más clases padre.`

Sus principales usos son combinar funcionalidades de diferentes clases, reutilizar código, 
separar responsabilidades y crear objetos que tengan varias capacidades.
Por ejemplo, podemos crear un Smartphone que herede de una clase Camera y otra llamada MusicPlayer. 
De esta manera, el Smartphone puede tomar fotografías y reproducir música sin necesidad de implementar nuevamente esos métodos.
Una consideración importante de la herencia múltiple es el orden de resolución de métodos (MRO), 
que determina en qué orden Python busca un método cuando varias clases heredadas tienen métodos con el mismo nombre.
En conclusión, la herencia múltiple permite construir clases más flexibles y reutilizar funcionalidades de diferentes clases, 
aunque debe utilizarse de manera organizada para evitar conflictos entre métodos.
"""

class Camera:
    def take_photo(self):
        return "Taking a photo..."


class MusicPlayer:
    def play_music(self):
        return "Playing music..."


class Smartphone(Camera, MusicPlayer):
    def __init__(self, brand):
        self.brand = brand


def main():
    phone = Smartphone("Samsung")

    print("Brand:", phone.brand)
    print(phone.take_photo())
    print(phone.play_music())


if __name__ == "__main__":
    main()
