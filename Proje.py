import datetime as dt
from time import timezone
import requests

#API_KEY = "********************************"

key: str = input("API Key giriniz: ")
sehir: str = input("Şehir seçiniz: ")
sicaklik_esigi: float = float(input("Sıcaklık eşiği giriniz: "))

esik_ustu: bool = False

#Veriyi API'dan çeker
def veri_cekme(API_KEY, CITY):
    BASE_URL: str = "https://api.openweathermap.org/data/2.5/weather?"
    url = BASE_URL + "appid=" + API_KEY + "&q=" + CITY
    response = requests.get(url).json()

    if int(response['cod']) == 401:
        raise ValueError("Geçersiz API Key girdiniz.")
    elif int(response['cod']) == 404:
        raise ValueError(f"'{CITY}' şehri bulunamadı.")

    return response

#API Key ve adresin doğru girildiğini kontrol eder
try:
    veri = veri_cekme(key, sehir)
except ValueError as e:
    print(e)
    exit()

#Sıcaklığı kelvin'den celcius'a çevirir
def kelvin_celcius(kelvin):
    celcius: float = kelvin - 273.15
    return celcius

#En düşük sıcaklığı hesaplar
def min_sicaklik():
    veri = veri_cekme(key, sehir)
    min_kelvin = veri['main']['temp_min']
    return round(kelvin_celcius(min_kelvin), 1)

#En yüksek sıcaklığı hesaplar
def max_sicaklik():
    veri = veri_cekme(key, sehir)
    max_kelvin = veri['main']['temp_max']
    return round(kelvin_celcius(max_kelvin), 1)

#Sıcaklığı hesaplar
def sicaklik():
    veri = veri_cekme(key, sehir)
    sicaklik = veri['main']['temp']
    return round(kelvin_celcius(sicaklik), 1)

#Ortalama sıcaklığı hesaplar
def ort_sicaklik():
    ortalama_sicaklik = max_sicaklik() + min_sicaklik()
    return round(ortalama_sicaklik / 2, 1)

#Sıcaklıgın eşik ısının üstünde olup olmadığını kontrol eder
def esik(esik_ustu):
    veri = veri_cekme(key, sehir)
    sicaklik_kelvin = veri['main']['temp']
    sicaklik_celcius = kelvin_celcius(sicaklik_kelvin)
    if sicaklik_celcius >= sicaklik_esigi:
        esik_ustu = True
    return esik_ustu

#Hissedilen sıcaklığı hesaplar
def hissedilen():
    veri = veri_cekme(key, sehir)
    hissedilen_kelvin = veri['main']['feels_like']
    return round(kelvin_celcius(hissedilen_kelvin), 1)


nem = veri['main']['humidity']               # Nem
aciklama = veri['weather'][0]['description'] # Açıklama
ruzgar_hizi = veri['wind']['speed']          # Rüzgar hızı

#Gün doğumu ve batımı
gundogumu = dt.datetime.fromtimestamp(veri['sys']['sunrise'] + veri['timezone'], tz=dt.timezone.utc).strftime('%H:%M:%S')
gunbatimi = dt.datetime.fromtimestamp(veri['sys']['sunset'] + veri['timezone'], tz=dt.timezone.utc).strftime('%H:%M:%S')


print(f"{sehir} şehrinde sıcaklık {sicaklik()}°C ")
print(f"{sehir} şehrinde minimum sıcaklık {min_sicaklik()}°C ")
print(f"{sehir} şehrinde ortalama sıcaklık {ort_sicaklik()}°C ")
print(f"{sehir} şehrinde nem {nem}%")
print(f"{sehir} şehrinde rüzgar hızı {ruzgar_hizi}m/s ")
print(f"{sehir} şehrinde güneş {gundogumu} saatinde doğar")
print(f"{sehir} şehrinde güneş {gunbatimi} saatinde batar")
if esik(esik_ustu) == True:
    print(f"{sehir} şehrinde sıcaklık eşik sıcaklığın üstündedir")
else:
    print(f"{sehir} şehrinde sıcaklık eşik sıcaklığın altındadır")