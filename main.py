import pynput
from pynput import keyboard

# --- BİLGİLENDİRME ---
# Bu program eğitim amaçlıdır. "Global Input Hook" mantığını gösterir.
# Kiosk uygulamaları veya güvenli sınav tarayıcılarında (SEB) kullanılan
# temel mantığın basitleştirilmiş halidir.
# ---------------------


def on_press(key):
    """
    Tuşa basıldığında çalışacak fonksiyon.
    Burada normalde tuşları engelliyoruz (suppress=True olduğu için).
    Ancak 'kurtarıcı' tuşu kontrol ediyoruz.
    """
    try:
        # Eğer basılan tuş ESC ise döngüyü kır ve programı kapat (Kilidi Aç)
        if key == keyboard.Key.esc:
            print("Kilit Açma Komutu Algılandı. Sistem serbest bırakılıyor...")
            return False  # Listener'ı durdurur

    except Exception as e:
        pass


def lock_keyboard():
    print("KLAVYE KİLİTLENDİ!")
    print("Test amacıyla şu an hiçbir tuş (ESC hariç) çalışmayacaktır.")
    print("Kilidi açmak için 'ESC' tuşuna basın.")

    # suppress=True: Bu parametre basılan tuşların sisteme gitmesini engeller.
    # Yani klavye fiziksel olarak çalışır ama Windows/Linux tuşu yok sayar.
    with keyboard.Listener(on_press=on_press, suppress=True) as listener:
        listener.join()


if __name__ == "__main__":
    lock_keyboard()
    print("Program sonlandı, klavye tekrar aktif.")
