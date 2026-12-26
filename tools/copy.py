"""Hand-written Swedish copy for the generated pages.

Kept out of build.py so text edits never touch layout. Fragments are plain
HTML; `{y}` is the page's year and `{n}` the län name where used. AdSense
rejected the site for "low value content", so every generated page carries a
few hundred words that the tables alone cannot say.
"""

HUB = {}
GROUPS = {}
DAYS = {}

HUB["year"] = """
<h2>Så fungerar röda dagar</h2>
<p>En röd dag är en allmän helgdag enligt 1 § <a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-1989253-om-allmanna-helgdagar_sfs-1989-253/" rel="noopener">lag (1989:253) om allmänna helgdagar</a>: söndagar, däribland påskdagen och pingstdagen, samt nyårsdagen, trettondedag jul, första maj, juldagen, annandag jul, långfredagen, annandag påsk, Kristi himmelsfärdsdag, nationaldagen, midsommardagen och alla helgons dag. Det blir tretton namngivna dagar om året.</p>
<p>Enligt 2 § har sex av dem fasta datum (nyårsdagen, trettondedag jul, första maj, nationaldagen, juldagen och annandag jul), fem räknas från påskdagen (långfredagen, påskdagen, annandag påsk, Kristi himmelsfärdsdag och pingstdagen) och två ligger alltid på en lördag (midsommardagen och alla helgons dag). Därför varierar antalet röda dagar som hamnar på en vardag från år till år; tabellen ovan visar hur det blir {y}.</p>
<h2>Aftnar och andra lediga dagar</h2>
<p>Midsommarafton, julafton och nyårsafton är inte allmänna helgdagar, men enligt 3 a § <a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/semesterlag-1977480_sfs-1977-480/" rel="noopener">semesterlagen</a> jämställs de med söndag och räknas därför inte som semesterdagar. I tabellen står de som Ledig. Vad som gäller på din arbetsplats står i ditt avtal.</p>
<h2>Röda dagar och semester</h2>
<p>Du har rätt till 25 semesterdagar per semesterår (4 § semesterlagen), och lördag, söndag, röda dagar och de tre aftnarna räknas inte som semesterdagar (3 a §). Det är hela poängen med klämdagar: en semesterdag mellan en röd dag och en helg ger flera lediga dagar. Tabellen Smartast semester ovan och sidan för klämdagar visar exakt vilka datum du behöver ta ut {y}. Reglerna förklaras på sidan om <a href="/semesterlagen/">semesterlagen</a>.</p>
<h2>Vad kolumnerna betyder</h2>
<p>Typ-kolumnen skiljer på tre saker. Röd dag är en allmän helgdag enligt lag. Ledig är en afton som inte är röd men som semesterlagen jämställer med söndag. Märkesdag är en dag som står i almanackan utan att vara ledig, som mors dag, fars dag och lucia. Klämdag-kolumnen visar om det finns en vardag intill helgdagen som är värd att ta ledigt.</p>
<h2>Planera året</h2>
<p>Kristi himmelsfärdsdag är enligt 2 § den sjätte torsdagen efter påskdagen, så fredagen efter är alltid en klämdag. Långfredagen och annandag påsk ger alltid en fyradagarshelg, och de fyra vardagarna före långfredagen ger tio lediga dagar i rad. De dagar som har fasta datum vandrar genom veckan, så deras klämdagar kommer och går med årtalet. Kalendrarna längst ned visar hela året med veckonummer, och varje månad går att skriva ut.</p>
"""

HOME = """
<h2>Så använder du sidan</h2>
<p>Den här sidan räknar alltid från dagens datum: tabellen ovan visar de lediga dagar som ligger närmast framför dig, oavsett om de är röda dagar enligt lag eller aftnar som i praktiken är lediga. Klicka på en dag för datum fem år framåt, svaret på om den är röd och vad som brukar gälla för öppettider och arbete. Vill du se hela året på en gång, med veckonummer och alla klämdagar, väljer du året i tabellen År för år.</p>
<h2>Varför antalet lediga dagar skiljer sig mellan åren</h2>
<p>Sverige har alltid tretton röda dagar, men hur många av dem som faktiskt ger ledigt beror på veckodagen. Sex av dem har fasta datum och vandrar genom veckan, och en röd dag som hamnar på en lördag eller söndag ersätts inte med en annan dag. Ett år där juldagarna, nyårsdagen och nationaldagen ligger på vardagar kan därför ge flera lediga dagar mer än ett år där de faller på helger. Kolumnen På vardagar visar skillnaden direkt.</p>
<h2>Semester, klämdagar och lov i samma plan</h2>
<p>Den som har barn i skolan planerar ofta efter loven, och den som har semesterdagar kvar efter klämdagarna. Sportlovet och höstlovet ligger fast per län, medan påsklov, sommarlov och jullov bestäms av kommunen. Kombinerar du höstlovet med allhelgonahelgen, eller sportlovet med en vecka semester, får du ut mest av dagarna. Alla datum här räknas fram ur lagen och kyrkoårets regler, inte skrivs in för hand, så de stämmer även för kommande år.</p>
"""

