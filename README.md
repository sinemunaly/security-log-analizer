# Güvenlik Log Analizi ve Olay Takip Sistemi
EBLG443 — Tasarım Kalıpları | v0.2

CSV ve JSON giriş kayıtlarını ortak modele dönüştüren, şüpheli girişleri tespit eden ve olay durumlarını yöneten yerel Python prototipi.

## Çalıştırma
Python 3.10+ ile proje kökünde `python main.py` komutunu çalıştırıyorum ilk. Olay yönetimi için `python main.py --interactive` kullanıyorum

## Tasarım kalıpları
| Kalıp | Dosya | Amaç |
|---|---|---|
| Adapter | log_reader.py | CSV/JSON uyarlama |
| Builder | analysis_config.py | Analiz yapılandırması |
| Strategy | detection.py | Değiştirilebilir tespit algoritmaları |
| State | incident.py | İzinli durum geçişleri |


## Yeni Eklenen Tasarım Kalıpları

### Singleton

Güvenlik olayları üzerinde yapılan işlemlerin geçmişini
tek bir nesnede tutmak için kullanıldı

### Command

Olayları incelemeye alma, çözme ve işlem geçmişini
görüntüleme işlemleri ayrı komut sınıflarına ayrıldı

## Yeni Özellikler

- İşlem geçmişinin tutulması
- İşlem saatinin kaydedilmesi
- Başarılı işlemlerin listelenmesi
- Komutların ayrı sınıflar üzerinden çalıştırılması

İşlem geçmişi program açık olduğu sürece bellekte tutuluyo

## Güncel Test Sonuçları

- Mevcut sistem testleri: 9 başarılı
- Singleton testleri: 2 başarılı
- Command testleri: 3 başarılı
- Toplam: 14 başarılı test

Son test süresi: 0.30 saniye.

Güncelleme tarihi: 16.12.2026

