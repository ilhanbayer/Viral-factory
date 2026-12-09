import sys; sys.path.insert(0,'.')
from series import *
TAGS=["#galatakulesi","#istanbul","#beyoğlu","#tarih","#ilginçbilgiler","#shorts"]
KAY="\n\nKaynak: Wikipedia (Galata Kulesi), Vakıflar Genel Müdürlüğü, Hürriyet Daily News, Evliya Çelebi Seyahatnamesi."
AI_GENOA="medieval 14th century Genoese walled trading colony of Galata on a hill above the Golden Horn, a tall round stone tower with a conical roof rising above the walls, wooden merchant galleys in the harbor, documentary reenactment painting, realistic"
AI_FLY="17th century Ottoman man in a kaftan gliding with large handmade wooden-and-cloth bird wings over the Bosphorus strait, Istanbul skyline with mosques and minarets below, dramatic sky, realistic documentary reenactment photograph, wide shot"
AI_SULTAN="17th century Ottoman palace courtyard, a sultan's servant handing a small leather pouch of gold coins to a kneeling man in a kaftan, Topkapi style arcades, warm light, realistic documentary reenactment painting, faces not in close-up"
AI_FIRE="night view from the top of an old stone tower over a 19th century city of wooden houses, a large fire glowing orange in the distance, a watchman in an Ottoman uniform pointing toward the flames, realistic documentary reenactment photograph"
AI_DRUM="close-up of a large old Ottoman drum and a brass lantern on a stone parapet of a watchtower at dusk, city rooftops below, realistic documentary photograph, no people"
AI_FLAT="sepia 1870s photograph of a round medieval stone tower in Istanbul WITHOUT its conical roof, flat top with a small wooden structure, surrounded by old wooden houses, realistic historical photograph"
parts=[
dict(title="Galata Kulesi 678 Yaşında 🏰 Bölüm 1 #shorts",desc="Galata Kulesi 1348'de Cenevizliler tarafından 'Christea Turris' (İsa Kulesi) adıyla yapıldı; o dönem şehrin en yüksek yapısıydı. Bugün 62,59 m yüksekliğinde, duvarları 3,75 m kalınlığında."+KAY,tags=TAGS,
 thumb={"lines":["1348'DEN","BERİ"],"red":1,"photo_search":"Galata Tower Istanbul"},
 broll=["Galata Tower","Galata Istanbul","Golden Horn Istanbul","Karakoy Istanbul"],
 beats=[
 ("İstanbul'un en ünlü kulesini *Türkler* yapmadı.",P("Galata Tower Istanbul sunset","GALATA KULESİ"),"hit"),
 ("Yıl *1348*: kuleyi Cenevizli tüccarlar dikti.",DOC("KAYIT","GALATA KULESİ","1348","YILI",sub="CENEVİZ")),
 ("Galata o zaman surlarla çevrili bir *Ceneviz* kolonisiydi.",P("Genoese Galata colony medieval","CENEVİZ GALATASI",ai=AI_GENOA,ai_first=True),"riser"),
 ("Adı da Türkçe değildi: *Christea Turris*, yani İsa Kulesi.",SIGN("CHRISTEA TURRIS","brown",tag="İSA KULESİ")),
 ("Cenova'dan İstanbul'a uzanan bir *ticaret ağının* kalesiydi.",MAP(pins=[{"at":[8.93,44.41],"label":"Cenova"},{"at":"İstanbul","label":"Galata"}],route={"from":[8.93,44.41],"to":"İstanbul"},view="wide",title="CENOVA › GALATA")),
 ("Bitince şehrin *en yüksek* yapısı oldu.",RANK("1","GALATA KULESİ","EN YÜKSEK YAPI · 1348")),
 ("Bugün yüksekliği *62,59 metre*.",P("Galata Tower from below","62,59 METRE")),
 ("Duvarları tam *3,75 metre* kalınlığında.",P("Galata Tower stone wall closeup","3,75 M DUVAR")),
 ("Tepe zaten yüksek: kule deniz seviyesinden *61 metre* yukarıda başlıyor.",P("Galata Tower Golden Horn view","GALATA SIRTI")),
 ("Ama kuleyi asıl efsane yapan bir *adam* oldu.",QM("KİM?")),
 ("Bölüm 2'de: kuleden *kanat takıp* atlayan adam.",T(["BÖLÜM 2","KANATLI","ADAM"])),
 ("Kaçırmamak için *takip et*.",FOL)]),
dict(title="Galata'dan Uçan Adam: Hezarfen 🪽 Bölüm 2 #shorts",desc="Evliya Çelebi'nin anlattığına göre Hezarfen Ahmed Çelebi 1630'larda (Wikipedia'ya göre 1638) Galata Kulesi'nden kanatlarla atlayıp Üsküdar Doğancılar'a indi. Anlatılana göre IV. Murad ona bir kese altın verdi, sonra Cezayir'e sürdü. Hikâyenin doğruluğu tartışmalı."+KAY,tags=TAGS,
 thumb={"lines":["KITALAR ARASI","UÇUŞ?"],"red":1,"photo_search":"Hezarfen Ahmed Celebi"},
 broll=["Galata Tower","Bosphorus Istanbul","Uskudar Istanbul","Galata Tower view"],
 beats=[
 ("Bir adam Galata Kulesi'nden *Asya'ya* uçtu... anlatılana göre.",P("Hezarfen flight Galata","HEZARFEN",ai=AI_FLY,ai_first=True),"hit"),
 ("Adı *Hezarfen Ahmed Çelebi*: bin fenni bilen adam.",SIGN("HEZARFEN","brown",tag="BİN FEN BİLEN")),
 ("Önce kartalların *kanatlarını* inceledi.",P("eagle wings spread flight","KARTAL KANADI")),
 ("Sonra kendine *kanat* yaptı ve kulenin tepesine çıktı.",P("Galata Tower dome top closeup","KULENİN TEPESİ")),
 ("Rüzgârı arkasına alıp *Boğaz'ın* üstünden süzüldü.",P("Bosphorus aerial Istanbul","BOĞAZ")),
 ("Ve Üsküdar'da *Doğancılar'a* indi.",P("Uskudar Istanbul waterfront","ÜSKÜDAR · DOĞANCILAR"),"riser"),
 ("Yaklaşık *3,5 kilometre*, bir kıtadan ötekine.",SPLIT("AVRUPA","ASYA","3,5 KM")),
 ("Hikâyeyi anlatan tek kaynak *Evliya Çelebi*.",P("Evliya Celebi","EVLİYA ÇELEBİ")),
 ("Anlatılana göre IV. Murad ona bir kese *altın* verdi...",P("Ottoman gold coins pouch","BİR KESE ALTIN",ai=AI_SULTAN)),
 ("...sonra 'bu adam korkulur' deyip onu *Cezayir'e* sürdü.",MAP(pins=[{"at":"İstanbul","label":"İstanbul"},{"at":[3.06,36.75],"label":"Cezayir"}],route={"from":"İstanbul","to":[3.06,36.75]},view="wide",title="SÜRGÜN")),
 ("Bölüm 3'te: kule neden *hapishane* oldu?",T(["BÖLÜM 3","KULE","HAPİSHANE"])),
 ("*Takip et* ki kaçırma.",FOL)]),
dict(title="Galata Kulesi Hapishane Oldu 🔥 Bölüm 3 #shorts",desc="1453'ten sonra Ceneviz kolonisi dağıtıldı, kule yıkılmadı ve hapishane olarak kullanıldı. 1717'den itibaren Osmanlılar kuleyi yangın gözetleme kulesi yaptı; 1794 ve 1831 yangınlarında kule de hasar gördü."+KAY,tags=TAGS,
 thumb={"lines":["YANGIN","VAR!"],"red":1,"photo_search":"Galata Tower night"},
 broll=["Galata Tower","Galata Tower night","Istanbul old wooden houses","Galata Istanbul street"],
 beats=[
 ("Bu kule yüzyıllarca *İstanbul'u yangından* korudu.",P("Galata Tower night lights","GALATA · GECE"),"hit"),
 ("*1453*: İstanbul fethedildi, Ceneviz koloniyi teslim etti.",DOC("KAYIT","GALATA TESLİM","1453","YILI",sub="FETİH")),
 ("Kule *yıkılmadı*, ama yeni bir işe başladı.",P("Galata Tower medieval stone","ESKİ TAŞLAR")),
 ("Önce bir süre *hapishane* oldu.",P("Ottoman prison cell old","HAPİSHANE")),
 ("Asıl görevi ise *1717'de* geldi.",DOC("KAYIT","YANGIN KULESİ","1717","YILI",sub="GÖZETLEME")),
 ("Şehir *ahşap evlerle* doluydu; bir kıvılcım mahalleleri yakabilirdi.",P("Istanbul old wooden houses","AHŞAP İSTANBUL"),"riser"),
 ("Bekçiler gece gündüz tepeden *dumanı* gözledi.",P("fire watch Galata Tower night","YANGIN NÖBETİ",ai=AI_FIRE,ai_first=True)),
 ("Yangın görünce *davul* çalınır, haber şehre yayılırdı.",P("Ottoman drum lantern tower","YANGIN VAR!",ai=AI_DRUM,ai_first=True)),
 ("Ama kule de yandı: *1794'te* merdivenleri büyük zarar gördü.",TAPE("1794 YANGINI · 1794 YANGINI")),
 ("*1831'de* bir yangın daha, yeni bir onarım.",SPLIT("1794","1831","İKİ YANGIN")),
 ("Bölüm 4'te: kulenin *şapkası* neden kayboldu?",T(["BÖLÜM 4","KAYIP","KÜLAH"])),
 ("Kaçırmamak için *takip et*.",FOL)]),
dict(title="Galata Kulesi'nin Kayıp Külahı 🎩 Bölüm 4 #shorts",desc="Kulenin konik çatısı 19. yüzyılda kaldırıldı: 1854 fotoğraflarında var, 1862'de yok. 1965-67 restorasyonunda külah yeniden yapıldı ve kule halka açıldı. 2020'de müze olarak açıldı; 2023'te deprem güçlendirmesi başladı, kule 25 Mayıs 2024'te saatte 100 ziyaretçi sınırıyla yeniden açıldı."+KAY,tags=TAGS,
 thumb={"lines":["KÜLAHSIZ","GALATA"],"red":1,"photo_search":"Galata Tower 19th century"},
 broll=["Galata Tower","Galata Tower old photograph","Galata Tower cone roof","Istanbul skyline Galata"],
 beats=[
 ("Galata Kulesi bir zamanlar *külahsızdı*.",P("Galata Tower 19th century photograph without cone","KÜLAHSIZ KULE",ai=AI_FLAT,ai_first=True),"hit"),
 ("*1854* fotoğraflarında sivri çatı yerinde.",P("Galata Tower James Robertson photograph 1850s","1854")),
 ("Ama *1862'de* çekilen fotoğraflarda yok!",SPLIT("1854","1862","KAYBOLDU")),
 ("Bazı kaynaklara göre bir *fırtına* uçurdu.",P("storm clouds Istanbul","FIRTINA?")),
 ("Kule neredeyse *100 yıl* düz çatıyla kaldı.",P("Galata Tower early 20th century","DÜZ ÇATI")),
 ("*1965-67* restorasyonunda külah geri geldi.",DOC("KAYIT","KÜLAH GERİ","1967","YILI",sub="RESTORASYON"),"riser"),
 ("İçi *betonla* yenilendi ve kule halka açıldı.",P("Galata Tower interior","İÇ MEKÂN")),
 ("*2020'de* müze olarak yeniden açıldı.",P("Galata Tower museum","MÜZE · 2020")),
 ("2023'te *deprem güçlendirmesi* için yine kapandı.",P("Galata Tower restoration scaffolding","GÜÇLENDİRME")),
 ("Bugün kuleyi *Vakıflar Genel Müdürlüğü* yönetiyor.",P("Galata Tower entrance","VAKIFLAR")),
 ("Şimdi saatte en fazla *100 ziyaretçi* alıyor.",NU(100,"ZİYARETÇİ / SAAT")),
 ("Bölüm 5'te: kulenin *aşk efsanesi*.",T(["BÖLÜM 5","AŞK","EFSANESİ"])),
 ("*Takip et* ki kaçırma.",FOL)]),
dict(title="Galata Kulesi'nin Aşk Efsanesi 💞 Bölüm 5 #shorts",desc="Halk arasında anlatılan efsaneye göre Galata Kulesi'ne ilk kez birlikte çıkan çiftler evlenir. Seyir terası 51,65 metrede; kulenin dibindeki Tünel (1875) dünyanın en eski yeraltı raylı sistemlerinden biri."+KAY,tags=TAGS,
 thumb={"lines":["BİRLİKTE","ÇIKARSAN..."],"red":1,"photo_search":"Galata Tower view Istanbul"},
 broll=["Galata Tower","Galata Tower view","Istanbul panorama Golden Horn","Tunel Istanbul funicular"],
 beats=[
 ("Bu kuleye birlikte çıkan çiftler *evlenirmiş*.",P("Galata Tower view Istanbul panorama","GALATA'DAN MANZARA"),"hit"),
 ("Halk arasında anlatılan en sevilen *efsane* bu.",SIGN("AŞK EFSANESİ","brown",tag="ANLATILANA GÖRE")),
 ("Seyir terası *51,65 metre* yükseklikte.",P("Galata Tower observation deck","SEYİR TERASI")),
 ("Oradan *Haliç*, Boğaz ve Tarihi Yarımada bir arada görünüyor.",P("Golden Horn Istanbul from Galata","HALİÇ"),"riser"),
 ("Karşıda *Süleymaniye* ve Topkapı Sarayı.",P("Suleymaniye Mosque view from Galata","SÜLEYMANİYE")),
 ("Kulenin hemen altında bir başka rekor var: *Tünel*.",P("Tunel funicular Istanbul","TÜNEL")),
 ("*1875'te* açıldı; dünyanın en eski yeraltı raylılarından biri.",DOC("KAYIT","TÜNEL","1875","YILI",sub="KARAKÖY › BEYOĞLU")),
 ("Yukarıda ise *İstiklal Caddesi* ve nostaljik tramvay.",P("Istiklal Avenue nostalgic tram","İSTİKLAL")),
 ("678 yıllık kule hâlâ şehrin *en sevilen* manzarası.",P("Galata Tower sunset seagulls","GALATA · BUGÜN")),
 ("Dizinin sonu! Sen Galata Kulesi'ne *çıktın mı*? Yorumlara yaz.",SPLIT("ÇIKTIM","HENÜZ DEĞİL","SENCE?")),
 ("Yeni dizi için *takip et*.",FOL)]),
]
build("S023_galata_kulesi","Dizi: Galata Kulesi'nin Sırları","İLGİNÇ BİLGİLER","dosya",["Galata Tower","Istanbul","Golden Horn"],parts,"Galata Kulesi'nin Sırları")