HUB["klamdagar"] = """
<h2>Vad är en klämdag?</h2>
<p>En klämdag är en vanlig arbetsdag som ligger inklämd mellan en röd dag och en helg, eller mellan två lediga dagar. Klämdagen är inte ledig i sig, och tar du ut den som semester kostar den en semesterdag. Poängen är utväxlingen: en dag ut, fyra eller fler dagar ledigt.</p>
<h2>Så räknar vi</h2>
<p>Listan ovan tar varje sammanhängande rad av arbetsdagar mellan två lediga dagar och prövar att ta en, två eller tre semesterdagar. Ett tillfälle kommer med om vinsten är minst tre lediga dagar utöver de dagar du tar ut, och om spannet innehåller en röd dag eller en afton på en vardag. Två enstaka klämdagar som bara skiljs åt av lediga dagar slås ihop. Tabellen för 1–20 semesterdagar prövar i stället varje möjlig period under året och väljer den längsta. Lördag och söndag räknas som lediga, liksom de röda dagarna i 1 § <a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-1989253-om-allmanna-helgdagar_sfs-1989-253/" rel="noopener">lagen om allmänna helgdagar</a> och midsommarafton, julafton och nyårsafton, som 3 a § <a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/semesterlag-1977480_sfs-1977-480/" rel="noopener">semesterlagen</a> jämställer med söndag.</p>
<h2>Klämdagar som återkommer varje år</h2>
<p>Kristi himmelsfärdsdag är enligt 2 § lagen om allmänna helgdagar den sjätte torsdagen efter påskdagen, så fredagen efter är en klämdag varje år: en semesterdag ger fyra dagar ledigt. Långfredagen är fredagen före påskdagen och annandag påsk dagen efter, så de fyra vardagarna före långfredagen ger tio lediga dagar i rad. Nyårsdagen, trettondedag jul, första maj, nationaldagen och juldagarna har fasta datum och vandrar genom veckan, så deras klämdagar kommer och går med årtalet.</p>
<h2>Vem bestämmer om du får ledigt?</h2>
<p>Ni kan komma överens om när du tar semester. Går det inte bestämmer arbetsgivaren, om inget annat avtalats (11 § semesterlagen). Om inget annat avtalats ska du få minst fyra veckor i följd under juni–augusti (12 §). Vill du ha en klämdag ledig är det därför bra att fråga i god tid.</p>
"""

HUB["skollov"] = """
<h2>Så bestäms loven</h2>
<p>Läsåret i grundskolan ska enligt skolförordningen ha minst 178 skoldagar och minst tolv lovdagar utöver helgerna. Exakt när loven ligger bestämmer varje kommun i sin läsårsplan, och friskolor får sätta egna datum. Sportlovet och höstlovet har ändå blivit så samordnade att de i praktiken följer länet: alla kommuner i Stockholms län har sportlov samma vecka, alla i Skåne en annan.</p>
<h2>Varför sportlovet ligger olika veckor</h2>
<p>Sportlovet infördes under andra världskriget som kokslov: skolorna stängde en vecka på vintern för att spara bränsle. Efter kriget behölls veckan som ett friluftslov, och för att sprida trycket på fjällanläggningar och tåg fick länen olika veckor. Mönstret är i stort sett detsamma varje år, Götaland först, Svealand i mitten och Norrland sist. Tabellen ovan har den vecka som gäller {y}; det är sällan den ändras, men kontrollera alltid mot skolans läsårsplan.</p>
<h2>Höstlovet</h2>
<p>Höstlovet är vecka 44 i praktiskt taget hela landet, alltid den vecka som slutar med alla helgons dag. Sedan 2016 kallas det läslov i många kommuner efter en satsning på läsning, men veckan är densamma.</p>
<h2>Påsklov, sommarlov och jullov</h2>
<p>De tre övriga loven varierar mer. Påsklovet ligger antingen veckan före eller veckan efter påsk beroende på kommun, och kan därför skilja sig mellan grannkommuner. Sommarlovet börjar i mitten av juni och slutar i mitten av augusti, oftast tio veckor. Jullovet börjar några dagar före jul och slutar strax efter trettondedag jul. Eftersom de datumen sätts per kommun listar vi dem inte här; din skolas läsårsplan är den enda säkra källan.</p>
<p>Lovveckorna gäller grundskolan. Gymnasieskolorna har i regel samma sportlov och höstlov, medan förskolan och fritidshemmet är öppna som vanligt under loven, oftast med förbokning. Friskolor följer ofta kommunens lov, men inte alltid.</p>
"""

GROUPS["pask"] = """
<h2>Varför påsken flyttar sig</h2>
<p>Påskdagen är den första söndagen efter den första fullmånen på eller efter vårdagjämningen, räknat efter kyrkans tabeller snarare än den faktiska månen. Därför kan påskdagen infalla så tidigt som 22 mars och så sent som 25 april. Långfredagen, påskafton och annandag påsk följer med, liksom Kristi himmelsfärdsdag 39 dagar senare och pingstdagen 49 dagar senare. Hela den rörliga delen av almanackan hänger på ett enda datum.</p>
<h2>Lediga dagar under påsken</h2>
<p>Långfredagen och annandag påsk är röda dagar, påskdagen är en söndag och påskafton en lördag. Det ger en fyradagarshelg utan att en enda semesterdag går åt. Ta skärtorsdagen och de tre dagarna före, så är du ledig tio dagar i följd för fyra semesterdagar; hur klämdagarna faller {y} ser du på klämdagssidan. Skärtorsdagen är dessutom halvdag i många kollektivavtal.</p>
<h2>Påsklovet</h2>
<p>Skolornas påsklov ligger antingen veckan före påsk, stilla veckan, eller veckan efter, och det avgörs kommun för kommun. Är du osäker, se läsårsplanen. Sidan för skollov visar bara sportlov och höstlov, eftersom de är de enda loven som är samordnade per län.</p>
"""

