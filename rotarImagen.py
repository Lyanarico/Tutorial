from PIL import Image

img = Image.open("gato.jpg")

img_rotada = img.rotate(90)
img_rotada.show()