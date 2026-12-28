# Alternatif sürüm: yalnızca listeler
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
    kayitlar.append([ad, miktar, fiyat, tarih])
    print('Kayıt eklendi.')
    return True


def listele(kayitlar):
    if not kayitlar:
        print('Kayıt bulunamadı.')
    for k in kayitlar:
        print(f"{k[0]} | {k[1]} adet | {k[2]:.2f} TL | {k[3]}")


def ara(kayitlar, kelime):
    return [k for k in kayitlar if kelime.casefold() in k[0].casefold()]


def ozet_hesapla(kayitlar):
    toplam = sum(k[1] for k in kayitlar)
    deger = sum(k[1] * k[2] for k in kayitlar)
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
