> # Spotify Şarkı Popülerliği Müzikal Özellik Analizi
>
> Bu proje, `spotify_songs.csv` veri setini kullanarak şarkı popülerliği ile çeşitli müzikal özellikler (dans edilebilirlik, enerji, tempo ve akustiklik) arasındaki ilişkiyi analiz etmektedir.
>
> ## 🎯 Amaç
>
> Projenin temel amacı şu sorulara yanıt aramaktır:
>
> * Popüler şarkıların "dans edilebilirlik" (danceability) veya "enerji" (energy) seviyeleri, daha az popüler şarkılara göre belirgin şekilde daha mı yüksek?
> * Bir şarkının "tempo" (BPM) veya "akustikliği" (acousticness) ile popülerliği arasında istatistiksel olarak anlamlı bir bağ var mı?
>
> ## 📊 Kullanılan Veri Seti
>
> * **Dosya Adı:** `spotify_songs.csv`
> * **Analizde Kullanılan Temel Sütunlar:**
>   * `track_popularity`: Şarkının popülerlik puanı (0-100).
>   * `danceability`: Şarkının dans etmeye uygunluğu.
>   * `energy`: Şarkının enerji seviyesi.
>   * `tempo`: Şarkının hızı (Dakika Başına Vuruş - BPM).
>   * `acousticness`: Şarkının akustik olma derecesi.
>
> ## 🛠️ Kullanılan Araçlar ve Yöntemler
>
> * **Dil:** Python
> * **Kütüphaneler:**
>   * `pandas`: Veri yükleme, temizleme ve korelasyon matrisi hesaplama.
>   * `matplotlib` & `seaborn`: Veri görselleştirme (dağılım grafikleri).
> * **Analiz Yöntemleri:**
>   * **Korelasyon Analizi:** Değişkenler arasındaki doğrusal ilişkinin gücünü ve yönünü ölçmek için kullanıldı.
>   * **Dağılım Grafikleri (Scatter Plots):** Popülerlik ile diğer özellikler arasındaki ilişkiyi `seaborn.regplot` kullanarak görselleştirmek ve trend çizgisini (regresyon) incelemek için kullanıldı.
>
> ## 📈 Bulgular ve Sonuç
>
> Yaptığımız analizler, popülerlik ile incelenen müzikal özellikler arasında **güçlü bir doğrusal ilişki olmadığını** ortaya koymuştur.
>
> ### Korelasyon Değerleri
>
> `track_popularity` sütunu ile diğer özellikler arasındaki korelasyon katsayıları şu şekildedir:
>
> | **Özellik** | **Korelasyon Katsayısı** | **Yorum**              |
> | ------------------ | -------------------------------- | ---------------------------- |
> | `energy`         | -0.109                           | Çok Zayıf Negatif İlişki |
> | `tempo`          | -0.005                           | Nötr (İlişki Yok)         |
> | `danceability`   | +0.065                           | Çok Zayıf Pozitif İlişki |
> | `acousticness`   | +0.085                           | Çok Zayıf Pozitif İlişki |
>
> ### Görsel Sonuçlar
>
> Oluşturulan dağılım grafikleri (`regplot`), bu zayıf ilişkileri görsel olarak doğrulamaktadır. Tüm grafiklerde regresyon (trend) çizgisi neredeyse yataydır; bu da **$x$** eksenindeki özelliğin (örn. Enerji) artmasının veya azalmasının, **$y$** eksenindeki popülerliği belirgin bir şekilde etkilemediğini gösterir.

> ### Genel Yorum
>
> Bu veri setine dayanarak, bir şarkının popülerliğini belirleyen faktörlerin; dans edilebilirlik, enerji, tempo veya akustiklik gibi basit müzikal özelliklerden ziyade, **çok daha karmaşık faktörlere** (örn. pazarlama, sanatçının kendi popülerliği, kültürel trendler, çalma listesi yerleşimleri vb.) bağlı olduğu sonucuna varılabilir.
>
