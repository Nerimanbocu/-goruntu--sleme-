import cv2    #OpenCV kütüphanesi
import numpy as np


YOL = "resim/renk2.gif"
gorsel = cv2.imread(YOL)

if gorsel is None:
    print("Görsel Dosyası Boş Geldi, Lütfen Ayarlamayı Yapın ")
    gorsel = np.zeros((300, 400, 3),dtype=np.uint8)
    cv2.rectangle(gorsel, (50, 50), (350, 250), (0,165,255), -1)   #turuncu
    cv2.circle(gorsel, (200,150), 60, (255,0,0)) #mavi

#resmin künyesini elde etme

yukseklik, genislik, kanal = gorsel.shape

print("Görselin Boyutları", gorsel.shape)
print("Görselin Yuksekligi", yukseklik)
print("Görselin Genisligi", genislik)
print("Görselin Kanal", kanal)

cv2.imshow("1.Gorsel",gorsel)
cv2.waitKey(0)
cv2.destroyAllWindows()