GROUPS["midsommar"] = """
<h2 id="datum">Varför midsommar flyttar sig</h2>
<p>Enligt 2 § <a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-1989253-om-allmanna-helgdagar_sfs-1989-253/" rel="noopener">lag (1989:253) om allmänna helgdagar</a> infaller midsommardagen den lördag som infaller under tiden 20–26 juni. Midsommarafton är dagen före, alltså en fredag mellan 19 och 25 juni. Enligt <a href="https://www.nordiskamuseet.se/aretsdagar/midsommar" rel="noopener">Nordiska museet</a> var midsommaraftonens fasta datum den 23 juni fram till 1952, och från 1953 ligger den alltid på en fredag.</p>
<h2 id="rod-dag">Är midsommarafton en röd dag?</h2>
<p>Nej. Midsommardagen står bland de allmänna helgdagarna i 1 § lagen om allmänna helgdagar, men midsommarafton gör det inte. Däremot säger 3 a § <a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/semesterlag-1977480_sfs-1977-480/" rel="noopener">semesterlagen</a> att midsommarafton, julafton och nyårsafton jämställs med söndag. Ligger midsommarafton mitt i din semester räknas den alltså inte som en semesterdag.</p>
<h2 id="semester">Semestern runt midsommar</h2>
<p>Om inget annat avtalats ska du enligt 12 § semesterlagen få minst fyra veckors sammanhängande semester under juni–augusti. Eftersom midsommarafton inte kostar någon semesterdag kan det löna sig att låta ledigheten börja eller sluta vid midsommar. Tabellen ovan visar exakt hur lång ledigheten blir {y} för en till fem semesterdagar.</p>
<h2 id="kallor">Källor</h2>
<ul>
<li><a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-1989253-om-allmanna-helgdagar_sfs-1989-253/" rel="noopener">Lag (1989:253) om allmänna helgdagar</a>, 1 och 2 §§, riksdagen.se.</li>
<li><a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/semesterlag-1977480_sfs-1977-480/" rel="noopener">Semesterlag (1977:480)</a>, 3 a och 12 §§, riksdagen.se.</li>
<li><a href="https://www.nordiskamuseet.se/aretsdagar/midsommar" rel="noopener">Midsommar</a>, Nordiska museet (datumet före och efter 1953).</li>
</ul>
<p class="meta">Datumen i tabellerna är uträknade ur lagens regel, inte inskrivna för hand.</p>
"""

GROUPS["jul"] = """
<h2>Röda dagar och aftnar i jul</h2>
<p>Juldagen och annandag jul är röda dagar; julafton är det inte, men den räknas som söndag i semesterlagen och i praktiken är landet stängt. Trettondedag jul den 6 januari är också en röd dag, medan trettondagsafton ofta är halvdag. Nyårsdagen är röd och nyårsafton jämställs med söndag på samma sätt som julafton. Vilka veckodagar de här datumen hamnar på avgör hur mycket ledighet julen ger utan semester: en jul där julafton är torsdag ger fyra dagar i rad, en jul där julafton är lördag ger nästan ingenting.</p>
<h2>Mellandagarna</h2>
<p>Mellandagarna är vardagarna mellan annandag jul och nyårsafton, som mest fyra stycken. Tar du dem som semester blir du ofta ledig från julafton till efter nyår, mer än en vecka för tre eller fyra semesterdagar. På många arbetsplatser är mellandagarna lugna, och en del företag stänger helt och drar dagarna från semestern. Räkna på ditt år på klämdagssidan.</p>
<h2>Jullovet</h2>
<p>Skolornas jullov börjar vanligen några dagar före julafton och pågår till strax efter trettondedag jul, ungefär två och en halv vecka. Datumen sätts av varje kommun.</p>
"""

DAYS["nyarsdagen"] = """
<h2>Om nyårsdagen</h2>
<p>Nyårsdagen är årets första röda dag och en av de sex helgdagarna med fast datum. Dagen efter nyårsafton är nästan allt stängt, och de flesta butiker öppnar först den 2 januari. Infaller nyårsdagen på en torsdag är fredagen den 2 januari en klämdag, ofta i kombination med dagarna före trettondedag jul den 6 januari.</p>
<p>Nyårsafton är inte en röd dag men jämställs med söndag i semesterlagen, så den kostar ingen semester. Ligger nyårsafton och nyårsdagen på torsdag och fredag får du fyra dagar i rad utan att ta ut något.</p>
<p>Systembolaget är stängt och kollektivtrafiken går i regel enligt söndagstidtabell. Den som arbetar på nyårsdagen får i många kollektivavtal storhelgstillägg, det högsta ob-tillägget. De första vardagarna i januari är ofta lugna på arbetsplatserna, och många lägger några semesterdagar där för att förlänga julledigheten fram till trettondedag jul.</p>
"""

DAYS["trettondedag-jul"] = """
<h2>Om trettondedag jul</h2>
<p>Trettondedag jul den 6 januari firas till minne av de tre vise männens besök och är en röd dag i Sverige, till skillnad från i Danmark och Norge. Trettondagsafton den 5 januari är inte ledig enligt lag, men många kollektivavtal ger halvdag.</p>
<p>Hamnar trettondedagen på en tisdag eller torsdag blir måndagen eller fredagen en klämdag, ofta i kombination med den 2 januari. Trettondedag jul avslutar julen i almanackan; tjugondag Knut den 13 januari, då granen dansas ut, är ingen helgdag.</p>
<p>Trettondedag jul markerar för många slutet på julledigheten: skolornas jullov slutar ungefär samtidigt, och veckan efter är den första hela arbetsveckan på året. Butikerna har söndagsöppet och Systembolaget är stängt. För den som arbetar räknas dagen som helgdag med ob-tillägg.</p>
"""

