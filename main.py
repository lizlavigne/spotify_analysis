import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Analiz başlıyor: Matplotlib ve Seaborn kullanılacak.")

# 1. Veri Yükleme
try:
    df = pd.read_csv("spotify_songs.csv")

    # 2. Veri İnceleme ve Hazırlama
    print("Veri bilgisi (Data Info) kontrol ediliyor...")
    # df.info() # (Çok uzun olduğu için çıktıda gizlendi)

    columns_of_interest = ['track_popularity', 'danceability', 'energy', 'tempo', 'acousticness']
    
    # İlgili sütunların özet istatistikleri
    print("\nİlgili Sütunların Özet İstatistikleri:")
    print(df[columns_of_interest].describe())
    
    # Eksik veri kontrolü ve veri tipi dönüşümü (önlem olarak)
    for col in columns_of_interest:
        df[col] = pd.to_numeric(df[col], errors='coerce')
        
    print("\nDönüşüm Sonrası Eksik Veri Sayıları:")
    print(df[columns_of_interest].isnull().sum())
    
    # Analiz için eksik verileri içeren satırları kaldıralım
    df_cleaned = df.dropna(subset=columns_of_interest)
    
    # 3. Korelasyon Analizi (Sayısal)
    correlation_matrix = df_cleaned[columns_of_interest].corr()
    
    print("\nKorelasyon Matrisi:")
    print(correlation_matrix)
    
    print("\nPopülerlik ile Diğer Özelliklerin Korelasyonu:")
    print(correlation_matrix['track_popularity'].sort_values(ascending=False))

    # 4. Görselleştirme (Seaborn ve Matplotlib ile)
    
    # Veri seti çok büyük (~32k satır). Hepsini çizdirmek hem yavaş olur 
    # hem de "overplotting" (nokta yığını) nedeniyle grafiği okunaksız yapar.
    # Bu yüzden 5000 satırlık rastgele bir örneklem alıyoruz.
    if len(df_cleaned) > 5000:
        df_sample = df_cleaned.sample(n=5000, random_state=42)
    else:
        df_sample = df_cleaned
        
    print(f"\nGrafikler için {len(df_sample)} satırlık örneklem kullanılıyor.")

    # Grafikler için bir stil belirleyelim
    sns.set_theme(style="whitegrid")

    # Fonksiyon: Serpilme grafiği ve regresyon çizgisi oluşturur
    def create_regplot(data, x_col, y_col, x_title, y_title, filename):
        plt.figure(figsize=(10, 6))
        
        # sns.regplot kullanarak hem serpilme (scatter) hem de regresyon (trend)
        # çizgisini tek komutta çiziyoruz.
        sns.regplot(
            data=data,
            x=x_col,
            y=y_col,
            scatter_kws={'alpha': 0.3},  # Noktaların şeffaflığı (overplotting için)
            line_kws={'color': 'red'}    # Regresyon çizgisinin rengi
        )
        
        plt.title(f'{y_title} vs. {x_title}', fontsize=16)
        plt.xlabel(x_title, fontsize=12)
        plt.ylabel(y_title, fontsize=12)
        
        # Grafiği PNG dosyası olarak kaydet
        plt.savefig(filename)
        print(f"'{filename}' dosyası oluşturuldu.")
        
        # Bir sonraki grafiğe temiz bir başlangıç yapmak için figürü kapat
        plt.clf()

    # Grafikleri oluşturma
    create_regplot(df_sample, 
                   'danceability', 'track_popularity', 
                   'Dans Edilebilirlik', 'Popülerlik',
                   'popularity_vs_danceability.png')
    
    create_regplot(df_sample, 
                   'energy', 'track_popularity', 
                   'Enerji', 'Popülerlik',
                   'popularity_vs_energy.png')
    
    create_regplot(df_sample, 
                   'tempo', 'track_popularity', 
                   'Tempo (BPM)', 'Popülerlik',
                   'popularity_vs_tempo.png')
    
    create_regplot(df_sample, 
                   'acousticness', 'track_popularity', 
                   'Akustiklik', 'Popülerlik',
                   'popularity_vs_acousticness.png')

    print("\nAnaliz tamamlandı. Korelasyon matrisi hesaplandı ve 4 adet serpilme grafiği (PNG) oluşturuldu.")

except Exception as e:
    print(f"Bir hata oluştu: {e}")