import qrcode
url=input("enter your url ")
filename=input("filename : ")
if not(filename.endswith(".png")):
    filename = filename + ".png"

img = qrcode.make(url)
img.save(filename) 