DAYS["langfredagen"] = """
<h2>Om långfredagen</h2>
<p>Långfredagen är fredagen före påskdagen och en röd dag till minne av Jesu korsfästelse. Fram till 1969 rådde nöjesförbud på långfredagen, med stängda biografer och danslokaler. Eftersom påsken flyttar sig varierar långfredagen mellan 20 mars och 23 april.</p>
<p>Tillsammans med annandag påsk ger den en fyradagarshelg utan semester. Skärtorsdagen dagen före är halvdag på många arbetsplatser och en av årets bästa klämdagar.</p>
<p>Systembolaget är stängt under hela påskhelgen från långfredagen till annandag påsk, så den som vill handla inför påskmiddagen behöver göra det senast skärtorsdagen. Butiker har i dag oftast söndagsöppet, och kollektivtrafiken går enligt helgtidtabell. I många kollektivavtal räknas påskhelgen som storhelg med förhöjt ob-tillägg.</p>
"""

DAYS["paskafton"] = """
<h2>Om påskafton</h2>
<p>Påskafton är lördagen före påskdagen och ingen röd dag, men den är alltid en lördag och därför ledig för de flesta. Det är dagen för påskmiddagen och påskäggen, och butikerna har ofta begränsade öppettider. Påskafton infaller mellan 21 mars och 24 april.</p>
<p>Fyra dagar i rad, långfredag, påskafton, påskdagen och annandag påsk, är lediga för alla som arbetar vardagar, och med skärtorsdagen som semesterdag blir det fem.</p>
<p>Påskafton är en av de få lördagar då Systembolaget håller stängt, tillsammans med midsommarafton, julafton och nyårsafton. Påskris, ägg, sill och lamm hör till traditionerna, liksom barn som klär ut sig till påskkärringar. Kvällen före, skärtorsdagen, är enligt folktron den kväll häxorna flyger till Blåkulla.</p>
"""

DAYS["paskdagen"] = """
<h2>Om påskdagen</h2>
<p>Påskdagen är kyrkoårets viktigaste dag och alltid en söndag mellan 22 mars och 25 april. Datumet räknas fram som den första söndagen efter första fullmånen efter vårdagjämningen. Eftersom påskdagen alltid är en söndag ger den ingen extra ledighet i sig, men den styr långfredagen, annandag påsk, Kristi himmelsfärdsdag och pingstdagen. Alla rörliga helgdagar i Sverige räknas från påskdagen.</p>
<p>Tidig påsk betyder att påsklovet och Kristi himmelsfärdsdag kommer tidigt på våren; sen påsk ger en Kristi himmelsfärdsdag i början av juni.</p>
<p>Påskdagen är den lugnaste dagen under påskhelgen: många butiker har kortare öppettider och Systembolaget är stängt. I kyrkan firas påskdagsmässa. Eftersom datumet räknas fram ur månens faser kan påsken skilja nästan en månad mellan två år, vilket påverkar allt från påsklov till när Kristi himmelsfärdsdag och pingst infaller.</p>
"""

DAYS["annandag-pask"] = """
<h2>Om annandag påsk</h2>
<p>Annandag påsk är måndagen efter påskdagen och en röd dag. Den är den enda röda dagen som alltid infaller på en måndag, vilket gör att påsken alltid ger en lång helg oavsett år. Den som tar hela veckan efter påsk är ledig tio dagar för fyra semesterdagar.</p>
<p>I Danmark, Norge, Finland och Tyskland är annandag påsk också helgdag, så påskveckan är lugn i stora delar av norra Europa.</p>
<p>Annandag påsk är den dag då många reser hem efter påskhelgen, och vägar och tåg är ofta som mest belastade på eftermiddagen. Butiker har vanligen söndagsöppet och Systembolaget är stängt. Den som arbetar får helgdagstillägg enligt de flesta kollektivavtal. Påsklovet i skolan ligger i många kommuner veckan som börjar på annandagen.</p>
"""

DAYS["valborg"] = """
<h2>Om valborgsmässoafton</h2>
<p>Valborgsmässoafton den 30 april är inte en röd dag. Det är en vanlig arbetsdag, men många kollektivavtal ger halv dag, och i universitetsstäderna Uppsala och Lund tar staden i praktiken ledigt. Dagen firas med brasor och vårsånger på kvällen.</p>
<p>Dagen efter, första maj, är röd. Infaller första maj på en tisdag är valborg en måndag och själv en klämdag; infaller första maj på en torsdag är det fredagen den 2 maj som blir klämdag.</p>
<p>Butiker och Systembolaget har öppet som vanligt, men stänger ofta tidigare än en vanlig vardag. Majbrasor tänds i hela landet, ofta arrangerade av hembygdsföreningar, och vårsången framförs av manskörer. I Uppsala och Lund samlar studentfirandet tiotusentals besökare, med champagnegalopp och forsränning i Uppsala.</p>
"""

