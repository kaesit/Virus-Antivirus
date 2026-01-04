# 🛡️ Virüs/Antivirüs

> **Proje Türü:** Sistem Programlama / Güvenlik (Eğitim Amaçlı)  
> **Dil:** Python 3.x  
> **Kütüphane:** `pynput`

Bu proje, işletim sistemi seviyesinde giriş/çıkış (I/O) sinyallerinin nasıl yakalandığını (hooking) ve yönetildiğini göstermek amacıyla geliştirilmiştir. Temel olarak, modern **Kiosk Modu** uygulamalarının (örneğin AVM ekranları veya Güvenli Sınav Tarayıcıları) çalışma mantığını simüle eder.

---

## 🛠 Mimari Karar: Neden Tek Kod & Listener?

Bu projede klasik "Virüs (Kilitleyen) / Antivirüs (Açan)" şeklindeki iki ayrı program mantığı **bilinçli olarak kullanılmamıştır.** Bunun yerine **Event-Driven (Olay Güdümlü)** ve tekil bir yapı tercih edilmiştir.

### 1. "Deadlock" (Ölümcül Kilitlenme) Paradoksu
Eğer klavyeyi kilitleyen ayrı bir program (`locker.py`) çalıştırılsaydı, sistem tüm tuş vuruşlarını reddedeceği için kullanıcı klavyeyi tekrar açacak olan ikinci programı (`unlocker.py`) çalıştıracak komutları **yazamazdı**. 

Kullanıcı, kendi kilitlediği kapının anahtarını içeride unutmuş gibi olurdu. Bu yüzden kilit mekanizması ve kilit açma mekanizması **aynı döngü (loop) içinde** bulunmalıdır.

### 2. Hooking & Listener Yapısı
Bu proje, bir döngü içerisinde sürekli olarak klavye olaylarını dinler (`Listener`).
* **Normal Durum:** `suppress=True` parametresi ile gelen tüm sinyalleri "yutar" ve işletim sistemine iletilmesini engeller.
* **Backdoor (Arka Kapı):** Kod içerisinde tanımlanan özel bir tuş (Örn: `ESC`), filtreye takılmadan döngüyü kırar. Bu yöntem, siber güvenlikte "Hooking with Exception" olarak bilinir.

---

## 🚀 Kurulum ve Kullanım

Projeyi kendi bilgisayarınızda test etmek için aşağıdaki adımları izleyin.

### Gereksinimler
Python yüklü olmalıdır. Ayrıca gerekli kütüphane kurulmalıdır:

```bash
pip install pynput