import cv2
import matplotlib.pyplot as plt
import numpy as np
import sys


def fotografin_histogramini_olustur(foto, L):
    histogram, bins = np.histogram(foto, bins=L, range=(0, L))
    return histogram


def normallestirilmis_histogram_olustur(foto, L):
    histogram = fotografin_histogramini_olustur(foto, L)
    return histogram / foto.size # foto.size = M*N


def kumulatif_dagilimi_olustur(p_r_r):
    return np.cumsum(p_r_r)


def histogram_esitleme(foto, L):
    p_r_r = normallestirilmis_histogram_olustur(foto, L)
    kumulatif_dagilim = kumulatif_dagilimi_olustur(p_r_r)
    donusum_fonksiyonu = (L-1) * kumulatif_dagilim
    shape = foto.shape
    ravel = foto.ravel() # (800x600) -> 480000
    hist_es_foto = np.zeros_like(ravel)
    for i, pixel in enumerate(ravel):
        hist_es_foto[i] = donusum_fonksiyonu[pixel]
    return hist_es_foto.reshape(shape).astype(np.uint8)


def main():
    dosya_yolu = sys.argv[1]
    L = 2**8
    
    # Görüntüyü grayscale (siyah-beyaz) olarak okuma
    foto = cv2.imread(dosya_yolu, 0)

    if foto is None:
        print(f"Hata: '{dosya_yolu}' dosyası okunamadı. Lütfen yolu kontrol edin.")
        return

    # Histogram eşitleme işlemini yapma
    hist_es_foto = histogram_esitleme(foto, L)

    # Görselleştirme (2x2 Grid)
    fig, axs = plt.subplots(2, 2, figsize=(12, 10))

    # 1. Orijinal Görüntü
    axs[0, 0].imshow(foto, cmap="gray")
    axs[0, 0].set_title("Orijinal Görüntü")
    axs[0, 0].axis("off")

    # 2. Eşitlenmiş Görüntü
    axs[0, 1].imshow(hist_es_foto, cmap="gray")
    axs[0, 1].set_title("Histogram Eşitlenmiş Görüntü")
    axs[0, 1].axis("off")

    # 3. Orijinal Histogram
    axs[1, 0].hist(foto.ravel(), bins=256, range=(0, 256), color='black')
    axs[1, 0].set_title("Orijinal Histogram")
    axs[1, 0].set_xlabel("Piksel Değeri")
    axs[1, 0].set_ylabel("Frekans")

    # 4. Eşitlenmiş Histogram
    axs[1, 1].hist(hist_es_foto.ravel(), bins=256, range=(0, 256), color='black')
    axs[1, 1].set_title("Eşitlenmiş Histogram")
    axs[1, 1].set_xlabel("Piksel Değeri")
    axs[1, 1].set_ylabel("Frekans")

    plt.tight_layout()
    
    # Sonucu kaydet
    cikti_adi = f"result_{os.path.basename(dosya_yolu)}"
    plt.savefig(cikti_adi)
    print(f"Sonuc '{cikti_adi}' olarak kaydedildi.")
    
    plt.show()


if __name__ == "__main__":
    import os
    main()