DAYS["forsta-maj"] = """
<h2>Om första maj</h2>
<p>Första maj har varit allmän helgdag i Sverige sedan 1939, den första helgdagen utan kyrklig bakgrund, och är arbetarrörelsens dag med demonstrationer i de flesta städer. Datumet är fast, så dagen vandrar genom veckan: på en tisdag eller torsdag ger den en klämdag, på en helg ger den ingenting.</p>
<p>Valborgsmässoafton dagen före är halvdag på många arbetsplatser, vilket gör att första maj på en torsdag ger en nästan fyra dagar lång helg för en enda semesterdag.</p>
<p>Systembolaget är stängt och butikerna har söndagsöppet. Kollektivtrafiken går enligt helgtidtabell, men i städerna kan bussar ledas om på grund av demonstrationstågen. För den som arbetar räknas första maj som helgdag med ob-tillägg. Eftersom valborg och första maj ligger intill varandra blir de ett naturligt tillfälle för en kort vårledighet.</p>
"""

DAYS["kristi-himmelsfard"] = """
<h2>Om Kristi himmelsfärdsdag</h2>
<p>Kristi himmelsfärdsdag infaller 39 dagar efter påskdagen och därför alltid på en torsdag, mellan 30 april och 3 juni. Det gör fredagen efter till Sveriges säkraste klämdag: en semesterdag ger fyra dagar ledigt, och tar du också måndag till onsdag samma vecka blir det nio dagar för fyra.</p>
<p>Dagen kallas i folkmun Kristi flygare. Söndagen tio dagar senare är pingstdagen, och i vissa år ligger nationaldagen den 6 juni bara några dagar bort, så maj och början av juni är årets tätaste helgdagsperiod.</p>
<p>Systembolaget är stängt och butikerna har söndagsöppet. Klämdagen fredagen efter är så populär att många arbetsplatser har stängt helt eller är halvtomma, och skolorna i en del kommuner har lovdag. Boka resor och stugor tidigt; den långa helgen i maj är en av vårens mest efterfrågade.</p>
"""

DAYS["mors-dag"] = """
<h2>Om mors dag</h2>
<p>Mors dag firas i Sverige den sista söndagen i maj, sedan 1919 när dagen infördes efter amerikansk förebild. Den är ingen röd dag, men eftersom den alltid är en söndag är den ledig för de flesta.</p>
<p>Datumet skiljer sig från många andra länder: i USA, Danmark och Finland är det andra söndagen i maj, i Norge andra söndagen i februari. Vissa år sammanfaller mors dag med pingstdagen.</p>
<p>Traditionen är frukost på sängen, blommor och ett kort, ofta förberett av barnen i förskola eller skola. Blomsterhandlarna har mors dag som en av årets största dagar. Eftersom dagen alltid är en söndag följer butikernas öppettider söndagens, och Systembolaget har stängt.</p>
"""

DAYS["nationaldagen"] = """
<h2>Om nationaldagen</h2>
<p>Sveriges nationaldag den 6 juni blev röd dag 2005 och ersatte då annandag pingst, som slutade vara helgdag samma år. Datumet minns Gustav Vasas kungaval 1523 och 1809 års regeringsform. Dagen kallades svenska flaggans dag från 1916 och blev nationaldag 1983.</p>
<p>Eftersom datumet är fast hamnar nationaldagen vissa år på en helg, och då får de anställda ingen ersättningsdag. En del kollektivavtal kompenserar detta med en extra ledig dag, eftersom annandag pingst alltid var en måndag.</p>
<p>Systembolaget är stängt och butikerna har söndagsöppet. Kungafamiljen deltar i firandet på Skansen i Stockholm, och nya svenska medborgare välkomnas vid ceremonier i många kommuner. Flaggan hissas på allmänna flaggstänger. När nationaldagen ligger på en tisdag eller torsdag ger den en klämdag mitt i försommaren.</p>
"""

DAYS["pingstdagen"] = """
<h2>Om pingstdagen</h2>
<p>Pingstdagen infaller 49 dagar efter påskdagen, alltid en söndag mellan 10 maj och 13 juni. Den är en röd dag men ger som söndag ingen extra ledighet. Annandag pingst, måndagen efter, var röd dag fram till 2004 men togs bort när nationaldagen blev helgdag 2005.</p>
<p>Pingsten är en av årets mest populära bröllopshelger, och pingstdagen sammanfaller vissa år med mors dag.</p>
<p>Systembolaget är stängt och butikerna har söndagsöppet. Pingsten firar den helige andes utgjutande över lärjungarna och är en av kyrkans tre stora högtider tillsammans med jul och påsk. Pingstafton dagen före är en lördag och ingen helgdag.</p>
"""

DAYS["midsommarafton"] = """
<h2>Om midsommarafton</h2>
<p>Midsommarafton är fredagen mellan 19 och 25 juni. Den är inte en röd dag enligt lag, men jämställs med söndag i semesterlagen, och praktiskt taget hela landet har stängt. Butiker stänger tidigt eller håller helt stängt, och kollektivtrafiken går som på en söndag.</p>
<p>Torsdagen före är en klämdag: en semesterdag ger fyra lediga dagar. Midsommardagen på lördagen är den röda dagen.</p>
<p>Systembolaget är stängt, så inköpen görs dagarna före. Firandet är i stort sett detsamma i hela landet: midsommarstång, dans kring den, sill, färskpotatis och jordgubbar. Trafiken ut från städerna är som tätast torsdag eftermiddag, och många tågavgångar blir fullbokade veckor i förväg. Den som arbetar har storhelgstillägg i de flesta avtal.</p>
"""

