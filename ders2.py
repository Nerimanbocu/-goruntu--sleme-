import cv2    #OpenCV kütüphanesi
import numpy as np #Matematiksel Matris Kütüphanesi

def resim_alma():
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
    
def kamera_alma():
    print("Kamera Fonksiyonu Çalışmaya Başladı...")
    kamera = cv2.VideoCapture(0)
    if not kamera.isOpened():
        print("Kamera Çalışmadı")
        return
    while True:
        ok, kare = kamera.read()
        if not ok:
            break
        kare = cv2.resize(kare, (400,300))
        kare = cv2.flip(kare, 1)
        cv2.imshow("Kamera Çalışıyor",kare)

        if cv2.waitKey(1) & 0xFF == ord("q"):
           break
    kamera.release()
    cv2.destroyAllWindows

    
if __name__=="__main__":
    print("Görüntü İşleme Workshop --> Resim Video Kamera Uygulaması")
    resim_alma()
    kamera_alma()
