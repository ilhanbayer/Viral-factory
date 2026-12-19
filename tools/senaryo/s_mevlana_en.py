import sys; sys.path.insert(0,'.')
from series import *
from s_mevlana_ai import *
TAGS=["#rumi","#konya","#whirlingdervishes","#turkiye","#history","#shorts"]
KAY="\n\nSources: UNESCO, Oxford University Press, Maclean's, Britannica, Wikipedia (Rumi, Sufi whirling)."
SM=["dervish","derviş","sema","semazen","mevlevi","whirl"]
FOL={"type":"icon","name":"eye","label":"FOLLOW · NEXT PART"}
def MU(q,l,**k): return P("Mevlana Museum "+q,l,must=["mevlana","mevlâna","rumi"],**k)
def SE(q,l,**k): return P(q,l,must=SM,**k)
BR=["Mevlana Museum Konya","whirling dervishes","Mevlevi sema ceremony","Konya"]
parts=[
dict(title="America's Top Poet Is Buried in Türkiye 📚 Part 1 #shorts",desc="Rumi (Mevlânâ Jalal al-Din) was born on 30 September 1207 in Wakhsh, in today's Tajikistan, and died on 17 December 1273 in Konya, Türkiye. His family moved west in the years of the Mongol threat and settled in Konya around 1228. He has been called 'the best-selling poet in America'."+KAY,tags=TAGS,
 thumb={"lines":["AMERICA'S","TOP POET"],"red":1,"photo_search":"Mevlana Museum Konya"},broll=BR,
 beats=[
 ("One of America's *best-selling* poets is buried in Türkiye.",MU("Konya","MEVLANA MUSEUM · KONYA"),"hit"),
 ("You know him as *Rumi*.",SIGN("RUMI","green",tag="MEVLÂNA IN TURKISH")),
 ("But he wasn't *born* there.",QM("WHERE?")),
 ("He was born in *1207*, in today's Tajikistan.",MAP(route={"from":[69.0,38.0],"to":[32.5,37.9],"from_label":"Wakhsh","to_label":"Konya"},view="med",title="1207"),"riser"),
 ("As the *Mongols* advanced, his family headed west.",P("Seljuk caravanserai","THE JOURNEY",must=["caravan","kervan","han"])),
 ("After years on the road, they reached *Konya*.",P("Konya Seljuk","SELJUK KONYA",ai=AI_KONYA,ai_first=True)),
 ("Back then it was the capital of the *Seljuks*.",P("Alaeddin Mosque Konya","ALAEDDIN MOSQUE · KONYA",must=["alaeddin","alâeddin","konya"])),
 ("Rumi became a respected *teacher* there.",DOC("RECORD","ARRIVAL IN KONYA","1228","AROUND",sub="WITH HIS FAMILY")),
 ("His *Masnavi* has six books and over 25,000 couplets.",NU("25,000+","COUPLETS · MASNAVI")),
 ("But what changed his life wasn't a book. It was a *person*.",TAPE("ONE MEETING"),"riser"),
 ("Part 2: who was *Shams*?",T(["PART 2","WHO WAS","SHAMS?"])),
 ("*Follow* so you don't miss it.",FOL)]),
dict(title="The Stranger Who Turned Rumi Into a Poet 🔥 Part 2 #shorts",desc="According to the sources, Rumi met the wandering dervish Shams of Tabriz in Konya on 15 November 1244. The friendship turned the scholar into a poet. Shams vanished in 1248; what happened to him is still unclear. Rumi's Divan-e Shams has about 35,000 couplets."+KAY,tags=TAGS,
 thumb={"lines":["WHO WAS","SHAMS?"],"red":1,"photo_search":"Shams Tabrizi"},broll=["Mevlana Museum Konya","Konya Seljuk architecture","Konya","whirling dervishes"],
 beats=[
 ("*November 15, 1244*. One meeting in Konya changed everything.",P("Shams Tabrizi Mosque Konya","SHAMS OF TABRIZ",must=["tabriz","tebriz"]),"hit"),
 ("On one side: the famous scholar *Rumi*.",SIGN("RUMI","green",tag="SCHOLAR · AGE 37")),
 ("On the other: a poor wandering dervish, *Shams*.",SIGN("SHAMS","brown",tag="WANDERING DERVISH")),
 ("According to legend, Shams grabbed the *reins* of his horse.",P("Konya street medieval","THE MEETING",ai=AI_MEET,ai_first=True)),
 ("He asked a question that *shook* Rumi to the core.",QM("THE QUESTION?"),"riser"),
 ("One story says Shams threw Rumi's *books* into a fountain.",P("Rumi books pool","LEGEND",ai=AI_BOOKS,ai_first=True)),
 ("From then on, the scholar became a *poet*.",P("Rumi manuscript poetry","THE POET",ai=AI_WRITE,ai_first=True)),
 ("His Divan has about *35,000* couplets.",DOC("WORK","DIVAN-E SHAMS","35,000","COUPLETS",sub="ABOUT")),
 ("But in *1248*, Shams disappeared one night.",TAPE("VANISHED · VANISHED")),
 ("What happened to him is still *unclear*.",P("Shams Tabrizi Mosque Konya","THE DISAPPEARANCE",ai=AI_GONE,ai_first=True,must=["tabriz","tebriz"])),
 ("Part 3: why do the dervishes *whirl*?",T(["PART 3","WHY DO","THEY WHIRL?"])),
 ("*Follow* so you don't miss it.",FOL)]),
dict(title="Why Do Whirling Dervishes Spin? 🌀 Part 3 #shorts",desc="UNESCO proclaimed the Mevlevi Sema Ceremony in 2005 and inscribed it on the Representative List of the Intangible Cultural Heritage of Humanity in 2008. The tall hat (sikke) stands for the tombstone of the ego, the white skirt (tennure) for its shroud; removing the black cloak means spiritual rebirth. The right palm faces the sky, the left hand the earth, and the dervish turns right to left around the heart."+KAY,tags=TAGS,
 thumb={"lines":["WHY DO","THEY SPIN?"],"red":1,"photo_search":"whirling dervishes"},broll=["whirling dervishes","Mevlevi sema ceremony","Mevlana Museum Konya","Konya"],
 beats=[
 ("Every piece of a dervish's outfit is a symbol of *death*. Why?",SE("whirling dervishes","SEMA · KONYA"),"hit"),
 ("The tall hat, the *sikke*: the ego's tombstone.",SE("whirling dervish hat sikke","SIKKE · TOMBSTONE")),
 ("The white skirt, the *tennure*: its shroud.",SE("whirling dervish white","TENNURE · SHROUD")),
 ("Dropping the black *cloak* means rebirth.",SPLIT("BLACK CLOAK","WHITE ROBE","REBIRTH"),"riser"),
 ("Right palm *up*, to receive from God.",SE("Mevlevi sema hands","RIGHT HAND · SKY")),
 ("Left hand *down*, to pass it on to the world.",SE("sema ceremony Konya","LEFT HAND · EARTH")),
 ("They turn *right to left*, around the heart.",P("Mevlevi sema ceremony","RIGHT TO LEFT",must=SM)),
 ("In 1925, Türkiye *closed* the dervish lodges.",DOC("LAW","LODGES CLOSED","1925","YEAR",sub="TÜRKİYE")),
 ("Later, UNESCO called the ceremony *world heritage*.",DOC("UNESCO","MEVLEVI SEMA CEREMONY","2008","INSCRIBED",sub="PROCLAIMED 2005")),
 ("Which moment moves you *most*?",SPLIT("THE CLOAK","THE SPIN","YOUR PICK?")),
 ("Part 4: why is his death night called a *wedding*?",T(["PART 4","WEDDING","NIGHT"],2)),
 ("*Follow* so you don't miss it.",FOL)]),
dict(title="Why His Death Is Called a Wedding Night 💍 Part 4 #shorts",desc="Rumi died in Konya on 17 December 1273. The night is called Şeb-i Arus, the 'wedding night' or 'night of union': for him, death meant reunion with the Beloved. Every December, Konya holds memorial ceremonies; in 2026 they ran from 7 to 17 December. UNESCO declared 2007, the 800th anniversary of his birth, the International Rumi Year."+KAY,tags=TAGS,
 thumb={"lines":["DEATH OR","WEDDING?"],"red":1,"photo_search":"Mevlana Museum green dome"},broll=["Mevlana Museum Konya","Mevlana tomb","whirling dervishes","Konya"],
 beats=[
 ("Rumi called the night of his death his *wedding night*.",MU("green dome","THE GREEN DOME · KONYA"),"hit"),
 ("The date: *December 17, 1273*. Konya.",DOC("RECORD","RUMI'S DEATH","1273","DEC 17",sub="KONYA")),
 ("Turks call it *Şeb-i Arus*.",SIGN("ŞEB-İ ARUS","green",tag="WEDDING NIGHT")),
 ("For him, death meant *reunion* with God.",SPLIT("SEPARATION","REUNION","DEATH?"),"riser"),
 ("According to legend, people of *every faith* joined his funeral.",P("Konya funeral procession","THE FUNERAL",ai=AI_NIGHT,ai_first=True)),
 ("His tomb is now the *Mevlana Museum*.",MU("Konya","RUMI'S TOMB")),
 ("Every December, Konya holds *Şeb-i Arus* ceremonies.",SE("whirling dervishes Konya","ŞEB-İ ARUS · KONYA")),
 ("This year they ran from *December 7 to 17*.",SIGN("DEC 7-17","brown",tag="KONYA · 2026")),
 ("UNESCO named *2007* the International Rumi Year.",DOC("UNESCO","RUMI YEAR","2007","800TH BIRTHDAY")),
 ("Could you see death *this way*?",SPLIT("YES","NO","YOU?")),
 ("Part 5: are his famous quotes *really his*?",T(["PART 5","FAKE","QUOTES?"],2)),
 ("*Follow* for the finale.",FOL)]),
dict(title="Is That Famous Rumi Quote Even His? 🤔 Part 5 #shorts",desc="Coleman Barks' free versions made Rumi 'the best-selling poet in America'; they have reportedly sold more than half a million copies. Critics say some popular English versions strip out his Islamic references. In Türkiye, the famous 'Come, come, whoever you are' quatrain is also disputed: some researchers say it was attributed to him later. Rumi wrote mostly in Persian."+KAY,tags=TAGS,
 thumb={"lines":["IS IT","REALLY HIS?"],"red":1,"photo_search":"Mevlana Museum Konya"},broll=BR,
 beats=[
 ("That Rumi quote on your feed might *not be Rumi*.",MU("Konya","MEVLANA MUSEUM"),"hit"),
 ("He wrote mostly in *Persian*.",P("Masnavi manuscript","MASNAVI MANUSCRIPT",must=["masnavi","mesnevi","mathnawi","rumi"])),
 ("The West met him through *free versions*.",SIGN("THE ESSENTIAL RUMI","blue",tag="USA · 1995")),
 ("They sold over *half a million* copies.",NU("500,000+","COPIES")),
 ("He's been called *America's best-selling poet*.",DOC("MACLEAN'S","BEST-SELLING POET","USA","",sub="BRAD GOOCH")),
 ("But critics say many versions *erase* his faith.",SPLIT("TRANSLATION","ORIGINAL","SAME?"),"riser"),
 ("Even in Türkiye, his most famous line is *disputed*.",TAPE("COME · WHOEVER YOU ARE")),
 ("Some researchers say it was *added* to his name later.",QM("WHOSE?")),
 ("Millions still visit his tomb *every year*.",MU("visitors","MEVLANA MUSEUM")),
 ("And the dervishes still *whirl*.",SE("whirling dervishes","SEMA")),
 ("Which Rumi line do *you* know? Drop it below!",QM("YOUR QUOTE?")),
 ("*Follow* for the next series.",FOL)]),
]
build("S032e_mevlana_en","Series: Secrets of Rumi (EN)","HIDDEN TÜRKİYE","dosya",["Mevlana Museum Konya","whirling dervishes"],parts,"Secrets of Rumi",
      lang="en",voice={"engine":"edge","speaker":"christopher","rate":"+0%","pitch":"-2Hz"},logo={"brand":"HIDDEN TÜRKİYE","mono":"HT"},
      tail=lambda k,n: f"\n\nSeries: Secrets of Rumi — Part {k}/{n}. Watch all parts on the channel.")