DAYS["midsommardagen"] = """
<h2>Om midsommardagen</h2>
<p>Midsommardagen är den lördag som infaller mellan 20 och 26 juni och en röd dag. Före 1953 firades den alltid den 24 juni. Eftersom den nu alltid är en lördag ger den ingen ledighet utöver helgen, men den är fortfarande en helgdag med allt vad det innebär för öppettider och ob-tillägg.</p>
<p>Midsommarhelgen är starten på industrisemestern: veckan efter går många på fyra veckors sammanhängande ledighet.</p>
<p>Dagen efter midsommarafton är en av årets lugnaste dagar: många butiker har kortare öppettider och Systembolaget är stängt. Kollektivtrafiken går enligt helgtidtabell. Midsommardagen avslutar också försommarens tätaste helgperiod, som börjar med Kristi himmelsfärdsdag och fortsätter med pingst och nationaldagen.</p>
"""

DAYS["alla-helgons-dag"] = """
<h2>Om alla helgons dag</h2>
<p>Alla helgons dag är den lördag som infaller mellan 31 oktober och 6 november, och en röd dag. Före 1953 firades den den 1 november. Fredagen före, allhelgonaafton, är halvdag i många kollektivavtal, och höstlovet i skolorna ligger alltid samma vecka, vecka 44.</p>
<p>Alla helgons dag ska inte blandas ihop med allhelgonadagen den 1 november eller alla själars dag söndagen efter, som båda finns i almanackan men inte är lediga. Halloween den 31 oktober är samma helgs kväll i engelskspråkig tradition, men ingen ledig dag.</p>
<p>Systembolaget är stängt och butikerna har söndagsöppet. Under helgen tänds ljus på gravar över hela landet, och kyrkogårdarna har ofta öppet längre och fyllda parkeringar. Många kyrkor har minnesgudstjänster och konserter. Eftersom höstlovet ligger samma vecka är det också en helg då många familjer reser.</p>
"""

DAYS["fars-dag"] = """
<h2>Om fars dag</h2>
<p>Fars dag firas i Sverige, Norge, Finland, Island och Estland andra söndagen i november, en nordisk tradition som skiljer sig från resten av världen där tredje söndagen i juni är vanligast. Dagen är ingen röd dag men alltid en söndag.</p>
<p>I Sverige firas fars dag i november sedan 1949; innan dess låg den i juni som i USA.</p>
<p>Firandet liknar mors dag, med frukost på sängen och presenter, men är oftast mindre. Eftersom fars dag ligger i november sammanfaller den med att julhandeln börjar, och många butiker gör kampanjer veckan före. Dagen är en allmän flaggdag i Finland, men inte i Sverige.</p>
"""

DAYS["lucia"] = """
<h2>Om lucia</h2>
<p>Lucia den 13 december är ingen röd dag utan en vanlig arbetsdag med luciatåg i skolor och på arbetsplatser tidigt på morgonen. Datumet är fast; infaller det på en helg hålls luciatågen oftast fredagen före eller måndagen efter.</p>
<p>Dagen är Sankta Lucias dag i den katolska kalendern, och i den gamla julianska kalendern var den 13 december årets längsta natt, vilket är skälet till ljusen. Nästa lediga dag är julafton.</p>
<p>Butiker, Systembolaget och kollektivtrafik har öppet som vanligt. Luciatåget med lucia, tärnor, stjärngossar och tomtenissar framförs i förskolor, skolor, kyrkor och på äldreboenden, ofta i flera omgångar under veckan. Lussekatter med saffran bakas från början av december, och många arbetsplatser bjuder på glögg och pepparkakor.</p>
"""

DAYS["julafton"] = """
<h2>Om julafton</h2>
<p>Julafton den 24 december är inte en röd dag enligt lag men i praktiken årets mest lediga dag: semesterlagen jämställer den med söndag, nästan alla arbetsplatser är stängda och butikerna stänger tidigt.</p>
<p>Infaller julafton på en torsdag blir det fyra dagar ledigt i rad utan semester; på en fredag blir det fredag till söndag. Hamnar julafton på en lördag eller söndag ger julen nästan ingen extra ledighet, eftersom röda dagar på helger inte kompenseras i Sverige.</p>
<p>Systembolaget är stängt, och de flesta butiker har öppet en kort stund på förmiddagen. Kollektivtrafiken går ofta enligt lördags- eller söndagstidtabell. Det svenska julfirandet sker på julafton snarare än juldagen: julbord, Kalle Anka klockan 15 och tomten på kvällen. Den som arbetar har storhelgstillägg i de flesta kollektivavtal.</p>
"""

DAYS["juldagen"] = """
<h2>Om juldagen</h2>
<p>Juldagen den 25 december är en röd dag med fast datum, så veckodagen vandrar från år till år. Vilken veckodag juldagen hamnar på avgör hur mellandagarna faller och hur långt ledigt julen ger; se klämdagssidan för ditt år.</p>
<p>Traditionellt firas juldagen stillsamt efter julaftons fest, med julotta i kyrkan tidigt på morgonen. Nästan allt är stängt, även de butiker som hade öppet på julafton.</p>
<p>Juldagen är en av de få dagar på året då många butiker håller helt stängt, och kollektivtrafiken går i glesare takt än en vanlig söndag. Den som arbetar på juldagen får storhelgstillägg i de flesta kollektivavtal. Många använder dagen till att resa vidare till släkt inför annandagen.</p>
"""

