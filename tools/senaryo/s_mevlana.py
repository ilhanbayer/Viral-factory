import sys; sys.path.insert(0,'.')
from series import *
from s_mevlana_ai import *
TAGS=["#mevlana","#konya","#şebiarus","#sema","#ilginçbilgiler","#shorts"]
KAY="\n\nKaynak: UNESCO, Oxford University Press, Maclean's, Britannica, Wikipedia (Mevlânâ, Sema)."
MV=["mevlana","mevlâna","rumi","konya"]
SM=["dervish","derviş","sema","semazen","mevlevi","whirl"]
def MU(q,l,**k): return P("Mevlana Museum "+q,l,must=["mevlana","mevlâna","rumi"],**k)
def SE(q,l,**k): return P(q,l,must=SM,**k)
BR=["Mevlana Museum Konya","whirling dervishes","Mevlevi sema ceremony","Konya"]
parts=[
dict(title="ABD'de En Çok Satan Şair Konya'da Yatıyor 📚 Bölüm 1 #shorts",desc="Mevlânâ Celâleddin Rûmî 30 Eylül 1207'de bugünkü Tacikistan'daki Vahş'ta doğdu, 17 Aralık 1273'te Konya'da öldü. Ailesi Moğol tehlikesi yıllarında batıya göç etti ve 1228 civarında Konya'ya yerleşti. Kitapları ABD'de son yıllarda en çok satan şiir kitapları arasında; ona 'Amerika'nın en çok satan şairi' deniyor."+KAY,tags=TAGS,
 thumb={"lines":["ABD'NİN","ŞAİRİ"],"red":1,"photo_search":"Mevlana Museum Konya"},broll=BR,
 beats=[
 ("Amerika'da *en çok satan* şairlerden biri, Konya'da yatıyor.",MU("Konya","MEVLÂNA MÜZESİ · KONYA"),"hit"),
 ("Adı *Mevlânâ*. Batı ona Rumi diyor.",SIGN("RUMI","green",tag="BATIDAKİ ADI")),
 ("Ama Konya'da *doğmadı*.",QM("NEREDE?")),
 ("*1207'de* bugünkü Tacikistan'da, Vahş'ta doğdu.",MAP(route={"from":[69.0,38.0],"to":[32.5,37.9],"from_label":"Vahş","to_label":"Konya"},view="med",title="1207"),"riser"),
 ("Moğol tehlikesi büyürken ailesi *batıya* yola çıktı.",P("Seljuk caravanserai","YOLCULUK",must=["caravan","kervan","han"])),
 ("Yıllarca süren yolculuk *Konya'da* bitti.",P("Konya Seljuk","SELÇUKLU KONYASI",ai=AI_KONYA,ai_first=True)),
 ("O sırada Konya, *Selçukluların* başkentiydi.",P("Alaeddin Mosque Konya","ALAEDDİN CAMİİ · KONYA",must=["alaeddin","alâeddin","konya"])),
 ("Mevlânâ burada *müderris* oldu, ders verdi.",DOC("KAYIT","KONYA'YA GELİŞ","1228","CİVARI",sub="AİLESİYLE")),
 ("En ünlü eseri *Mesnevi*: 6 cilt, 25 binden fazla beyit.",NU("25.000+","BEYİT · MESNEVİ")),
 ("Ama hayatını değiştiren bir kitap değildi. Bir *insandı*.",TAPE("BİR KARŞILAŞMA"),"riser"),
 ("Bölüm 2'de: *Şems* kimdi?",T(["BÖLÜM 2","ŞEMS","KİMDİ?"])),
 ("Kaçırmamak için *takip et*.",FOL)]),
dict(title="Mevlânâ'yı Değiştiren Gizemli Adam: Şems 🔥 Bölüm 2 #shorts",desc="Kaynaklara göre Mevlânâ, gezgin derviş Şems-i Tebrîzî ile 15 Kasım 1244'te Konya'da karşılaştı. Bu dostluk onu şiire yöneltti. Şems 1248'de ortadan kayboldu; ne olduğu kesin bilinmiyor. Mevlânâ'nın Divan-ı Kebir'inde yaklaşık 35 bin beyit var."+KAY,tags=TAGS,
 thumb={"lines":["ŞEMS","KİMDİ?"],"red":1,"photo_search":"Shams Tabrizi"},broll=["Mevlana Museum Konya","Shams Tabrizi tomb Konya","Konya","whirling dervishes"],
 beats=[
 ("*15 Kasım 1244*. Konya'da bir karşılaşma her şeyi değiştirdi.",P("Shams Tabrizi Konya","ŞEMS-İ TEBRÎZÎ",must=["shams","şems","tabriz","tebriz"]),"hit"),
 ("Bir yanda ünlü âlim *Mevlânâ*.",SIGN("MEVLÂNA","green",tag="ÂLİM · 37 YAŞINDA")),
 ("Bir yanda yoksul, gezgin bir derviş: *Şems*.",SIGN("ŞEMS","brown",tag="GEZGİN DERVİŞ")),
 ("Anlatılana göre Şems, onun *atının dizginini* tuttu.",P("Konya street medieval","KARŞILAŞMA",ai=AI_MEET,ai_first=True)),
 ("Sorduğu soru, Mevlânâ'yı *derinden sarstı*.",QM("SORU?"),"riser"),
 ("Bir efsaneye göre Şems, onun *kitaplarını* havuza attı.",P("Mevlana books pool","EFSANE",ai=AI_BOOKS,ai_first=True)),
 ("O günden sonra âlim, *şair* oldu.",P("Rumi manuscript poetry","YAZI",ai=AI_WRITE,ai_first=True)),
 ("Divan-ı Kebir'de yaklaşık *35 bin* beyit var.",DOC("ESER","DİVAN-I KEBİR","35.000","BEYİT",sub="YAKLAŞIK")),
 ("Ama *1248'de* Şems bir gece ortadan kayboldu.",TAPE("KAYBOLDU · KAYBOLDU")),
 ("Ne olduğu hâlâ *kesin bilinmiyor*.",P("Shams Tabrizi tomb","ŞEMS'İN MAKAMI · KONYA",must=["shams","şems","tabriz","tebriz"])),
 ("Bölüm 3'te: semazenler neden *dönüyor*?",T(["BÖLÜM 3","NEDEN","DÖNÜYORLAR?"])),
 ("*Takip et* ki kaçırma.",FOL)]),
dict(title="Semazenler Neden Dönüyor? 🌀 Bölüm 3 #shorts",desc="Mevlevi Sema törenini UNESCO 2005'te ilan etti, 2008'de İnsanlığın Somut Olmayan Kültürel Mirası Temsili Listesi'ne aldı. Semazenin sikkesi nefsin mezar taşını, beyaz tennuresi kefenini simgeler; siyah hırkasını çıkarması yeniden doğuştur. Sağ el göğe açılır, sol el yere bakar; semazen kalbinin etrafında sağdan sola döner."+KAY,tags=TAGS,
 thumb={"lines":["NEDEN","DÖNÜYOR?"],"red":1,"photo_search":"whirling dervishes"},broll=["whirling dervishes","Mevlevi sema ceremony","Mevlana Museum Konya","Konya"],
 beats=[
 ("Semazenin her parçası bir *ölüm* simgesi. Neden?",SE("whirling dervishes","SEMA · KONYA"),"hit"),
 ("Başındaki uzun külah, *sikke*: nefsin mezar taşı.",SE("whirling dervish hat sikke","SİKKE · MEZAR TAŞI")),
 ("Beyaz eteklik, *tennure*: kefen.",SE("whirling dervish white","TENNURE · KEFEN")),
 ("Siyah *hırkayı* çıkarmak: yeniden doğuş.",SPLIT("HIRKA","TENNURE","YENİDEN DOĞUŞ"),"riser"),
 ("Sağ el *göğe* açık: Tanrı'dan alır.",SE("Mevlevi sema hands","SAĞ EL · GÖĞE")),
 ("Sol el *yere* döner: insanlara verir.",SE("sema ceremony Konya","SOL EL · YERE")),
 ("Semazen kalbinin etrafında, *sağdan sola* döner.",P("Mevlevi sema ceremony","SAĞDAN SOLA",must=SM)),
 ("Tören 1925'te kapanan tekkelerle *yasaklandı*.",DOC("KANUN","TEKKELER KAPANDI","1925","YILI",sub="TÜRKİYE")),
 ("Sonra UNESCO onu *insanlığın mirası* saydı.",DOC("UNESCO","MEVLEVİ SEMA TÖRENİ","2008","LİSTEDE",sub="2005'TE İLAN")),
 ("Sence en etkileyici an *hangisi*?",SPLIT("HIRKA","DÖNÜŞ","SENCE?")),
 ("Bölüm 4'te: neden ölüm gecesine *düğün* deniyor?",T(["BÖLÜM 4","DÜĞÜN","GECESİ"])),
 ("Kaçırmamak için *takip et*.",FOL)]),
dict(title="Ölüm Gecesine Neden Düğün Deniyor? 💍 Bölüm 4 #shorts",desc="Mevlânâ 17 Aralık 1273'te Konya'da öldü. Bu geceye Şeb-i Arûs, yani 'düğün gecesi' ya da 'vuslat gecesi' denir: ona göre ölüm, sevgiliye kavuşmaydı. Her yıl Aralık'ta Konya'da anma törenleri yapılır. UNESCO, doğumunun 800. yılı olan 2007'yi Uluslararası Mevlânâ Yılı ilan etti."+KAY,tags=TAGS,
 thumb={"lines":["ÖLÜM","DÜĞÜN MÜ?"],"red":1,"photo_search":"Mevlana Museum green dome"},broll=["Mevlana Museum Konya","Mevlana tomb","whirling dervishes","Konya"],
 beats=[
 ("Mevlânâ öldüğü geceye *düğün gecesi* dedi.",MU("green dome","YEŞİL KUBBE · KONYA"),"hit"),
 ("Tarih: *17 Aralık 1273*. Yer: Konya.",DOC("KAYIT","MEVLÂNA'NIN VEFATI","1273","17 ARALIK",sub="KONYA")),
 ("Bu geceye *Şeb-i Arûs* denir.",SIGN("ŞEB-İ ARÛS","green",tag="DÜĞÜN GECESİ")),
 ("Ona göre ölüm, *sevgiliye kavuşmaktı*.",SPLIT("AYRILIK","KAVUŞMA","ÖLÜM?"),"riser"),
 ("Anlatılana göre cenazesinde her inançtan *insanlar* yürüdü.",P("Konya funeral procession","CENAZE",ai=AI_NIGHT,ai_first=True)),
 ("Türbesi bugün *Mevlânâ Müzesi*.",MU("tomb","MEVLÂNA TÜRBESİ")),
 ("Her Aralık, *Şeb-i Arûs* törenleri yapılıyor.",SE("whirling dervishes Konya","ŞEB-İ ARÛS · KONYA")),
 ("Bu yıl da *7-17 Aralık* arası Konya'daydı.",SIGN("7-17 ARALIK","brown",tag="KONYA")),
 ("UNESCO, *2007'yi* Mevlânâ Yılı ilan etti.",DOC("UNESCO","MEVLÂNA YILI","2007","800. DOĞUM YILI")),
 ("Sence ölüme böyle bakmak *mümkün* mü?",SPLIT("EVET","HAYIR","SENCE?")),
 ("Bölüm 5'te: en ünlü sözü *gerçekten onun mu*?",T(["BÖLÜM 5","O SÖZ","ONUN MU?"])),
 ("*Takip et*, finali kaçırma.",FOL)]),
dict(title="'Gel, Ne Olursan Ol' Gerçekten Onun mu? 🤔 Bölüm 5 #shorts",desc="Coleman Barks'ın serbest çevirileri Mevlânâ'yı ABD'de 'en çok satan şair' yaptı; bu çevirilerin dünyada yarım milyondan fazla sattığı belirtiliyor. 'Gel, gel, ne olursan ol yine gel' dörtlüğü ise çok ünlü olsa da bazı araştırmacılara göre Mevlânâ'ya ait değil, ona sonradan mal edildi. Mevlânâ eserlerini çoğunlukla Farsça yazdı."+KAY,tags=TAGS,
 thumb={"lines":["O SÖZ","ONUN MU?"],"red":1,"photo_search":"Mevlana Museum Konya"},broll=BR,
 beats=[
 ("Mevlânâ'nın en ünlü sözü, belki *onun değil*.",MU("Konya","MEVLÂNA MÜZESİ"),"hit"),
 ("*Gel, gel, ne olursan ol, yine gel.*",TAPE("GEL · NE OLURSAN OL")),
 ("Bazı araştırmacılara göre bu dörtlük ona *sonradan* mal edildi.",QM("KİMİN?"),"riser"),
 ("Mevlânâ eserlerini çoğunlukla *Farsça* yazdı.",P("Masnavi manuscript","MESNEVİ YAZMASI",must=["masnavi","mesnevi","mathnawi","rumi"])),
 ("Batı onu *serbest çevirilerle* tanıdı.",SIGN("THE ESSENTIAL RUMI","blue",tag="ABD · 1995")),
 ("Bu çeviriler *yarım milyondan* fazla sattı.",NU("500.000+","KİTAP")),
 ("Ona *Amerika'nın en çok satan şairi* deniyor.",DOC("MACLEAN'S","EN ÇOK SATAN ŞAİR","ABD","",sub="BRAD GOOCH")),
 ("Ama bazı çevirilerde *dinî anlam* silinmiş diye eleştiriliyor.",SPLIT("ÇEVİRİ","ASLI","AYNI MI?")),
 ("Bugün türbesini her yıl *milyonlar* ziyaret ediyor.",MU("visitors","MEVLÂNA MÜZESİ")),
 ("Ve semazenler hâlâ *dönüyor*.",SE("whirling dervishes","SEMA")),
 ("Senin bildiğin *Mevlânâ sözü* hangisi? Yorumlara yaz!",QM("HANGİ SÖZ?")),
 ("Yeni dizi için *takip et*.",FOL)]),
]
build("S032_mevlana","Dizi: Mevlânâ'nın Sırları","İLGİNÇ BİLGİLER","dosya",["Mevlana Museum Konya","whirling dervishes"],parts,"Mevlânâ'nın Sırları")
