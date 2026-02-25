# Histogram Esitleme

Bu proje, bir goruntunun kontrastini artirmak icin kullanilan Histogram Esitleme (Histogram Equalization) algoritmasini Python kullanarak gerceklestirir. Uygulama, verilen herhangi bir gorseli siyah-beyaz formata donusturur ve histogramini esitleyerek daha net bir goruntu elde edilmesini saglar.

## Kaynaklar

Projenin gelistirilmesinde asagidaki kaynaklardan yararlanilmistir:

- Formuller: [Medium - Histogram Esitleme](https://medium.com/5bayt/histogram-eşitleme-f3c5b4d9ea94)
- Mantik ve Teori: [YouTube - Histogram Equalization](https://www.youtube.com/watch?v=Cy047WWMVVw)

## Gereksinimler

Projenin calismasi icin gerekli kütüphaneler `requirements.txt` dosyasinda belirtilmistir:

- OpenCV (cv2)
- Matplotlib
- NumPy

Kurulum icin terminale su komutu yazabilirsiniz:

```bash
pip install -r requirements.txt
```

## Kullanim

Programi terminal uzerinden bir gorsel yolu belirterek calistirabilirsiniz. Program calistiginda orijinal gorseli, islenmis gorseli ve her ikisinin histogram grafiklerini 2x2 bir grid yapisinda gosterir.

```bash
python histogram_equalization.py <gorsel_yolu>
```

Ornek:

```bash
python histogram_equalization.py ./input_image/Unknown.jpeg
```

## Ozellikler

- Renkli gorselleri otomatik olarak gri seviyeye (grayscale) donusturur.
- Manuel olarak hesaplanan CDF (Kumulatif Dagilim Fonksiyonu) ile histogram esitleme yapar.
- Orijinal ve islenmis hallerini grafiklerle karsilastirmali olarak sunar.

## Ornek Sonuclar

Programin calistirilmasi sonucu elde edilen ornekler asagidadir:

### Ornek 1: Sehir Manzarasi

![Sonuc 1](result_Unknown.jpeg)

### Ornek 2: Yildizli Gece (Van Gogh)

![Sonuc 2](result_images.jpeg)
