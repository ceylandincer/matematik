def faktoriyel(sayi):
    sonuc=1
    for i in range (1,sayi+1):
        sonuc=sonuc*i
    return sonuc

def permütasyon(n,r):
    sonuc=faktoriyel(n)/faktoriyel(n-r)
    print(sonuc)

def üçgeninalanı(taban,yükseklik):
    sonuc=taban*yükseklik/2
    print(sonuc)

def daireçevre(r):
    sonuc=3.14*(2*r)
    print(sonuc)

def kombinasyon(ı,i):
    sonuc=faktoriyel(ı)/faktoriyel*faktoriyel(i)(ı-i)