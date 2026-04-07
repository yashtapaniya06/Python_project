import qrcode

url = "https://www.youtube.com/"                     #url attached kari
file_path = "G:\\qrcode.png"                                #filepth+img_name

qr = qrcode.QRCode(                                             #library no use kari Qr code genrate karyo
    version=3,
    box_size=10,
    border=2
)
qr.add_data(url)                                                    #url qr code ma attached kari

img = qr.make_image()                                       #qrcode image genrate kari
img.save(file_path)                                             #je filepath apelo che, tya aa qrcode ne save karva
 
print("Qr code genrated succesfully!")   