import sys; sys.path.insert(0,'.')
from series import *
from s_lale_ai import *
TAGS=["#tulips","#tulipmania","#history","#turkiye","#istanbul","#shorts"]
KAY="\n\nSources: IUCN, Fitzwilliam Museum (Cambridge), British Library, Hürriyet Daily News, City A.M., NTV."
TU=["tulip","lale","tulipa","tulpen","tulp"]
FOL={"type":"icon","name":"eye","label":"FOLLOW · NEXT PART"}
def TL(q,l,**k): return P(q,l,must=TU,**k)
BR=["tulip field","Emirgan Park tulips","tulips Istanbul","Keukenhof tulips"]
parts=[
dict(title="Tulips Aren't Dutch! 🌷 Part 1 #shorts",desc="A new study reported by IUCN traces the common ancestor of all living tulips to Central Asia, about 22.8 million years ago. Kyrgyzstan alone has 27 wild tulip species, and 27 of the 53 Central Asian species assessed are threatened with extinction. Tulips reached Europe from Ottoman Istanbul."+KAY,tags=TAGS,
 thumb={"lines":["NOT","DUTCH"],"red":1,"photo_search":"tulip field"},broll=BR,
 beats=[
 ("If you think tulips are *Dutch*, think again.",TL("tulip field Netherlands","TULIP FIELDS · NETHERLANDS"),"hit"),
 ("Their real home is the mountains of *Central Asia*.",MAP(pins=[{"at":[74.6,41.2],"label":"Kyrgyzstan"},{"at":[69.2,41.3],"label":"Uzbekistan"},{"at":[28.97,41.0],"label":"Istanbul"}],view="med",title="BIRTHPLACE"),"riser"),
 ("There, tulips still grow *wild* between rocks.",TL("wild tulip mountains","WILD TULIPS · CENTRAL ASIA",ai=AI_WILD)),
 ("Their common ancestor lived there *22.8 million years* ago.",DOC("IUCN · 2026","COMMON ANCESTOR","22.8","MILLION YEARS",sub="CENTRAL ASIA")),
 ("Kyrgyzstan alone has *27 wild species*.",NU("27","WILD SPECIES")),
 ("Like this one: *Tulipa greigii*.",TL("Tulipa greigii","TULIPA GREIGII")),
 ("But many are *in danger*: 27 of 53.",DOC("IUCN","THREATENED SPECIES","27/53","SPECIES",sub="CENTRAL ASIA")),
 ("From there, tulips reached Anatolia and *Istanbul*.",TL("Emirgan Park tulips","EMİRGAN · ISTANBUL")),
 ("The Ottomans even painted them on *tiles*.",P("Iznik tile tulip","İZNİK TILE",must=["iznik","tile","çini"])),
 ("So how did Europe *find* them?",QM("HOW?")),
 ("Part 2: an ambassador's *secret bag*.",T(["PART 2","THE","AMBASSADOR"],2)),
 ("*Follow* so you don't miss it.",FOL)]),
dict(title="The Word 'Tulip' Means Turban 👳 Part 2 #shorts",desc="Austrian ambassador Ogier Ghiselin de Busbecq took tulip bulbs and seeds from the court of Suleiman the Magnificent to Vienna in 1554. The word 'tulip' comes from the Turkish 'tülbent' (turban), because Europeans thought the flower looked like one. Carolus Clusius brought tulips to Leiden in 1593; the first Dutch tulip bloomed in spring 1594."+KAY,tags=TAGS,
 thumb={"lines":["TULIP =","TURBAN"],"red":1,"photo_search":"tulip"},broll=["Busbecq","Hortus Botanicus Leiden","tulip","Suleiman the Magnificent"],
 beats=[
 ("The word *tulip* actually comes from Turkish.",TL("red tulip","TULIP"),"hit"),
 ("It's from *tülbent*: turban.",SPLIT("TÜLBENT","TULIP","SAME ROOT")),
 ("Europeans thought the flower looked like a *turban*.",P("Ottoman turban","TURBAN",must=["turban","sarık","kavuk"])),
 ("The story starts at the court of *Suleiman the Magnificent*.",P("Suleiman the Magnificent portrait","SULEIMAN THE MAGNIFICENT",must=["suleiman","süleyman","suleyman"])),
 ("An Austrian ambassador, *Busbecq*, was in Istanbul.",P("Ogier Ghiselin de Busbecq","BUSBECQ",must=["busbecq","busbeck"])),
 ("He packed *tulip bulbs* for the trip home.",P("tulip bulbs gift","ISTANBUL · 1550s",ai=AI_BUSBECQ,ai_first=True)),
 ("In *1554*, the first bulbs reached Vienna.",MAP(route={"from":[28.97,41.0],"to":[16.37,48.2],"from_label":"Istanbul","to_label":"Vienna"},view="med",title="1554"),"riser"),
 ("Then botanist *Clusius* took them to Leiden.",P("Carolus Clusius","CAROLUS CLUSIUS",must=["clusius","l'écluse","ecluse"])),
 ("In spring *1594*, the first Dutch tulip bloomed.",P("Hortus Botanicus Leiden","LEIDEN BOTANICAL GARDEN",must=["leiden","hortus"])),
 ("And the Dutch went *crazy*.",TAPE("THE MADNESS BEGINS")),
 ("Part 3: one bulb for a *whole house*!",T(["PART 3","ONE BULB","ONE HOUSE"],2)),
 ("*Follow* so you don't miss it.",FOL)]),
dict(title="One Tulip Bulb for a Whole House 🏠 Part 3 #shorts",desc="Dutch 'tulip mania' peaked in the winter of 1636-37. A single 'Semper Augustus' bulb was reportedly valued at 10,000 guilders, enough for a grand canal house in Amsterdam. According to the classic account, the crash began on 3 February 1637 when a Haarlem auction found no buyers. By the end of the year some tulips sold for one percent of their value six months earlier."+KAY,tags=TAGS,
 thumb={"lines":["1 BULB","1 HOUSE"],"red":1,"photo_search":"Semper Augustus tulip"},broll=["Semper Augustus tulip","Amsterdam canal houses","tulip painting 17th century","Haarlem"],
 beats=[
 ("One tulip bulb for an *Amsterdam house*. Reportedly.",P("Semper Augustus tulip","SEMPER AUGUSTUS",must=["semper","augustus"]),"hit"),
 ("The year is *1636*. The Dutch are tulip-crazy.",TAPE("TULIP MANIA")),
 ("The most wanted was the striped *Semper Augustus*.",TL("tulip watercolour 17th century","17TH-CENTURY TULIP")),
 ("One bulb was valued at *10,000 guilders*.",DOC("RECORD","SEMPER AUGUSTUS","10,000","GUILDERS",sub="1630s"),"riser"),
 ("That could buy a grand *canal house*.",P("Amsterdam canal houses","AMSTERDAM",must=["amsterdam","gracht","canal"])),
 ("Bulbs changed hands *without ever leaving the ground*.",SPLIT("BULB","CONTRACT","NO FLOWER")),
 ("Then *February 3, 1637*: an auction in Haarlem.",P("Haarlem tavern auction","HAARLEM · 1637",ai=AI_AUCTION,ai_first=True)),
 ("The price dropped and dropped… *nobody bid*.",QM("BUYERS?")),
 ("By year's end, some tulips sold for *1 percent*.",NU("1%","VALUE LEFT")),
 ("It's often called history's first *economic bubble*.",P("Jan Brueghel satire tulipomania","SATIRE OF TULIP MANIA",must=["tulip","tulp","brueghel","bruegel"])),
 ("Part 4: the *secret* behind those stripes.",T(["PART 4","THE","SECRET"],2)),
 ("*Follow* so you don't miss it.",FOL)]),
dict(title="The Priciest Tulips Were Actually Sick 🦠 Part 4 #shorts",desc="The flamed, striped tulips prized during tulip mania were infected with a virus (tulip breaking virus), which also weakened the bulb's ability to produce offsets. Historian Anne Goldgar's 2007 research found the mania was far less widespread than legend says: she found fewer than half a dozen people in financial trouble."+KAY,tags=TAGS,
 thumb={"lines":["SICK","TULIPS"],"red":1,"photo_search":"broken tulip striped"},broll=["striped tulip","tulip painting 17th century","Semper Augustus tulip","tulip field"],
 beats=[
 ("The world's most expensive tulips were actually *sick*.",TL("striped tulip flamed","FLAMED TULIP"),"hit"),
 ("Those flame-like *stripes* came from a virus.",SIGN("TULIP BREAKING VIRUS","green",tag="THE CAUSE")),
 ("But in the 1630s, *nobody knew*.",QM("WHY?"),"riser"),
 ("You couldn't *predict* the stripes, so they were rare.",TL("tulip painting 17th century","17TH-CENTURY TULIP PAINTING")),
 ("The virus also made bulbs *weaker* at multiplying.",SPLIT("RARE","PRICEY","SICK")),
 ("So what drove prices sky-high was a *disease*.",TAPE("A DISEASE · A DISEASE")),
 ("Did the mania *ruin* the country?",QM("RUINED?")),
 ("Historian Anne Goldgar dug through the *archives*.",DOC("RESEARCH","ANNE GOLDGAR","2007","BOOK",sub="TULIPMANIA")),
 ("People in real financial trouble: *fewer than six*!",DOC("GOLDGAR","IN TROUBLE","<6","PEOPLE",sub="FOUND IN RECORDS")),
 ("Most deals simply stayed *on paper*.",TL("Semper Augustus tulip","SEMPER AUGUSTUS")),
 ("Part 5: the Ottoman *Tulip Era*.",T(["PART 5","THE TULIP","ERA"],2)),
 ("*Follow* for the finale.",FOL)]),
dict(title="Ottoman Tulip Era: 839 Tulips and a Revolt 🌷 Part 5 #shorts",desc="'Tulip Era' (Lale Devri) is historian Ahmet Refik's name for 1718-1730, the reign of Sultan Ahmed III and Grand Vizier Nevşehirli Damat İbrahim Pasha. According to Hürriyet Daily News, Istanbul had 839 tulip varieties by 1726. A revolt in 1730 toppled the sultan and the grand vizier was executed. In spring 2026, Istanbul planted 3.58 million tulips."+KAY,tags=TAGS,
 thumb={"lines":["TULIP","ERA"],"red":1,"photo_search":"Emirgan Park tulips"},broll=["Emirgan Park tulips","Ahmed III","Fountain of Ahmed III","tulips Istanbul"],
 beats=[
 ("In Ottoman Istanbul, one bulb was reportedly worth *1,000 gold coins*.",TL("Emirgan Park tulips","EMİRGAN · ISTANBUL"),"hit"),
 ("The years *1718 to 1730* are called the Tulip Era.",DOC("HISTORY","TULIP ERA","1718","1730",sub="NAMED BY AHMET REFİK")),
 ("Sultan *Ahmed III* ruled with his vizier, İbrahim Pasha.",P("Ahmed III portrait","SULTAN AHMED III",must=["ahmed","ahmet"])),
 ("By *1726*, Istanbul had 839 tulip varieties.",NU("839","VARIETIES"),"riser"),
 ("New tulips were *registered*, and prices were fixed.",SIGN("TULIP REGISTER","brown",tag="1720s")),
 ("Legend says candles were carried on the backs of *tortoises* at garden parties.",P("tulip garden Ottoman night","TULIP FESTIVAL",ai=AI_PARTY,ai_first=True)),
 ("A symbol of the era: the *Fountain of Ahmed III*.",P("Fountain of Ahmed III","FOUNTAIN OF AHMED III",must=["ahmed","ahmet"])),
 ("But in *1730*, a revolt broke out.",TAPE("REVOLT · 1730")),
 ("The sultan lost his throne. The vizier was *executed*.",SPLIT("TULIPS","REVOLT","THE END")),
 ("Today Istanbul plants *millions* of tulips every spring.",DOC("ISTANBUL · 2026","TULIPS PLANTED","3,580,000","BULBS",sub="EMİRGAN, GÜLHANE, GÖZTEPE")),
 ("So whose flower is it? *Türkiye or Holland*? Comment below!",SPLIT("TÜRKİYE","HOLLAND","YOUR VOTE?")),
 ("*Follow* for the next series.",FOL)]),
]
build("S033e_lale_en","Series: The Secret History of Tulips (EN)","HIDDEN TÜRKİYE","dosya",["tulip field","Emirgan Park tulips"],parts,"The Secret History of Tulips",
      lang="en",voice={"engine":"edge","speaker":"christopher","rate":"+0%","pitch":"-2Hz"},logo={"brand":"HIDDEN TÜRKİYE","mono":"HT"},
      tail=lambda k,n: f"\n\nSeries: The Secret History of Tulips — Part {k}/{n}. Watch all parts on the channel.")
