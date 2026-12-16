import sys; sys.path.insert(0,'.')
from series import *
from s_noel_ai import *
TAGS=["#santaclaus","#christmas","#stnicholas","#turkiye","#history","#shorts"]
KAY="\n\nSources: University of Oxford, Daily Sabah/AA, Euronews, Biography.com, TheCollector, Wikipedia (St. Nicholas Church, Demre)."
FOL={"type":"icon","name":"eye","label":"FOLLOW · NEXT PART"}
C1="St. Nicholas Church, Demre 5509.jpg"; C2="Church of Saint Nicholas fresco in dome (Myra Demre,Antalya, Turkey) 04.jpg"; C3="St Nicholas Church Demre 039.jpg"
C4="Myra Saint Nicolas church exterior east side 7413.jpg"; C5="Church of Saint Nicholas fresco in dome (Myra Demre,Antalya, Turkey) 05.jpg"
R1="Myra Rock Tombs.jpg"; R2="Myra Rock tombs south side in 2012 5583.jpg"
IC1="Saint Nicholas icon (2024-02-06).jpg"; IC2="Icon of Saint Nicholas, Saint Nicholas' church in Brașov.jpg"
BR=["St. Nicholas Church Demre","Myra rock tombs","Patara beach","Saint Nicholas icon"]
SN=["nichol","nicol","nikol"]
def CH(f,l,**k): return P("St. Nicholas Church Demre",l,commons=f,**k)
parts=[
dict(title="Santa Wasn't From the North Pole 🎅 Part 1 #shorts",desc="Saint Nicholas, the man behind Santa Claus, was born in Patara (around 270-280) and became bishop of Myra, today's Demre. Both are in Antalya, on the Mediterranean coast of Türkiye. Several sources give his death as December 6, 343."+KAY,tags=TAGS,
 thumb={"lines":["SANTA WAS","FROM HERE"],"red":1,"photo_search":"Saint Nicholas icon"},broll=BR,
 beats=[
 ("Santa isn't from the North Pole. He's from *Türkiye*.",P("Merry Old Santa Claus Thomas Nast",commons="Merry Old Santa Claus by Thomas Nast.jpg",label="SANTA CLAUS"),"hit"),
 ("His name was *Nicholas*, and he lived about 1,700 years ago.",NU("1,700","YEARS AGO")),
 ("He was born in *Patara*, on the Mediterranean coast.",MAP(pins=[{"at":[29.32,36.26],"label":"Patara"},{"at":[29.99,36.24],"label":"Demre · Myra"}],fill=["Antalya"],title="TÜRKİYE"),"riser"),
 ("No snow. No reindeer. Just *beaches* and orange trees.",P("Patara beach","PATARA",commons="Patara Beach (7023424101).jpg")),
 ("Then he became the bishop of *Myra*.",P("Ancient Myra city 4th century","MYRA",ai=AI_MYRA,ai_first=True)),
 ("Today it's called *Demre*, famous for tombs carved into cliffs.",P("Myra rock tombs",commons=R1,label="MYRA ROCK TOMBS")),
 ("He lost both parents *young*.",P("Saint Nicholas icon",commons=IC2,label="SAINT NICHOLAS")),
 ("Reportedly, he gave his inheritance to *the poor*.",SIGN("TO THE POOR","brown",tag="HIS INHERITANCE")),
 ("He died on *December 6*, 343.",DOC("RECORD","SAINT NICHOLAS","343","DECEMBER 6",sub="MYRA")),
 ("That's why many European kids still get gifts on *that day*.",CH(C1,"HIS CHURCH · DEMRE")),
 ("But why *gifts* at all?",QM("GIFTS?")),
 ("Part 2: the night of the *gold bags*.",T(["PART 2","BAGS OF","GOLD"],2)),
 ("*Follow* so you don't miss it.",FOL)]),
dict(title="The Dark Story Behind Christmas Stockings 🧦 Part 2 #shorts",desc="Legend says Nicholas secretly left gold at night for three sisters whose father could not afford their dowries. In one version the gold landed in stockings drying by the fire, which is often linked to today's Christmas stockings."+KAY,tags=TAGS,
 thumb={"lines":["3 BAGS","OF GOLD"],"red":1,"photo_search":"Saint Nicholas icon"},broll=BR+["Christmas stockings fireplace"],
 beats=[
 ("Christmas stockings exist because of *three bags of gold*.",P("Christmas stockings","THE STOCKING",commons="Girl's Christmas stockings (78098638).jpg"),"hit"),
 ("The legend starts in *Myra*, in a poor man's house.",P("Myra ruins Demre",commons=R2,label="MYRA · TÜRKİYE")),
 ("He had *three daughters* and no money for dowries.",P("Saint Nicholas legend three poor girls","THREE SISTERS",commons="Palmerino Di Guido - St Nicholas Throwing the Gold Bars to Three Poor Girls - WGA16955.jpg")),
 ("Back then, that could mean being *sold into slavery*.",TAPE("NO DOWRY · NO DOWRY"),"riser"),
 ("One night, someone *secretly* left a bag of gold.",P("Saint Nicholas dowry gold window","AT NIGHT",ai=AI_GIVER,ai_first=True)),
 ("Then another. *Three bags* in all.",NU("3","BAGS OF GOLD")),
 ("The mystery man was *Nicholas*.",P("Saint Nicholas dowry","SAINT NICHOLAS",commons="Saint Nicholas Providing Dowries MET DT273088.jpg")),
 ("In one version, the gold fell into *stockings* drying by the fire.",SIGN("STOCKINGS","blue",tag="THE LEGEND")),
 ("Night. Secret gifts. Stockings. *Sound familiar?*",SPLIT("NICHOLAS","SANTA","SAME MAN?")),
 ("His church still stands in *Demre*, Türkiye.",CH(C2,"DEMRE · TÜRKİYE")),
 ("But his bones are gone. They were *stolen*.",T(["HIS BONES","STOLEN!"])),
 ("That's Part 3. *Follow* along.",FOL)]),
dict(title="Santa's Bones Were Stolen 🦴 Part 3 #shorts",desc="In 1087 Italian sailors carried Nicholas's remains from Myra to Bari. The church of San Nicolò al Lido in Venice holds as many as 500 more fragments. Oxford researchers dated a pelvis fragment linked to the saint to the 4th century: that does not prove it is his, but it does not rule it out either."+KAY,tags=TAGS,
 thumb={"lines":["SANTA'S","BONES"],"red":1,"photo_search":"Basilica San Nicola Bari"},broll=["Basilica di San Nicola Bari Italy","St. Nicholas Church Demre","Saint Nicholas icon","Bari old town"],
 beats=[
 ("Santa's bones were *stolen* from Türkiye.",CH(C3,"HIS CHURCH · DEMRE"),"hit"),
 ("The year: *1087*. Italian sailors landed at Myra.",DOC("RECORD","RAID ON MYRA","1087","YEAR",sub="SAILORS FROM BARI"),"riser"),
 ("They broke open the tomb and *took the bones*.",P("sailors tomb church 11th century","THE TOMB RAID",ai=AI_CHURCHRAID,ai_first=True)),
 ("Then they sailed for *Italy*.",P("medieval ship sailors relics","BOUND FOR BARI",ai=AI_SHIP,ai_first=True)),
 ("Most are still in Bari, in the *Basilica of San Nicola*.",P("Basilica di San Nicola Bari Italy",must=["san nicola","bari"],label="BARI · ITALY")),
 ("But *Venice* has up to 500 pieces too!",NU("500","BONE FRAGMENTS")),
 ("Oxford tested one *bone* said to be his.",P("bone laboratory sample","THE OXFORD TEST",ai=AI_LAB,ai_first=True)),
 ("The result: *4th century*. Exactly his time.",SIGN("4TH CENTURY","blue",tag="CARBON DATING")),
 ("It's *not proof*. But it's not ruled out either.",SPLIT("NOT PROOF","NOT RULED OUT","YOUR CALL?")),
 ("So where is his *original grave*?",QM("THE GRAVE?")),
 ("Part 4: what they found in *2024*.",T(["PART 4","THE LOST","TOMB"],2)),
 ("*Follow* so you don't miss it.",FOL)]),
dict(title="Did They Find Santa's Tomb? ⚱️ Part 4 #shorts",desc="In December 2024 a team led by Ebru Fatma Fındık announced a limestone sarcophagus in the two-story annex of St. Nicholas Church in Demre, Türkiye. Its lid is about 2 metres long. At the time of the reports nobody knew whose it was, and the team said it was too early for conclusions."+KAY,tags=TAGS,
 thumb={"lines":["SANTA'S","TOMB?"],"red":1,"photo_search":"St. Nicholas Church Demre"},broll=["St. Nicholas Church Demre","Myra rock tombs","St Nicholas Church Myra fresco","Demre"],
 beats=[
 ("Archaeologists may have found *Santa's tomb*.",P("St. Nicholas Church Demre","A TOMB AT HIS CHURCH",commons=C3),"hit"),
 ("The place: *St. Nicholas Church* in Demre, Türkiye.",CH(C4,"ST. NICHOLAS CHURCH")),
 ("For centuries, this church lay *buried*.",P("church buried silt","BURIED IN SILT",ai=AI_SILT,ai_first=True)),
 ("Floods had filled it with *mud*.",TAPE("FLOOD · MUD"),"riser"),
 ("Digs have been going on since *1989*.",DOC("RECORD","DEMRE DIG","1989","STARTED",sub="DAILY SABAH")),
 ("Then, *December 2024*: a limestone sarcophagus!",SIGN("DECEMBER 2024","brown",tag="THE FIND")),
 ("Its lid is about *2 meters* long.",NU("2","METERS · LID")),
 ("Who's inside? The team said it's *too early* to tell.",CH(C5,"DEMRE · TÜRKİYE")),
 ("They're hoping for one thing: a *name* carved in stone.",QM("A NAME?")),
 ("So for now, it's a *maybe*, not proof.",SPLIT("IT'S HIM","IT'S NOT","YOUR VOTE?")),
 ("Part 5: how did a bishop end up in a *red suit*?",T(["PART 5","THE RED","SUIT"],2)),
 ("*Follow* for the finale.",FOL)]),
dict(title="Coca-Cola Didn't Invent Santa's Suit 🎅 Part 5 #shorts",desc="The Dutch Sinterklaas became Santa Claus in America. The 1823 poem 'A Visit from St. Nicholas' gave him a flying sleigh and reindeer, and Thomas Nast's 1881 drawing showed a red suit with white fur trim. Coca-Cola's ads came in the 1930s: they spread the look, they did not invent it."+KAY,tags=TAGS,
 thumb={"lines":["WHO MADE","HIM RED?"],"red":1,"photo_search":"Merry Old Santa Claus Thomas Nast"},broll=["Merry Old Santa Claus Thomas Nast","Santa Claus Harpers Nast","Saint Nicholas icon","St. Nicholas Church Demre"],
 beats=[
 ("Coca-Cola did *not* invent Santa's red suit.",P("Merry Old Santa Claus Thomas Nast","NAST'S SANTA",commons="Merry Old Santa Claus by Thomas Nast.jpg"),"hit"),
 ("In the Netherlands, Saint Nicholas became *Sinterklaas*.",SIGN("SINTERKLAAS","blue",tag="THE NETHERLANDS")),
 ("Dutch settlers brought him to *America*.",P("New Amsterdam Dutch colony","NEW AMSTERDAM",ai=AI_DUTCH,ai_first=True)),
 ("Sinterklaas slowly turned into *Santa Claus*.",SPLIT("SINTERKLAAS","SANTA CLAUS","SAME GUY")),
 ("In *1823*, a poem gave him flying reindeer.",DOC("RECORD","THE FAMOUS POEM","1823","YEAR",sub="C. C. MOORE"),"riser"),
 ("The sleigh, the chimney: it's all *in there*.",P("flying sleigh reindeer night","SLEIGH AND REINDEER",ai=AI_SLEIGH,ai_first=True)),
 ("In *1881*, artist Thomas Nast drew the red suit with white fur.",P("Santa Claus Harpers Nast","THOMAS NAST · 1881",commons="Merry Old Santa Claus by Thomas Nast.jpg")),
 ("Coca-Cola's famous ads? The *1930s*.",SIGN("1930s","blue",tag="THE ADS")),
 ("That's about *50 years* later.",NU("50","YEARS LATER")),
 ("And it all began here: *Demre*, Türkiye.",CH(C1,"DEMRE · TÜRKİYE")),
 ("Did you *know* that? Tell me in the comments!",SPLIT("I KNEW","NO WAY","BE HONEST")),
 ("That's the series. *Follow* for the next one!",FOL)]),
]
build("S030e_santa_en","Series: The Real Santa Claus (EN)","HIDDEN TÜRKİYE","dosya",["St. Nicholas Church Demre","Myra rock tombs","Saint Nicholas icon"],parts,"The Real Santa Claus",
      lang="en",voice={"engine":"edge","speaker":"christopher","rate":"+0%","pitch":"-2Hz"},logo={"brand":"HIDDEN TÜRKİYE","mono":"HT"},
      tail=lambda k,n: f"\n\nSeries: The Real Santa Claus — Part {k}/{n}. Watch all parts on the channel.")