DAYS["annandag-jul"] = """
<h2>Om annandag jul</h2>
<p>Annandag jul den 26 december är en röd dag till minne av den förste martyren Stefanos. Den är årets sista röda dag och den som gör mellandagarna intressanta: vardagarna mellan annandag jul och nyårsafton är som mest fyra, och tar du dem som semester är du ledig från julafton till efter nyår.</p>
<p>Mellandagsrean börjar traditionellt på annandagen. Nyårsafton fem dagar senare jämställs med söndag i semesterlagen.</p>
<p>Butikerna öppnar ofta tidigt för mellandagsrean, medan Systembolaget är stängt. Kollektivtrafiken går enligt helgtidtabell. Annandagen är traditionellt en dag för bandy, fotbollsmatcher på tv och resor hem efter julen. Den som arbetar har i de flesta avtal storhelgstillägg även på annandagen.</p>
"""

DAYS["nyarsafton"] = """
<h2>Om nyårsafton</h2>
<p>Nyårsafton den 31 december är ingen röd dag enligt lag men jämställs med söndag i semesterlagen, precis som julafton och midsommarafton. De flesta arbetsplatser har stängt, och butiker stänger tidigt. Nyårsdagen dagen efter är röd.</p>
<p>Ligger nyårsafton och nyårsdagen på torsdag och fredag får du fyra dagar i rad utan semester. Mellandagarna före nyårsafton är de klassiska klämdagarna i slutet av året.</p>
<p>Systembolaget är stängt, så inköpen görs senast dagen före. Butiker stänger tidigt på eftermiddagen och kollektivtrafiken går ofta med extra turer på natten. Strax före tolv läses Tennysons dikt Nyårsklockan upp från Skansen i tv, en tradition sedan slutet av 1800-talet.</p>
"""


# Sportlov per city. Venues checked on their own websites 2026-12-26; re-check before each sportlov.
# Prices only where the venue states them. (name, url, what, price)
SPORTLOV_NOTE = ("Uppgifterna är hämtade från respektive ställes webbplats i december 2026. "
                 "Öppettider och priser kan ändras, så kolla innan ni åker.")
