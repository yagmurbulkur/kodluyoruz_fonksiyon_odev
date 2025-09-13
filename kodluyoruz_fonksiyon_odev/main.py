# ÖDEV 1
#Kullanıcıdan pi değeri ve yarıçap bilgisi olarak dairenin alanını hesaplayan bir fonksiyon
def daire_alani():
    # Kullanıcıdan pi ve yarıçap bilgisini al
    pi = float(input("Pi değerini giriniz: "))
    r = float(input("Yarıçapı giriniz: "))

    # Alan hesaplama
    alan = pi * (r ** 2)

    # Sonucu yazdır
    print(f"Dairenin alanı: {alan}")

# Fonksiyonu çağır
daire_alani()



# ÖDEV 2
#Faktöriyel adında fonksiyon oluşturulur.Döngü kullanarak parametre olarak girilen sayının faktöriyeli hesaplanır.
#Format metodunu kullanılarak ekrana yazdırılır.

def faktoriyel(n):
    sonuc = 1
    for i in range(1, n+1):
        sonuc *= i
    print("{} sayısının faktöriyeli: {}".format(n,sonuc))


#Fonksiyonu çağır
sayi = int(input("Bir sayı giriniz: "))
faktoriyel(sayi)


# ÖDEV 3
#Kişinin fonksiyona doğum yılını vererek kaç yaşında olduğunu hesaplayan bir fonksiyon oluşturun.
import datetime
def yas_hesapla(dogum_yili):
    #Bugünkü yılı al
    simdiki_yil = datetime.datetime.now().year
    #Yas hesapla
    yas = simdiki_yil - dogum_yili
    print("Doğum yılınız: {} -> Yaşınız: {}".format(dogum_yili,yas))


#Kullanıcıdan doğum yılı al
yil = int(input("Doğum yılınızı giriniz: "))
yas_hesapla(yil)

# ÖDEV 4
# Doğum yılı ve isim bilgisi verilen fonksiyon kişinin emekli olup olmadığını
#söylesin.(kişi 65 yaşında ise emekli olur.)burada yaş hesabını yukarıdaki örnekteki
#fonksiyonu kullanarak yapsın..(Yani fonksiyon içinde fonksiyon kullanmanızı
#istiyorum.Kişi 65 yaşında ya da daha fazlaysa "Emekli oldunuz, yanıtını,65 yaşından küçükse
#emekliliğine kaç yılın kaldığını da hesaplayarak "(isim) emekliliğine (yıl) kaldı." yanıtını versin."
import datetime

# 1. Fonksiyon:Yaş hesapla
def yas_hesapla(dogum_yili):
    simdiki_yil = datetime.datetime.now().year
    yas = simdiki_yil - dogum_yili
    return yas #yaşı geri döndür

#2. Fonksiyon: Emeklilik durumu
def emeklilik_durumu(isim,dogum_yili):
    yas = yas_hesapla(dogum_yili) #diğer fonksiyonu kullan
    if yas >= 65:
        print("Emekli oldunuz.")
    else:
        kalan = 65 - yas
        print("{} emekliliğine {} yıl kaldı.".format(isim, kalan))

#Kullanıcıdan bilgi al
isim = input("Adınızı giriniz: ")
yil = int(input("Doğum yılınızı giriniz: "))

#fonksiyonu çağır
emeklilik_durumu(isim, yil)