# Eczane İlaç ve Stok Kayıt Defteri
from datetime import date


def kayit_ekle(kayitlar):
    ad = input('İlaç adı: ').strip()
    try:
        miktar = int(input('Stok miktarı: '))
        fiyat = float(input('Birim fiyat (TL): ').replace(',', '.'))
        tarih = date.fromisoformat(input('Kayıt tarihi (YYYY-MM-DD): ')).isoformat()
        if not ad or miktar < 0 or not 0 <= fiyat < float('inf'):
            raise ValueError
    except ValueError:
        print('Geçersiz bilgi. Kayıt eklenmedi.')
        return False
    kayitlar.append({'ad': ad, 'miktar': miktar, 'fiyat': fiyat, 'tarih': tarih})
    print('Kayıt eklendi.')
    return True


def listele(kayitlar):
    if not kayitlar:
        print('Kayıt bulunamadı.')
    for k in kayitlar:
        print(f"{k['ad']} | {k['miktar']} adet | {k['fiyat']:.2f} TL | {k['tarih']}")


def ara(kayitlar, kelime):
    return [k for k in kayitlar if kelime.casefold() in k['ad'].casefold()]


def ozet_hesapla(kayitlar):
    toplam = sum(k['miktar'] for k in kayitlar)
    deger = sum(k['miktar'] * k['fiyat'] for k in kayitlar)
    return toplam, deger


def menu():
    kayitlar = []
    while True:
        print('\n--- ECZANE STOK DEFTERİ ---')
        print('1. Kayıt ekle\n2. Listele\n3. İlaç ara\n4. Stok özeti\n5. Çıkış')
        secim = input('Seçiminiz: ')
        if secim == '1':
            kayit_ekle(kayitlar)
        elif secim == '2':
            listele(kayitlar)
        elif secim == '3':
            listele(ara(kayitlar, input('Aranan ilaç: ')))
        elif secim == '4':
            toplam, deger = ozet_hesapla(kayitlar)
            print(f'Toplam stok: {toplam} adet\nToplam stok değeri: {deger:.2f} TL')
        elif secim == '5':
            print('Program kapatıldı.')
            break
        else:
            print('Geçersiz seçim. Tekrar deneyin.')


if __name__ == '__main__':
    menu()
