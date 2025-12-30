# User Service V2 Test Framework

Bu proje, Python kullanılarak geliştirilmiş basit bir sipariş (order) servisini,
test edilebilir ve anlaşılır bir yapı ile oluşturmak amacıyla yapılmıştır.

Proje; servis katmanı, repository katmanı, API katmanı ve test yapısını birlikte içerir.

---

##  Projenin Amacı

- Python ile backend servis mantığını öğrenmek
- Katmanlı mimari (Service – Repository – API) kavramını anlamak
- Pytest kullanarak unit test yazma pratiği yapmak
- FastAPI ile basit bir REST API geliştirmek
- GitHub portföyü için temiz ve anlaşılır bir proje oluşturmak

---

##  Proje Yapısı

user_service_v2_test_framework/

- order_service.py        → İş kurallarının olduğu servis katmanı
- repository.py           → Veri işlemlerini yöneten katman
- main.py                 → FastAPI uygulaması (API katmanı)
- test_order_service.py   → order_service için yazılmış testler
- README.md               → Proje açıklaması
- requirements.txt        → Projede kullanılan kütüphaneler

---

##  Dosyaların Görevleri

### repository.py
Siparişin kaydedilmesini simüle eder.  
Gerçek bir veritabanı yerine basit bir yapı kullanır.  
Service katmanı bu dosyayı çağırır.

### order_service.py
İş kurallarının bulunduğu ana katmandır.  
Kullanıcı ID ve fiyat kontrolleri burada yapılır.  
Hatalı durumlarda hata fırlatır.

### main.py
FastAPI kullanılarak oluşturulmuş API katmanıdır.  
Dış dünyadan gelen HTTP isteklerini alır.  
İşlemleri order_service üzerinden yürütür.

### test_order_service.py
Pytest kullanılarak yazılmış unit testleri içerir.  
Geçerli ve geçersiz senaryolar test edilir.  
Servisin doğru çalıştığı kontrol edilir.

---

##  Testleri Çalıştırma

Terminalde proje klasöründeyken:

pytest

Tüm testlerin başarılı şekilde geçmesi beklenir.

---

##  API’yi Çalıştırma

Terminalden:

uvicorn main:app --reload

Tarayıcıdan erişim:

- http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

---

## Kullanılan Teknolojiler

- Python
- FastAPI
- Pytest
- Uvicorn

---

##  Not

Bu proje öğrenme ve kendini geliştirme amacıyla yapılmıştır.  
QA ve backend temellerini birlikte göstermek için sade tutulmuştur.
