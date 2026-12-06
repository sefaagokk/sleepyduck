# Sleepy Duck web sitesi (sleepyduckgame.com.tr)

Bu klasör oyunun tanıtım sitesidir. Bu klasör herkese açık **sefaagokk/sleepyduck** reposundadır (gizli kodlar sleepyduck-code'da). `main` dalına `website/` altında yapılan her değişiklik, `.github/workflows/website-deploy.yml` ile Firebase Hosting'e (proje `sleppyduck-477a5`) kendiliğinden yayınlanır. Yayın sırasında Baloo 2 yazı tipi `build/fetch_fonts.py` ile indirilir.

## Kurallar
- **Sayfaların içeriğini elle değiştirme.** HTML dosyaları `build/build.py` ile üretilir. Metin ve tasarım değişiklikleri Sefa'nın Claude sohbetinde yapılıp bu repoya gönderilir. Hata görürsen düzeltme, Sefa'ya bildir.
- Sadece `sleppyduck-477a5` projesiyle çalış. Sefa'nın diğer Firebase projelerine (ör. zikirmatik) dokunma.
- Şifre, token, servis hesabı anahtarı yazma, saklama, sohbete yapıştırma. Anahtar sadece GitHub Secrets'ta durur.
- Her komuttan önce ne yapacağını bir cümleyle söyle. Sefa onaylamadan bir şey kurma. Komutlar Windows (PowerShell) için.

## Yayın nasıl çalışıyor
Kurulum tamamlandı, bilgisayarda bir şey kurmak gerekmiyor. GitHub Actions, Google Cloud'daki anahtarsız bağlantıyla (Workload Identity Federation: havuz `github`, sağlayıcı `sleepyduck-code`) `github-site-deployer` servis hesabına geçer. Bu hesabın sadece Firebase Hosting yetkisi var ve sadece Sefa'nın iki Sleepy Duck reposu kullanabilir (bu herkese açık repoda sadece `main` dalı). Elle yayın gerekirse GitHub › Actions › "Web sitesini yayınla" › **Run workflow**.

## Kontrol listesi
- Ana sayfa (İngilizce) ve `/tr/` açılıyor, sağ üstteki EN/TR düğmesi çalışıyor, yazı tipi yuvarlak hatlı Baloo.
- `/privacy`, `/terms`, `/delete-account`, `/support` ve Türkçeleri (`/tr/gizlilik`, `/tr/kosullar`, `/tr/hesap-silme`, `/tr/destek`) açılıyor.
- `/davet/culluk` adresi davet sayfasını gösteriyor.
- Var olmayan bir adres "This page fell asleep" sayfasını gösteriyor.

## Alan adı
Firebase konsolu › Hosting › **Özel alan adı ekle** › `sleepyduckgame.com.tr` (ve `www.sleepyduckgame.com.tr`). Firebase'in verdiği DNS kayıtlarını Sefa alan adını aldığı firmanın paneline girer. SSL birkaç saat içinde kendiliğinden kurulur.
