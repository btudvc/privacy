# Gizlilik politikaları

Bütün uygulamalarımın gizlilik sayfaları burada, hepsi aynı kalıpta. Yayın: GitHub Pages, ana dal.

| Uygulama | Adres |
|---|---|
| TinyBeak Launcher | https://btudvc.github.io/privacy/blessui/ |
| Bless Icons | https://btudvc.github.io/privacy/blessicons/ |

## Yeni uygulama eklemek

1. `blessui` klasörünü uygulamanın kısa adıyla kopyala (küçük harf, boşluksuz). Adres `.../privacy/<kısa ad>/` olur ve bir daha değişmez: Play Console ve uygulama ona bağlanır.
2. `icon.png` (192x192) ve `policy.json` dosyalarını uygulamaya göre yaz. Türkçe ve İngilizce aynı şeyleri aynı sırada söyler.
3. `python build.py`, ardından sayfaya telefonda ve bilgisayarda bak.
4. Yukarıdaki tabloya ekle.

## Kurallar

- **Önce kod, sonra metin.** Her cümle uygulamanın koduna bakılarak yazılır: izinler, internet adresleri, telefonda saklananlar, yedeğe girenler, kütüphaneler.
- Telefondan çıkan her şey için üç soru cevaplanır: ne çıkıyor, kime gidiyor, orada ne kadar kalıyor.
- Uygulama veriyle yeni bir şey yapmaya başlarsa sayfa o sürümle birlikte güncellenir, `updated` tarihi değişir.
- Play Console'daki "Veri güvenliği" formu bu sayfayla aynı şeyi söyler.
- `common` bölümleri yalnızca hesabı ve sunucusu olmayan uygulamalar içindir. Hesabı ya da sunucusu olan uygulama kendi "saklama ve silme" metnini `more` içinde yazar ve hesap silme yolunu gösterir.
- `index.html` dosyaları elle düzenlenmez, `build.py` yapar.
