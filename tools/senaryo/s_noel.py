import sys; sys.path.insert(0,'.')
from series import *
from s_noel_ai import *
TAGS=["#noelbaba","#antalya","#demre","#tarih","#ilginçbilgiler","#shorts"]
KAY="\n\nKaynak: Oxford Üniversitesi, Daily Sabah/AA, Euronews, Biography.com, TheCollector, Wikipedia (Aziz Nikolaos Kilisesi)."
C1="St. Nicholas Church, Demre 5509.jpg"; C2="Church of Saint Nicholas fresco in dome (Myra Demre,Antalya, Turkey) 04.jpg"; C3="St Nicholas Church Demre 039.jpg"
C4="Myra Saint Nicolas church exterior east side 7413.jpg"; C5="Church of Saint Nicholas fresco in dome (Myra Demre,Antalya, Turkey) 05.jpg"
R1="Myra Rock Tombs.jpg"; R2="Myra Rock tombs south side in 2012 5583.jpg"
IC1="Saint Nicholas icon (2024-02-06).jpg"; IC2="Icon of Saint Nicholas, Saint Nicholas' church in Brașov.jpg"
BR=["St. Nicholas Church Demre","Myra rock tombs","Patara beach","Saint Nicholas icon"]
SN=["nichol","nicol","nikol"]
def CH(f,l,**k): return P("St. Nicholas Church Demre",l,commons=f,**k)
parts=[
dict(title="Noel Baba Kuzey Kutbu'ndan Değil! 🎅 Bölüm 1 #shorts",desc="Noel Baba'nın ilham kaynağı Aziz Nikolaos, bugünkü Antalya sınırlarındaki Patara'da doğdu (yaklaşık 270-280) ve Myra'da, yani bugünkü Demre'de piskoposluk yaptı. Birçok kaynağa göre 6 Aralık 343'te öldü."+KAY,tags=TAGS,
 thumb={"lines":["NOEL BABA","ANTALYALI"],"red":1,"photo_search":"Saint Nicholas icon"},broll=BR,
 beats=[
 ("Noel Baba Kuzey Kutbu'ndan değil, *Antalya'dan*!",P("Merry Old Santa Claus Thomas Nast",commons="Merry Old Santa Claus by Thomas Nast.jpg",label="NOEL BABA"),"hit"),
 ("Gerçek adı *Nikolaos*. Yaklaşık 1.700 yıl önce yaşadı.",NU("1.700","YIL ÖNCE")),
 ("Bugünkü Antalya'da, *Patara'da* doğdu.",MAP(pins=[{"at":[29.32,36.26],"label":"Patara"},{"at":[29.99,36.24],"label":"Demre · Myra"}],fill=["Antalya"],title="ANTALYA"),"riser"),
 ("Ren geyiği yok; *deniz, kum* ve portakal ağaçları var.",P("Patara beach","PATARA",commons="Patara Beach (7023424101).jpg")),
 ("Sonra *Myra'nın* piskoposu oldu.",P("Ancient Myra city 4th century","MYRA",ai=AI_MYRA,ai_first=True)),
 ("Myra, bugünkü *Demre*: kayalara oyulmuş mezarlarıyla ünlü.",P("Myra rock tombs",commons=R1,label="MYRA KAYA MEZARLARI")),
 ("Annesini babasını *genç yaşta* kaybetti.",P("Saint Nicholas icon",commons=IC2,label="AZİZ NİKOLAOS")),
 ("Anlatılana göre mirasını *yoksullara* dağıttı.",SIGN("YOKSULLARA","brown",tag="MİRASI")),
 ("Ölüm tarihi: *6 Aralık 343*.",DOC("KAYIT","AZİZ NİKOLAOS","343","6 ARALIK",sub="MYRA")),
 ("Avrupa'da çocuklar hâlâ *6 Aralık'ta* hediye bekliyor.",CH(C1,"DEMRE · KİLİSESİ")),
 ("Peki hediye işi *nereden* çıktı?",QM("HEDİYE?")),
 ("Bölüm 2'de: gece gelen *altın keseleri*.",T(["BÖLÜM 2","ALTIN","KESELERİ"])),
 ("Kaçırmamak için *takip et*.",FOL)]),
dict(title="Noel Çorabının Sırrı: 3 Kese Altın 💰 Bölüm 2 #shorts",desc="Efsaneye göre Nikolaos, çeyizi olmayan üç kız kardeşin evine geceleri gizlice altın bıraktı. Bir anlatıma göre altınlar ocak başında kuruyan çoraplara düştü; Noel çorabı geleneği buna bağlanıyor."+KAY,tags=TAGS,
 thumb={"lines":["3 KESE","ALTIN"],"red":1,"photo_search":"Saint Nicholas icon"},broll=BR+["Christmas stockings fireplace"],
 beats=[
 ("Noel çorabı, bir gece atılan *altın* yüzünden var.",P("Christmas stockings","NOEL ÇORABI",commons="Girl's Christmas stockings (78098638).jpg"),"hit"),
 ("Efsane *Myra'da*, yoksul bir evde başlıyor.",P("Myra ruins Demre",commons=R2,label="MYRA · DEMRE")),
 ("Bir babanın *üç kızı* vardı ama çeyiz parası yoktu.",P("Saint Nicholas legend three poor girls","ÜÇ KIZ KARDEŞ",commons="Palmerino Di Guido - St Nicholas Throwing the Gold Bars to Three Poor Girls - WGA16955.jpg")),
 ("O dönemde bu, kızların *satılması* demek olabilirdi.",TAPE("ÇEYİZ YOK · ÇEYİZ YOK"),"riser"),
 ("Bir gece biri *gizlice* bir kese altın bıraktı.",P("Saint Nicholas dowry gold window","GECE YARISI",ai=AI_GIVER,ai_first=True)),
 ("Sonra bir kese daha. Toplam *üç kese*.",NU("3","KESE ALTIN")),
 ("Gizemli kişi *Nikolaos'tu*.",P("Saint Nicholas dowry","AZİZ NİKOLAOS",commons="Saint Nicholas Providing Dowries MET DT273088.jpg")),
 ("Bir anlatıma göre altınlar, kuruyan *çorapların* içine düştü.",SIGN("ÇORAP","blue",tag="EFSANE")),
 ("Gece, gizli hediye, çorap: *tanıdık* geldi mi?",SPLIT("NİKOLAOS","NOEL BABA","AYNI MI?")),
 ("Bugün kilisesi hâlâ *Demre'de* duruyor.",CH(C2,"DEMRE · ANTALYA")),
 ("Ama mezarı *boş*: kemikleri çalındı!",T(["KEMİKLERİ","ÇALINDI!"])),
 ("Bölüm 3'te anlatıyorum. *Takip et*.",FOL)]),
dict(title="Noel Baba'nın Kemikleri Çalındı 🦴 Bölüm 3 #shorts",desc="1087'de İtalyan denizciler Nikolaos'un kalıntılarını Myra'dan alıp Bari'ye götürdü. Venedik'teki San Nicolò al Lido Kilisesi'nde de 500 kadar kemik parçası var. Oxford Üniversitesi, aziz ile ilişkilendirilen bir leğen kemiği parçasını 4. yüzyıla tarihledi; bu, kemiğin ona ait olduğunu kanıtlamaz ama çürütmez de."+KAY,tags=TAGS,
 thumb={"lines":["KEMİKLER","ÇALINDI"],"red":1,"photo_search":"Basilica San Nicola Bari"},broll=["Basilica di San Nicola Bari Italy","St. Nicholas Church Demre","Saint Nicholas icon","Bari old town"],
 beats=[
 ("Noel Baba'nın kemikleri *Türkiye'den çalındı*.",CH(C3,"DEMRE · KİLİSE"),"hit"),
 ("Yıl *1087*. İtalyan denizciler Myra'ya geldi.",DOC("KAYIT","MYRA BASKINI","1087","YILI",sub="BARİLİ DENİZCİLER"),"riser"),
 ("Mezarı kırıp kemikleri *gemiye* taşıdılar.",P("sailors tomb church 11th century","MEZAR AÇILIYOR",ai=AI_CHURCHRAID,ai_first=True)),
 ("Rota: Akdeniz üzerinden *Bari*.",P("medieval ship sailors relics","BARİ'YE DOĞRU",ai=AI_SHIP,ai_first=True)),
 ("Bugün çoğu Bari'deki *San Nicola* Bazilikası'nda.",P("Basilica di San Nicola Bari Italy",must=["san nicola","bari"],label="BARİ · İTALYA")),
 ("Ama *Venedik'te* de 500 kadar parça var!",NU("500","KEMİK PARÇASI")),
 ("Oxford, ona ait olduğu söylenen bir *kemiği* inceledi.",P("bone laboratory sample","OXFORD TESTİ",ai=AI_LAB,ai_first=True)),
 ("Sonuç: kemik tam *4. yüzyıldan*. Yani onun çağından.",SIGN("4. YÜZYIL","blue",tag="KARBON TESTİ")),
 ("Bu *kanıt değil*, ama çürütmüyor da.",SPLIT("KANIT DEĞİL","İMKÂNSIZ DEĞİL","SENCE?")),
 ("Bari, Venedik... peki *asıl mezar* nerede?",QM("MEZAR?")),
 ("Bölüm 4'te: *2024'te* Demre'de bulunan lahit!",T(["BÖLÜM 4","BULUNAN","LAHİT"])),
 ("*Takip et* ki kaçırma.",FOL)]),
dict(title="Demre'de Bulunan Gizemli Lahit ⚱️ Bölüm 4 #shorts",desc="Aralık 2024'te Doç. Dr. Ebru Fatma Fındık başkanlığındaki ekip, Demre'deki Aziz Nikolaos Kilisesi'nin iki katlı ek yapısında kireçtaşı bir lahit bulduğunu duyurdu. Kapağı yaklaşık 2 metre. Kime ait olduğu haberlerin yayımlandığı tarihte bilinmiyordu; ekip kesin konuşmak için erken olduğunu söyledi. Kilisede kazılar 1989'dan beri sürüyor."+KAY,tags=TAGS,
 thumb={"lines":["KİMİN","LAHDİ?"],"red":1,"photo_search":"St. Nicholas Church Demre"},broll=["St. Nicholas Church Demre","Myra rock tombs","St Nicholas Church Myra fresco","Demre"],
 beats=[
 ("Demre'de *Noel Baba'nın mezarı* bulunmuş olabilir.",P("St. Nicholas Church Demre","DEMRE · KİLİSEDE BİR LAHİT",commons=C3),"hit"),
 ("Yer: *Aziz Nikolaos Kilisesi*, Demre.",CH(C4,"AZİZ NİKOLAOS KİLİSESİ")),
 ("Bu kilise yüzyıllarca *toprağın altında* kaldı.",P("church buried silt","TOPRAĞA GÖMÜLÜ",ai=AI_SILT,ai_first=True)),
 ("Seller onu *çamurla* doldurmuştu.",TAPE("SEL · ÇAMUR"),"riser"),
 ("Kazılar *1989'dan* beri sürüyor.",DOC("KAYIT","DEMRE KAZISI","1989","BAŞLANGIÇ",sub="AA")),
 ("Ve *Aralık 2024*: kireçtaşından bir lahit!",SIGN("ARALIK 2024","brown",tag="KEŞİF")),
 ("Kapağı yaklaşık *2 metre*.",NU("2","METRE KAPAK")),
 ("İçinde kim var? Ekip, konuşmak için *erken* dedi.",CH(C5,"DEMRE · ANTALYA")),
 ("Aradıkları şey: üzerinde *isim yazan* bir taş.",QM("İSİM?")),
 ("Yani şimdilik bu bir *ihtimal*, kanıt değil.",SPLIT("ONUN MEZARI","BAŞKASININ","SENCE?")),
 ("Bölüm 5'te: bu piskopos nasıl *kırmızı giyen* dede oldu?",T(["BÖLÜM 5","KIRMIZI","KIYAFET"])),
 ("Kaçırmamak için *takip et*.",FOL)]),
dict(title="Noel Baba'yı Coca-Cola mı Yarattı? 🎅 Bölüm 5 #shorts",desc="Hollandalı göçmenlerin Sinterklaas'ı Amerika'da Santa Claus'a dönüştü. 1823 tarihli 'A Visit from St. Nicholas' şiiri kızağı ve ren geyiklerini, Thomas Nast'ın 1881 çizimi kırmızı, kürklü kıyafeti yaygınlaştırdı. Coca-Cola reklamları ise 1930'larda geldi; yani görünümü icat etmedi, yaygınlaştırdı."+KAY,tags=TAGS,
 thumb={"lines":["KIRMIZIYI","KİM GİYDİRDİ?"],"red":1,"photo_search":"Merry Old Santa Claus Thomas Nast"},broll=["Merry Old Santa Claus Thomas Nast","Santa Claus Harpers Nast","Saint Nicholas icon","St. Nicholas Church Demre"],
 beats=[
 ("Kırmızı kıyafeti *Coca-Cola* icat etmedi!",P("Merry Old Santa Claus Thomas Nast","NAST'IN NOEL BABASI",commons="Merry Old Santa Claus by Thomas Nast.jpg"),"hit"),
 ("Demreli Nikolaos'un adı Hollanda'da *Sinterklaas* oldu.",SIGN("SINTERKLAAS","blue",tag="HOLLANDA")),
 ("Hollandalılar onu *Amerika'ya* götürdü.",P("New Amsterdam Dutch colony","YENİ AMSTERDAM",ai=AI_DUTCH,ai_first=True)),
 ("Sinterklaas, zamanla *Santa Claus* oldu.",SPLIT("SINTERKLAAS","SANTA CLAUS","AYNI KİŞİ")),
 ("*1823'te* bir şiir ona uçan ren geyiklerini verdi.",DOC("KAYIT","ÜNLÜ ŞİİR","1823","YILI",sub="C. C. MOORE"),"riser"),
 ("Kızak, baca, *gece yarısı*: hepsi o şiirden.",P("flying sleigh reindeer night","KIZAK VE GEYİKLER",ai=AI_SLEIGH,ai_first=True)),
 ("*1881'de* çizer Thomas Nast ona kırmızı, kürklü kıyafeti çizdi.",P("Santa Claus Harpers Nast","THOMAS NAST · 1881",commons="Merry Old Santa Claus by Thomas Nast.jpg")),
 ("Coca-Cola reklamları ise *1930'larda* geldi.",SIGN("1930'LAR","blue",tag="REKLAMLAR")),
 ("Yani *50 yıl* sonra!",NU("50","YIL SONRA")),
 ("Ama hikâyenin başladığı yer hiç değişmedi: *Demre*.",CH(C1,"DEMRE · ANTALYA")),
 ("Sence dünya bunu *biliyor mu*? Yorumlara yaz!",SPLIT("BİLİYOR","BİLMİYOR","SENCE?")),
 ("Dizinin sonu! Yeni dizi için *takip et*.",FOL)]),
]
build("S030_noel_baba","Dizi: Noel Baba'nın Gerçek Hikâyesi","İLGİNÇ BİLGİLER","dosya",["St. Nicholas Church Demre","Myra rock tombs","Saint Nicholas icon"],parts,"Noel Baba'nın Gerçek Hikâyesi")