SPORTLOV = {
    "stockholm": {
        "namn": "Stockholm", "lan": "stockholm",
        "scope": "Det gäller grundskolorna i Stockholms stad och de flesta kommuner i länet, men kolla din skolas läsårstider.",
        "intro": "Många av Stockholms museer är gratis för barn, och när det är kallt finns både isbana mitt i city och skidbacke i stan.",
        "tips": [
            ("Vasamuseet", "https://www.vasamuseet.se/", "Regalskeppet Vasa från 1600-talet, på Djurgården.", "Gratis för barn 0–18 år"),
            ("Naturhistoriska riksmuseet", "https://www.nrm.se/", "Djur, dinosaurier och rymden, plus filmer i Cosmonova.", "Utställningarna gratis för barn 2–18 år"),
            ("Tekniska museet", "https://www.tekniskamuseet.se/", "Teknik att prova själv, med Teknoleket för de yngsta.", "Gratis för barn 0–6 år"),
            ("Junibacken", "https://www.junibacken.se/", "Sagohus med Astrid Lindgrens figurer, för barn 0–8 år.", "Entré"),
            ("Rum för Barn, Kulturhuset", "https://kulturhusetstadsteatern.se/bibliotek/rum-for-barn", "Bibliotek och lekrum för barn 0–9 år vid Sergels torg.", "Gratis"),
            ("Kungsträdgårdens isbana", "https://kungstradgarden.stockholm/isbanan/", "Utomhusisbana mitt i city, öppen november–mars.", "Gratis, skridskohyra finns"),
            ("Hammarbybacken", "https://www.skistar.com/sv/hammarbybacken/", "Skidbacke i stan med skidskola. Öppet beror på snön.", "Liftkort"),
            ("Skansen", "https://www.skansen.se/", "Friluftsmuseum med nordiska djur; Lill-Skansen har vinteröppet.", "Entré"),
            ("Eriksdalsbadet", "https://motionera.stockholm/trana-gymma-simma/eriksdalsbadet/", "Äventyrsbad med rutschkana och lekbassänger på Södermalm.", "Entré"),
        ],
        "lov": 'Stockholms stad samlar gratis lovaktiviteter för barn och unga i kalendern på <a href="https://ung.stockholm/aktuellt/?t=event&amp;c=246" rel="noopener">Ung i Stockholm</a>, med filtret Sportlov. Programmet brukar komma några veckor före lovet. Biblioteken har också egna lovprogram.',
        "faq_what": "Populärt är museerna på Djurgården (Vasamuseet, Junibacken, Tekniska museet, Skansen), Naturhistoriska riksmuseet, skridskor i Kungsträdgården och skidor i Hammarbybacken.",
        "faq_free": "Ja. Vasamuseet och Naturhistoriska riksmuseets utställningar är gratis för barn, Rum för Barn på Kulturhuset är gratis och det kostar inget att åka på Kungsträdgårdens isbana med egna skridskor. Staden har dessutom gratis lovaktiviteter via Ung i Stockholm.",
    },
    "goteborg": {
        "namn": "Göteborg", "lan": "vastra-gotaland",
        "scope": "Det gäller grundskolorna i Göteborgs stad; flera kranskommuner, bland andra Kungsbacka, har sportlov samma vecka. Kolla din skolas läsårstider.",
        "intro": "Göteborg har ovanligt många museer med fri entré för barn och unga, och en djurpark som är gratis året runt.",
        "tips": [
            ("Universeum", "https://www.universeum.se/", "Science center med akvarier, djur och experiment.", "Entré, gratis under 3 år"),
            ("Sjöfartsmuseet Akvariet", "https://www.sjofartsmuseetakvariet.se/", "Havet och sjöfarten, med stort akvarium.", "Gratis under 20 år"),
            ("Världskulturmuseet", "https://www.varldskulturmuseet.se/", "Utställningar om världens kulturer, vid Korsvägen.", "Gratis under 19 år"),
            ("Göteborgs Naturhistoriska museum", "https://www.gnm.se/", "Naturmuseum i Slottsskogen. Barn under 12 år ska ha en vuxen med sig.", "Gratis under 20 år"),
            ("Slottsskogens djurpark", "https://goteborg.se/wps/portal/enhetssida/slottsskogen/in-english/zoo", "Älgar, sälar och pingviner, öppet året runt.", "Gratis"),
            ("Stadsbiblioteket", "https://goteborg.se/stadsbiblioteket", "Stor barnavdelning vid Götaplatsen.", "Gratis"),
            ("Göteborgs stadsmuseum", "https://goteborgsstadsmuseum.se/", "Göteborgs historia, i Ostindiska huset.", "Entré"),
            ("Liseberg Oceana Vattenvärld", "https://www.liseberg.se/oceana/", "Nytt badland vid Liseberg med barnzoner, öppnar i början av 2027.", "Entré"),
        ],
        "lov": 'Göteborgs stad samlar lovaktiviteter i kalendern på <a href="https://goteborg.se/sportlov" rel="noopener">goteborg.se/sportlov</a>. Där finns bland annat bibliotekens sportlovsprogram, och fler aktiviteter läggs upp närmare lovet.',
        "faq_what": "Universeum, Sjöfartsmuseet Akvariet, Naturhistoriska museet och djurparken i Slottsskogen är klassikerna, och från 2027 finns Lisebergs badland Oceana.",
        "faq_free": "Ja. Sjöfartsmuseet Akvariet, Världskulturmuseet och Naturhistoriska museet har fri entré för barn och unga, djurparken i Slottsskogen och Stadsbiblioteket är gratis, och staden listar gratis lovaktiviteter på goteborg.se/sportlov.",
    },
    "malmo": {
        "namn": "Malmö", "lan": "skane",
        "scope": "Det gäller grundskolorna i Malmö stad och de flesta kommuner i Skåne, men kolla din skolas läsårstider.",
        "intro": "I Malmö är museerna gratis för barn, och kommunen lägger extra många gratis aktiviteter på sportlovet.",
        "tips": [
            ("Teknikens och sjöfartens hus", "https://malmo.se/Uppleva-och-gora/Konst-och-museer/Malmo-museum/Besok-Malmo-museum/Oppettider-och-entreavgifter.html", "Ubåt, lekrum och experiment. Öppet även måndagar på skollov.", "Gratis 0–19 år"),
            ("Malmöhus slott och Akvariet", "https://malmo.se/Uppleva-och-gora/Konst-och-museer/Malmo-museum/Besok-Malmo-museum/Oppettider-och-entreavgifter.html", "Slottet, stadens historia och ett akvarium.", "Gratis 0–19 år"),
            ("Stadsbiblioteket: Kanini och Balagan", "https://malmo.se/Uppleva-och-gora/Biblioteken/Vara-bibliotek/Stadsbiblioteket/Kanini-barn-0-8-ar/Program-for-barn-0-8-ar.html", "Sagostunder och skaparverkstäder för 0–8 år, eget rum för 9–13 år.", "Gratis"),
            ("Moderna Museet Malmö", "https://www.modernamuseet.se/malmo/", "Konst med familjeverkstäder.", "Gratis till 25 år"),
            ("Malmö Konsthall", "https://malmokonsthall.se/", "Konsthall med skaparverkstaden Verkstan, ofta med pedagog på lov.", "Gratis"),
            ("Hylliebadet", "https://malmo.se/Uppleva-och-gora/Bada-och-simma/Hylliebadet/Familjebad--vattenlek/Barn--och-familjebad.html", "Familjebadet Bubblan med rutschbanor, hinderbana på lov.", "Entré"),
            ("Kirsebergs och Limhamns ishall", "https://malmo.se/Uppleva-och-gora/Idrott-och-traning/Skridskoakning.html", "Allmänhetens åkning, egna skridskor behövs.", "Gratis"),
            ("Fritidsbanken", "https://malmo.se/Uppleva-och-gora/For-familjer-barn-och-unga/Fritidsbanken.html", "Låna skridskor och annan utrustning i två veckor.", "Gratis"),
        ],
        "lov": 'Malmö stad samlar gratis aktiviteter för 6–25 år på <a href="https://malmo.se/kulimalmo" rel="noopener">Kul i Malmö</a>, och lägger extra många på februarilovet. Programmet publiceras några veckor före lovet.',
        "faq_what": "Teknikens och sjöfartens hus med ubåten, Malmöhus slott med akvariet, Stadsbibliotekets barnavdelning, Hylliebadet och skridskor i ishallarna.",
        "faq_free": "Ja, mycket. Malmö museer är gratis för alla till och med 19 år, Moderna Museet Malmö och Malmö Konsthall är gratis, ishallarna har gratis allmänhetens åkning och skridskor kan lånas på Fritidsbanken. Kul i Malmö listar fler gratis lovaktiviteter.",
    },
}
