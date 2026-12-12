# Sleepy Duck – Hukuki Metinler (Taslak)
2026-12-05 · Sefa Gök
## Notlar ve yayından önce yapılacaklar
Bu belgedeki dört metin taslaktır: [köşeli parantez] içindeki alanlar doldurulmadan yayınlanmamalıdır. Metinler, oyunun aşağıdaki teknik kararlara göre kurulduğunu varsayar; kod farklı çalışırsa metin de değişmelidir.
### Doldurulacak alanlar
| Alan | Nerede | Not |
| Adres (dolduruldu: mahalle düzeyinde) | Tüm metinler | KVKK veri sorumlusunun kimliği ve iletişim bilgisi ister. Ev adresi yerine sanal ofis veya posta adresi düşünülebilir. |
| Yurt dışı aktarım | Gizlilik politikası | Şimdilik hizmet sağlayıcıların güvencelerine atıf var; oyun büyüyünce KVKK danışmanına sorulacak (standart sözleşme, VERBİS, adres). |
| AB / İngiltere temsilcisi (şimdilik çıkarıldı) | Gizlilik politikası | AB'den ciddi indirme gelince GDPR m.27 temsilcisi atanıp adı ve iletişimi eklenecek. |
| Yürürlük tarihi (dolduruldu: 7 Aralık 2026) | Tüm metinler | Metin değişirse güncellenir. |
### Metinlerin doğru olması için oyunda yapılması gerekenler
- Yaş ve cinsiyet sadece cihazda kalsın: Firestore'a, Analytics kullanıcı özelliklerine, Crashlytics loglarına ve AdMob'a gönderilmesin.
- 16 yaşı altı oyuncularda AdMob'a "reşit olmayan kullanıcı" (TFUA) etiketi gönderilsin ve sadece kişiselleştirilmemiş reklam gösterilsin.
- AB, İngiltere ve İsviçre için AdMob UMP onay formu kurulsun; Ayarlar'dan tekrar açılabilsin.
- iOS'ta reklam kimliği kullanılacaksa ATT izin penceresi eklensin.
- Ayarlar'a "Analiz verisi gönder" aç/kapa düğmesi eklensin; AB/İngiltere'de onay verilene kadar kapalı başlasın.
- Oyundaki Profilim › "Hesabımı ve verilerimi sil" seçeneği Firebase'e bağlansın ve sleepyduck.com.tr/hesap-silme sayfası hazırlansın; Apple ile giriş yapanlarda silme sırasında Apple token'ı iptal edilsin.
- Google Analytics veri saklama süresi 2 aya ayarlansın.
- Firebase ve AdMob konsollarında Google'ın veri işleme şartları kabul edilsin.
- Google Play Data Safety formu ve Apple gizlilik etiketleri bu politikadaki veri listesiyle birebir doldurulsun.
- Mağazalarda yaş derecelendirmesi 13+ olarak girilsin; ABD yaş sinyali yasaları (Texas vb.) için Apple ve Google'ın yaş araçları incelensin.
- Yaş seçicisinin 13'ten başlaması açık bir risk olarak duruyor: serbest yaş girişi ve 13 altı için "hafif mod" yeniden değerlendirilsin.
- AB'de para kazanan geliştirici olarak (DSA trader beyanı) adres ve telefonun mağazada görüneceği hesaba katılsın.
Bu metinler General Legal'in CC0 lisanslı şablonları temel alınarak Sleepy Duck'a uyarlandı. General Legal, uyarlanan metinlerde kısa bir teşekkür notunun korunmasını rica ediyor; zorunlu değil.
## Gizlilik Politikası ve KVKK Aydınlatma Metni (Türkçe)
Yürürlük tarihi: 10 Aralık 2026
Bu metin, Sleepy Duck mobil oyunu ve sleepyduck.com.tr web sitesi (birlikte "Hizmet") aracılığıyla hangi kişisel verilerin toplandığını, neden kullanıldığını ve haklarını nasıl kullanabileceğini açıklar. Bu metin aynı zamanda 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) m.10 uyarınca aydınlatma metnidir.
### 1. Veri sorumlusu
Veri sorumlusu, Sleepy Duck'ın geliştiricisi Sefa Gök'tür (bireysel geliştirici).
- Adres: Cengiz Topel Mahallesi, Kadirli/Osmaniye, Türkiye
- E-posta: destek.sleepyduck@gmail.com
- Web: sleepyduck.com.tr
### 2. Topladığımız veriler
**Hesap verileri.** Hesabını e-posta bağlantısı, Google veya Apple ile bağlarsan e-posta adresin ve ilgili hesabın kimlik numarası. Hesap bağlamadan oynarsan sadece anonim bir kullanıcı kimliği oluşturulur. Apple ile girişte e-postanı gizlemeyi seçersen Apple'ın verdiği yönlendirme adresini alırız.
**Profil verileri.** Kullanıcı adın, seçtiğin avatar ve kullanıcı adı değişiklik sayın.
**Oyun verileri.** Skorların, sıralamadaki yerin, Duck Coin bakiyen, seviyen, günlük ödül serin, rozet ve madalyaların, açtığın paketler, ördekler, temalar ve engeller, oyun içi harcamaların.
**Satın alım kayıtları.** Uygulama içi satın alımın ürün kodu, işlem numarası, tarihi ve durumu. Ödemeyi Apple veya Google alır; kart bilgilerin bize hiçbir zaman gelmez.
**Sosyal veriler.** Arkadaş listen, arkadaşlık istekleri, davet kodların, düello ve arkadaş yarışlarının sonuçları ve çevrimiçi olup olmadığın.
**Davet et, kazan.** Kişisel davet kodun, davetle kaç oyuncu getirdiğin ve seni kimin davet ettiği. Oyunu bir davet linkinden kurduysan, ilk açılışta davet kodunu mağazanın kurulum bilgisinden (iPhone'da panodaki davet linkinden) okuruz; panodaki başka hiçbir içeriği okumayız.
**Cihaz ve kullanım verileri.** Cihaz modeli, işletim sistemi, dil, uygulama sürümü, IP adresi, uygulama yükleme kimliği, bildirim gönderebilmek için cihaz kodu, izin verirsen reklam kimliği, oyunda hangi ekranları kullandığın ve oyun çökerse hata raporu.
**Destek yazışmaları.** Bize e-posta gönderirsen e-posta adresin ve yazdıkların.
**Sadece cihazında kalan veriler.** Yaşın ve cinsiyetin oyundaki hitaplar, ördek görünümü ve reklam ayarı için sorulur ve sadece cihazında saklanır; bize veya sunucularımıza gönderilmez. 16 yaşından küçüksen reklam ağına yaşın değil, yalnızca "reşit olmayan kullanıcı" işareti iletilir ve sana kişiselleştirilmiş reklam gösterilmez.
Hassas veri (sağlık, din, etnik köken vb.) toplamayız ve konum bilgini istemeyiz.
### 3. Verileri nasıl topluyoruz
Verilerin; oyuna girdiğin bilgilerden (kullanıcı adı, e-posta), Google veya Apple ile giriş yaptığında bu hizmetlerden ve oyun sırasında uygulamanın otomatik olarak gönderdiği teknik bilgilerden elektronik ortamda toplanır.
### 4. Amaçlar ve hukuki sebepler
| Amaç | Veriler | KVKK hukuki sebebi |
| Oyunu sunmak, hesabını ve ilerlemeni saklamak | Hesap, profil, oyun verileri | Sözleşmenin kurulması ve ifası (m.5/2-c) |
| Sıralama, arkadaşlar, düellolar ve davetler | Profil, oyun ve sosyal veriler | Sözleşmenin ifası (m.5/2-c) |
| Satın alımları teslim etmek ve kayıt tutmak | Satın alım kayıtları | Sözleşmenin ifası; kanuni yükümlülük (m.5/2-c, ç) |
| Hile, kötüye kullanım ve güvenlik sorunlarını önlemek | Hesap, oyun, cihaz verileri | Meşru menfaat (m.5/2-f) |
| Çökmeleri ve hataları düzeltmek | Cihaz verileri, hata raporları | Meşru menfaat (m.5/2-f) |
| Oyunun nasıl kullanıldığını anlamak ve geliştirmek | Kullanım verileri | Meşru menfaat; AB ve İngiltere'de açık rıza |
| Reklam göstermek | Cihaz verileri | Kişiselleştirilmemiş reklam: meşru menfaat. Kişiselleştirilmiş reklam: açık rıza |
| Destek taleplerini yanıtlamak | Destek yazışmaları | Sözleşmenin ifası; meşru menfaat |
| Yasal yükümlülükleri yerine getirmek | Gerekli olan veriler | Kanuni yükümlülük (m.5/2-ç) |
Kişiselleştirilmiş reklam ve (gerektiği ülkelerde) analiz için onayını oyundaki izin ekranında isteriz. Onayını istediğin an Ayarlar'dan geri çekebilirsin; bu, geri çekmeden önceki işlemleri etkilemez.
### 5. Verileri kimlerle paylaşıyoruz
Verilerini satmayız. Yalnızca Hizmet'i çalıştırmak için şu taraflarla paylaşırız:
- **Google (Firebase):** hesap yönetimi, veritabanı, bildirimler, analiz ve hata raporları.
- **Google (AdMob):** reklam gösterimi.
- **Apple ve Google:** giriş hizmetleri, uygulama dağıtımı ve uygulama içi ödemeler.
- **Diğer oyuncular:** kullanıcı adın, avatarın ve skorların sıralamada herkese; çevrimiçi durumun ve düello sonuçların arkadaşlarına görünür.
- **Yetkili kurumlar:** yalnızca kanunen zorunlu olduğunda.
Arkadaş davet bağlantısını WhatsApp gibi bir uygulamayla paylaştığında bağlantı yalnızca senin seçtiğin kişiye gider; o uygulamadan veri almayız.
### 6. Yurt dışına aktarım
Google ve Apple'ın sunucuları Türkiye dışında, başta ABD ve AB olmak üzere çeşitli ülkelerdedir. Oyun veritabanımız Avrupa Birliği'nde (Belçika ve Hollanda) tutulur. Veriler, bu hizmet sağlayıcıların kendi veri koruma güvenceleri ve sözleşme koşulları kapsamında yurt dışına aktarılır.
### 7. Saklama süreleri
- Hesap, profil, oyun ve sosyal veriler: hesabın açık olduğu sürece. Hesabını silersen en geç 30 gün içinde silinir; yedeklerden en geç 30 gün sonra tamamen kalkar.
- Anonim hesaplar: 24 ay boyunca hiç kullanılmazsa silinir.
- Satın alım kayıtları: yasal saklama süreleri boyunca.
- Analiz verileri: 2 ay. Hata raporları: 90 gün.
- Destek yazışmaları: talebin kapanmasından itibaren 1 yıl.
### 8. Hesabını silme
Hesabını oyunda Profilim › Hesabımı ve verilerimi sil adımından veya sleepyduck.com.tr/hesap-silme sayfasından silebilirsin. Silme işlemi geri alınamaz: kullanıcı adın, sıralama kayıtların, arkadaşların, Duck Coin bakiyen ve açtığın içerikler kalıcı olarak silinir. Cihazında kalan yaş ve cinsiyet bilgisi uygulamayı sildiğinde kendiliğinden silinir.
### 9. Çocuklar
Sleepy Duck 13 yaş ve üzeri içindir. 18 yaşından küçüksen oyunu ebeveyninin veya vasinin bilgisiyle kullanmalısın. 13 yaşından (veya ülkende daha yüksekse o yaştan) küçük bir çocuğun verisini topladığımızı öğrenirsek bu verileri sileriz. Ebeveynler bu konuda destek.sleepyduck@gmail.com adresinden bize ulaşabilir.
### 10. Güvenlik
Veriler aktarım sırasında şifrelenir ve veritabanına erişim güvenlik kurallarıyla sınırlandırılır. Hiçbir sistem tamamen güvenli değildir, ancak bir ihlal olursa yasanın öngördüğü şekilde seni ve ilgili kurumu bilgilendiririz.
### 11. Hakların (KVKK m.11)
KVKK m.11 uyarınca şu haklara sahipsin:
- Kişisel verilerinin işlenip işlenmediğini öğrenme ve işlendiyse bilgi isteme
- İşlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme
- Yurt içinde veya yurt dışında aktarıldığı üçüncü kişileri bilme
- Eksik veya yanlış işlenmişse düzeltilmesini isteme
- KVKK m.7 çerçevesinde silinmesini veya yok edilmesini isteme
- Düzeltme ve silme işlemlerinin aktarılan üçüncü kişilere bildirilmesini isteme
- Yalnızca otomatik sistemlerle analiz edilmesi sonucu aleyhine bir sonuç çıkmasına itiraz etme
- Kanuna aykırı işleme nedeniyle zarara uğrarsan zararının giderilmesini isteme
Başvurunu, hesabına bağlı e-posta adresinden destek.sleepyduck@gmail.com adresine gönderebilirsin. Başvurunu en geç 30 gün içinde ücretsiz yanıtlarız. Yanıttan memnun kalmazsan Kişisel Verileri Koruma Kurulu'na şikâyette bulunabilirsin.
### 12. AB, İngiltere ve diğer ülkelerdeki oyuncular
AB veya İngiltere'deysen GDPR kapsamında ayrıca verilerini taşıma, işlemeyi kısıtlama ve meşru menfaate dayalı işlemeye itiraz etme hakların vardır. Ülkendeki veri koruma otoritesine şikâyette bulunabilirsin.
ABD'deysen: verilerini para karşılığında satmayız. Kişiselleştirilmiş reklam, bazı eyalet yasalarında veri "paylaşımı" sayılabilir; buna oyundaki izin ayarlarından veya cihazının reklam ayarlarından itiraz edebilirsin. 16 yaşından küçük oyunculara kişiselleştirilmiş reklam göstermeyiz.
### 13. Değişiklikler ve iletişim
Bu metni güncelleyebiliriz. Önemli bir değişiklikte oyunda veya web sitesinde duyururuz; yürürlük tarihi her zaman bu sayfanın başında yazar. Sorularını destek.sleepyduck@gmail.com adresine gönderebilirsin.
## Privacy Policy (English)
Effective date: December 10, 2026
This Privacy Policy explains what personal data we collect through the Sleepy Duck mobile game and the sleepyduck.com.tr website (together, the "Service"), why we use it, and the choices and rights you have.
### 1. Who we are
The Service is operated by Sefa Gök, an independent developer based in Turkey, who is the controller of your personal data.
- Address: Cengiz Topel Mahallesi, Kadirli, Osmaniye, Türkiye
- Email: destek.sleepyduck@gmail.com
- Website: sleepyduck.com.tr
### 2. Data we collect
**Account data.** If you link your account by email link, Google or Apple: your email address and the ID of that account. If you play without linking, we only create an anonymous user ID. If you choose Apple's "Hide My Email", we receive Apple's relay address.
**Profile data.** Your username, chosen avatar and the number of username changes.
**Game data.** Your scores, leaderboard position, Duck Coin balance, level, daily reward streak, badges and medals, unlocked packs, ducks, themes and obstacles, and in-game spending.
**Purchase records.** The product code, transaction ID, date and status of in-app purchases. Payments are handled by Apple or Google; we never receive your card details.
**Social data.** Your friend list, friend requests, invite codes, duel and friend-race results, and your online status.
**Invite & earn.** Your personal invite code, how many players you brought in, and who invited you. If you installed the game from an invite link, on first launch we read the invite code from the store's install information (on iPhone, from the invite link on your clipboard); we never read anything else on your clipboard.
**Device and usage data.** Device model, operating system, language, app version, IP address, app installation ID, push-notification token, advertising ID (if you allow it), which screens you use in the game, and crash reports.
**Support messages.** Your email address and the content of messages you send us.
**Data that stays on your device.** Your age and gender are asked for the game's nicknames, the duck's look and ad settings. They are stored only on your device and are never sent to us or our servers. If you are under 16, the ad network receives only an "under age" flag, not your age, and you are shown non-personalized ads only.
We do not collect sensitive data (such as health, religion or ethnic origin) and we do not request your location.
### 3. How and why we use your data
| Purpose | Data | Legal basis (GDPR / UK GDPR) |
| Running the game and saving your account and progress | Account, profile, game data | Contract |
| Leaderboards, friends, duels and invites | Profile, game, social data | Contract |
| Delivering purchases and keeping records | Purchase records | Contract; legal obligation |
| Preventing cheating, abuse and security issues | Account, game, device data | Legitimate interests |
| Fixing crashes and bugs | Device data, crash reports | Legitimate interests |
| Understanding how the game is used and improving it | Usage data | Legitimate interests; consent where the law requires it (e.g. EU, UK) |
| Showing ads | Device data | Non-personalized ads: legitimate interests. Personalized ads: consent |
| Answering support requests | Support messages | Contract; legitimate interests |
| Complying with the law | As needed | Legal obligation |
We ask for your consent for personalized ads, and for analytics where the law requires it, on the in-game consent screen. You can withdraw consent at any time in Settings; this does not affect processing before the withdrawal.
### 4. Who we share data with
We do not sell your personal data. We share it only as needed to run the Service:
- **Google (Firebase):** sign-in, database, notifications, analytics and crash reporting.
- **Google (AdMob):** showing ads.
- **Apple and Google:** sign-in services, app distribution and in-app payments.
- **Other players:** your username, avatar and scores are visible to everyone on leaderboards; your online status and duel results are visible to your friends.
- **Authorities:** only when required by law.
When you share a friend invite link through an app such as WhatsApp, the link goes only to the person you choose; we receive no data from that app.
### 5. International transfers
Google's and Apple's servers are located outside Turkey and outside your country, mainly in the United States and the EU. Our game database is hosted in the European Union (Belgium and the Netherlands). Where data leaves the EU or UK, we rely on the safeguards offered by these providers, such as the European Commission's standard contractual clauses.
### 6. How long we keep data
- Account, profile, game and social data: while your account exists. If you delete your account, it is deleted within 30 days and removed from backups within a further 30 days.
- Anonymous accounts: deleted after 24 months without use.
- Purchase records: for as long as the law requires.
- Analytics data: 2 months. Crash reports: 90 days.
- Support messages: 1 year after the request is closed.
### 7. Deleting your account
You can delete your account in the game under Profile › Delete my account and data, or at sleepyduck.com.tr/hesap-silme. Deletion cannot be undone: your username, leaderboard records, friends, Duck Coin balance and unlocked content are permanently removed. Age and gender stored on your device are removed when you uninstall the app.
### 8. Children
Sleepy Duck is for players aged 13 and over. If you are under 18, you should use the game with the knowledge of a parent or guardian. If we learn that we have collected data from a child under 13 (or under the higher minimum age in your country), we will delete it. Parents can contact us at destek.sleepyduck@gmail.com.
### 9. Security
Data is encrypted in transit and access to our database is restricted by security rules. No system is completely secure, but if a breach occurs we will notify you and the authorities as required by law.
### 10. Your rights
Depending on where you live, you may have the right to:
- access the personal data we hold about you and receive a copy
- correct inaccurate data
- delete your data
- receive your data in a portable format
- restrict or object to processing based on legitimate interests
- withdraw consent at any time
- complain to your local data protection authority (in Turkey, the Personal Data Protection Board)
Send requests from the email linked to your account to destek.sleepyduck@gmail.com. We will reply within 30 days, free of charge.
**US residents.** We do not sell personal data for money. Personalized ads may count as "sharing" under some state privacy laws; you can opt out in the game's consent settings or your device's ad settings. We do not show personalized ads to players under 16.
### 11. Changes and contact
We may update this Privacy Policy. If we make an important change, we will announce it in the game or on the website; the effective date at the top of this page always shows the current version. Questions: destek.sleepyduck@gmail.com.
## Kullanım Koşulları (Türkçe)
Yürürlük tarihi: 7 Aralık 2026
Bu Kullanım Koşulları, Sleepy Duck mobil oyununu ve sleepyduck.com.tr web sitesini (birlikte "Hizmet") kullanımını düzenler. Hizmet'i bireysel geliştirici Sefa Gök ("biz") sunar. Oyunu indirerek veya oynayarak bu koşulları kabul etmiş olursun. Kişisel verilerinin nasıl işlendiği Gizlilik Politikası'nda açıklanır.
### 1. Yaş
Sleepy Duck'ı oynamak için en az 13 yaşında olmalısın; ülkende daha yüksek bir yaş sınırı varsa o geçerlidir. 18 yaşından küçüksen bu koşulları ebeveyninle veya vasinle birlikte okumalı ve uygulama içi satın alım yapmadan önce onların iznini almalısın.
### 2. Hesap ve kullanıcı adı
Oyunu hesap bağlamadan oynayabilirsin. Hesabını e-posta, Google veya Apple ile bağlarsan ilerlemen sunucuda saklanır ve başka bir cihaza taşınabilir. Hesabının güvenliğinden ve hesabınla yapılan işlemlerden sen sorumlusun.
Kullanıcı adın küfür, hakaret, nefret söylemi, başka birinin adını veya kişisel bilgilerini içeremez. İlk kullanıcı adı değişikliği ücretsizdir, sonrakiler Duck Coin karşılığında yapılır. Bu kurallara aykırı kullanıcı adlarını değiştirebilir veya hesabı askıya alabiliriz.
### 3. Kullanım izni
Sana oyunu kişisel ve ticari olmayan amaçlarla kullanman için kişiye özel, devredilemez ve geri alınabilir bir izin veriyoruz. Oyunun ve web sitesinin tüm hakları (kod, grafikler, Sleepy Duck adı ve logosu dahil) bize aittir.
### 4. Duck Coin ve sanal içerikler
- Duck Coin oyunda kazanılabilir veya uygulama içi satın alımla edinilebilir.
- Duck Coin ve onunla açılan paketler, ördekler, temalar ve engeller sana ait mülk değildir; oyunda kullanman için verilmiş bir izindir.
- Duck Coin'in nakit değeri yoktur; paraya çevrilemez, başka bir hesaba aktarılamaz, satılamaz.
- Fiyatları ve oyundaki içerikleri değiştirebiliriz.
- Bir hata nedeniyle kaybettiğin Duck Coin'i veya içeriği, kayıtlarımızda doğrulayabildiğimiz ölçüde geri yükleriz.
### 5. Satın alımlar ve iadeler
Uygulama içi satın alımları Apple App Store veya Google Play üzerinden yaparsın ve ödemeyi onlar alır. İade talepleri bu mağazaların kurallarına göre değerlendirilir. Satın aldığın dijital içerik onayınla hemen teslim edildiği için, yürürlükteki tüketici mevzuatının izin verdiği ölçüde cayma hakkın teslimle birlikte sona erer. Kanundan doğan zorunlu tüketici hakların saklıdır.
### 6. Eski hesabı geri yükleme
Daha önce bağladığın bir hesaba yeni bir cihazdan girersen, o cihazdaki mevcut ilerleme eski hesapla birleştirilmez. Onay verdiğinde bu cihazdaki ilerleme (Duck Coin ve açılan içerikler dahil) silinir ve eski hesabın yüklenir. Bu işlem geri alınamaz.
### 7. Hesabı silme
Hesabını oyunda Profilim › Hesabımı ve verilerimi sil adımından veya sleepyduck.com.tr/hesap-silme sayfasından istediğin zaman silebilirsin. Silinen hesap, Duck Coin bakiyesi ve açılan içerikler geri getirilemez. Kanunun zorunlu kıldığı haller dışında bunun için iade yapılmaz.
### 8. Oyun kuralları
Şunları yapamazsın:
- hile, bot, değiştirilmiş uygulama veya oyunun bir açığını kullanmak
- skorları veya sıralamayı yapay yollarla değiştirmek
- başkasının hesabını kullanmak veya hesabını satmak
- diğer oyunculara hakaret etmek, onları taciz etmek veya rahatsız edici davet göndermek
- oyunun koduna veya sunucularına izinsiz erişmeye çalışmak
Bu kurallara uymazsan skorlarını silebilir, sıralamadan çıkarabilir, hesabını askıya alabilir veya kapatabiliriz.
### 9. Arkadaşlar, düellolar ve sıralama
Düellolar ve arkadaş yarışları eğlence içindir; Duck Coin veya başka bir değer ortaya konarak oynanmaz. Kullanıcı adın, avatarın ve skorların sıralamada diğer oyunculara görünür.
### 10. Reklamlar
Oyunda reklamlar gösterilir. Reklamlar üçüncü kişilere aittir ve içeriklerinden biz sorumlu değiliz. Reklam tercihlerini oyundaki izin ayarlarından değiştirebilirsin.
### 11. Hizmette değişiklik ve sonlandırma
Oyunu güncelleyebilir, özellik ekleyip çıkarabiliriz. Çevrimiçi özellikleri veya oyunu tamamen kapatmamız gerekirse en az 30 gün önceden oyunda veya web sitesinde duyururuz. Kanunun zorunlu kıldığı haller dışında kullanılmamış Duck Coin için iade yapılmaz.
### 12. Sorumluluk
Oyun "olduğu gibi" sunulur; her zaman kesintisiz ve hatasız çalışacağını garanti etmeyiz. Yürürlükteki hukukun izin verdiği ölçüde dolaylı zararlardan sorumlu değiliz. Kast ve ağır kusurdan doğan sorumluluk ile kanundan doğan zorunlu tüketici hakların bu maddeden etkilenmez.
### 13. Uygulanacak hukuk ve uyuşmazlıklar
Bir sorun yaşarsan önce destek.sleepyduck@gmail.com adresinden bize yaz; çözmeye çalışırız. Bu koşullara Türk hukuku uygulanır. Türkiye'de tüketiciysen, parasal sınırlar dahilinde Tüketici Hakem Heyetlerine, bunların üzerinde Tüketici Mahkemelerine başvurabilirsin. Başka bir ülkede yaşıyorsan, o ülkenin tüketiciyi koruyan zorunlu kuralları ve mahkemelerine başvurma hakkın saklıdır.
### 14. Apple cihazlarında kullanım
Oyunu App Store'dan indirdiysen: bu koşullar Apple ile değil, seninle bizim aramızdadır. Oyunun ve desteğinin sorumluluğu Apple'a değil bize aittir. Apple'ın oyun için bakım veya destek sağlama yükümlülüğü yoktur. Oyunla ilgili ürün sorumluluğu, mevzuata uygunluk ve fikri mülkiyet iddialarından Apple değil biz sorumluyuz. Oyun herhangi bir garantiye uymazsa Apple'a bildirebilirsin; Apple, hukukun izin verdiği ölçüde satın alma bedelini iade edebilir ve başka bir yükümlülüğü yoktur. Apple ve bağlı şirketleri bu koşulların lehtar üçüncü kişisidir ve bu koşulları sana karşı uygulayabilir. Ayrıca ABD ambargosu altındaki bir ülkede bulunmadığını ve ABD yasaklı kişiler listesinde yer almadığını beyan edersin.
### 15. Değişiklikler, dil ve iletişim
Bu koşulları güncelleyebiliriz; önemli değişiklikleri oyunda veya web sitesinde duyururuz. Değişiklikten sonra oynamaya devam etmen güncel koşulları kabul ettiğin anlamına gelir. Bu koşulların Türkçe ve İngilizce sürümleri arasında fark olursa, Türkiye'deki kullanıcılar için Türkçe, diğer kullanıcılar için İngilizce sürüm esas alınır.
İletişim: Sefa Gök, Cengiz Topel Mahallesi, Kadirli/Osmaniye, Türkiye, destek.sleepyduck@gmail.com
## Terms of Use (English)
Effective date: December 7, 2026
These Terms of Use govern your use of the Sleepy Duck mobile game and the sleepyduck.com.tr website (together, the "Service"). The Service is provided by Sefa Gök, an independent developer ("we", "us"). By downloading or playing the game, you agree to these Terms. How we handle your personal data is described in our Privacy Policy.
### 1. Age
You must be at least 13 years old to play Sleepy Duck, or older if your country sets a higher minimum age. If you are under 18, read these Terms with a parent or guardian and get their permission before making any in-app purchase.
### 2. Account and username
You can play without linking an account. If you link your account by email, Google or Apple, your progress is saved on our servers and can be moved to another device. You are responsible for keeping your account secure and for activity under it.
Your username must not contain profanity, insults, hate speech, or another person's name or personal information. Your first username change is free; later changes cost Duck Coins. We may change usernames that break these rules or suspend the account.
### 3. License
We grant you a personal, non-transferable, revocable license to use the game for personal, non-commercial purposes. All rights in the game and website, including code, artwork and the Sleepy Duck name and logo, belong to us.
### 4. Duck Coins and virtual items
- Duck Coins can be earned in the game or obtained through in-app purchases.
- Duck Coins and the packs, ducks, themes and obstacles they unlock are not your property; they are a license to use them in the game.
- Duck Coins have no cash value and cannot be exchanged for money, transferred to another account or sold.
- We may change prices and in-game content.
- If you lose Duck Coins or content because of a bug, we will restore them to the extent we can verify the loss in our records.
### 5. Purchases and refunds
In-app purchases are made through the Apple App Store or Google Play, which handle the payment. Refund requests are handled under those stores' rules. Because purchased digital content is delivered immediately with your consent, your right of withdrawal ends on delivery to the extent permitted by applicable consumer law. Your mandatory statutory consumer rights are not affected.
### 6. Restoring an old account
If you sign in to a previously linked account on a new device, the progress already on that device is not merged with the old account. When you confirm, the progress on that device (including Duck Coins and unlocked content) is deleted and your old account is loaded. This cannot be undone.
### 7. Deleting your account
You can delete your account at any time in Profile › Delete my account and data or at sleepyduck.com.tr/hesap-silme. A deleted account, its Duck Coin balance and its unlocked content cannot be restored, and no refund is given except where the law requires it.
### 8. Rules of play
You must not:
- use cheats, bots, modified apps or exploits
- manipulate scores or leaderboards
- use someone else's account or sell your account
- insult or harass other players or send abusive invites
- try to gain unauthorized access to the game's code or servers
If you break these rules, we may remove your scores, take you off leaderboards, or suspend or close your account.
### 9. Friends, duels and leaderboards
Duels and friend races are for fun and are not played for Duck Coins or anything else of value. Your username, avatar and scores are visible to other players on leaderboards.
### 10. Ads
The game shows ads. Ads belong to third parties and we are not responsible for their content. You can change your ad preferences in the game's consent settings.
### 11. Changes to the Service and shutdown
We may update the game and add or remove features. If we need to shut down online features or the game entirely, we will announce it in the game or on the website at least 30 days in advance. No refund is given for unused Duck Coins except where the law requires it.
### 12. Liability
The game is provided "as is"; we do not guarantee it will always run without interruption or errors. To the extent permitted by law, we are not liable for indirect damages. This does not limit liability for intent or gross negligence, or your mandatory statutory consumer rights.
### 13. Governing law and disputes
If you have a problem, email us first at destek.sleepyduck@gmail.com and we will try to resolve it. These Terms are governed by Turkish law. If you are a consumer living in another country, you keep the protection of the mandatory consumer laws of your country and your right to bring a claim in its courts.
### 14. Apple devices
If you downloaded the game from the App Store: these Terms are between you and us, not Apple. We, not Apple, are responsible for the game and its support, and Apple has no obligation to provide maintenance or support for it. We, not Apple, are responsible for product liability, regulatory compliance and intellectual property claims relating to the game. If the game fails to meet any warranty, you may notify Apple, and Apple may refund the purchase price to the extent permitted by law; Apple has no other warranty obligation. Apple and its subsidiaries are third-party beneficiaries of these Terms and may enforce them against you. You confirm that you are not located in a country subject to a US embargo and are not on any US list of prohibited or restricted parties.
### 15. Changes, language and contact
We may update these Terms and will announce important changes in the game or on the website. Continuing to play after a change means you accept the updated Terms. If the Turkish and English versions differ, the Turkish version applies to users in Turkey and the English version to all other users.
Contact: Sefa Gök, Cengiz Topel Mahallesi, Kadirli, Osmaniye, Türkiye, destek.sleepyduck@gmail.com