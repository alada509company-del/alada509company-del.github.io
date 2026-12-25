"""Construit le site (anglais à la racine, français dans fr/). Lancer : python3 build.py"""
import json, html, pathlib
R = pathlib.Path(__file__).parent
V = json.loads((R/'data/videos.json').read_text())
E = html.escape
BASE = 'https://alada509company-del.github.io/curious-wolf/'
YT = 'https://www.youtube.com/@CuriousWolfyt'
yt = lambda i, t=0: f'https://www.youtube.com/watch?v={i}' + (f'&t={t}s' if t else '')
MO = dict(en='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(),
          fr='janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.'.split())

LANGS = [('Curious Wolf','English','UCmwljm4AmHhMEzi4oAxhyNQ','en'),('Loup Curieux','Français','UCi7HEnN-fhc_IqbNIKCbYJQ','fr'),
 ('Lobo Curioso','Español','UCg_W9X5YBpNRmt35kIXb__A','es'),('Lobo Curioso','Português','UCZZ6wF3c-OblIG6k8B8a2vQ','pt'),
 ('Lupo Curioso','Italiano','UCYBqBBgIAVIuKzGvjxnwS8A','it'),('Neugieriger Wolf','Deutsch','UCej6G0V_PyxYcFM20-4no4Q','de'),
 ('Nieuwsgierige Wolf','Nederlands','UCmh2wy3OswN3e7u0TgHL9sA','nl'),('Ciekawy Wilk','Polski','UC68w-KKP_pXjPu031tApKTw','pl'),
 ('Meraklı Kurt','Türkçe','UCxbtSUjP9SQAxxwUfIGMF1Q','tr'),('Любопытный волк','Русский','UCNQ97aixRKQUsH57cbm285w','ru'),
 ('الذئب الفضولي','العربية','UCMztM6NRWEmQ4mWuHus8XVQ','ar'),('好奇心旺盛なオオカミ','日本語','UCpKZggTf7BnLTbVifQ1kDxQ','ja'),
 ('호기심 많은 늑대','한국어','UC5OSvFEskFcflJew0uRVmKA','ko'),('Sói Tò Mò','Tiếng Việt','UCl4e7235rF26ktO7bDFJo9w','vi')]

CC = 'https://creativecommons.org/licenses/'; W = 'https://commons.wikimedia.org/wiki/File:'
PH = [('Llullaillaco','Dick Culbert','CC BY 2.0',CC+'by/2.0','Llullaillaco_del_este_(26535509125).jpg'),
 ('Ötzi axe replica','Bullenwächter','CC BY 3.0',CC+'by/3.0','ReconstructedOetziAxe.jpg'),
 ('Richat','Clemens Schmillen','CC BY-SA 4.0',CC+'by-sa/4.0','RichatStructure.jpg'),
 ('Pectinatella magnifica','Jomegat','CC BY-SA 3.0',CC+'by-sa/3.0','Pectinatella_magnifica_8568.jpg'),
 ('Pompeii','Gary Todd','Public domain','','Pompeii_Ruins_&_Mt._Vesuvius_(48442337717).jpg'),
 ('Saqqara','Charles J. Sharp','CC BY-SA 3.0',CC+'by-sa/3.0','Saqqara_pyramid_ver_2.jpg'),
 ('Naica','Alexander Van Driessche','CC BY 3.0',CC+'by/3.0','Cristales_cueva_de_Naica.JPG'),
 ('Veryovkina','Petr Lyubimov','CC BY-SA 4.0',CC+'by-sa/4.0','Veryovkina_cave._Babatunda_pit.jpg'),
 ('Lake Vostok','NASA Goddard Space Flight Center','Public domain','','Lake_Vostok_Sat_Photo_color.jpg')]

T = dict(
en=dict(
 home='Curious Wolf: strange but true', desc='Curious Wolf tells true stories about the strangest places and finds on Earth, from a frozen summit in the Andes to a lake sealed under Antarctic ice.',
 vid='Videos', jour='Journal', how='How we work', other='Français', skip='Skip to content',
 intro='True stories about the strangest places on Earth. Start at the top of a volcano and keep going down.', sub='Watch on YouTube', gauge='Altitude', stops='Stops',
 S=[('6,723 m','Three children sleep at the top of a volcano','In 1999, archaeologists dug into a stone platform near the summit of Llullaillaco, between Argentina and Chile. They found three Inca children, frozen for 500 years and almost untouched by time.','Watch the documentary, 1 h','The Llullaillaco volcano'),
  ('3,210 m','A murder victim waits 5,300 years for an X-ray','Two hikers thought they had found a lost climber. Ötzi carried a copper axe like this one, and a flint arrowhead in his shoulder that nobody noticed for ten years.','Watch Ötzi’s story, 16 min','Replica of Ötzi’s copper axe'),
  ('400 m','You could cross the Eye of the Sahara and never see it','From orbit it is a perfect bullseye about 40 km wide. From the ground it looks like this. It is not an impact crater: it is a dome of rock that erosion sliced flat.','Watch this part of the desert video','The Richat Structure seen from the ground'),
  ('The surface','The blob in the river is an animal. Thousands, in fact.','It feels like jelly and looks like a brain. Pectinatella magnifica is a colony of tiny filter feeders, each one smaller than a grain of rice.','See it at number one','Hands holding a colony of Pectinatella magnifica'),
  ('−6 m','Pompeii was buried, then misread','Ash and pumice covered the city up to six metres deep. For generations we told stories about its victims. In 2024, their DNA contradicted several of them.','Watch the documentary, 20 min','A wall in Pompeii with Vesuvius behind it'),
  ('−11 m','Fifty-nine coffins, still sealed','In 2020, near the oldest pyramid in Egypt, archaeologists went down shafts in the sand and found painted coffins stacked in the dark. Nobody had opened them for 2,500 years.','Watch the documentary, 19 min','The step pyramid of Djoser at Saqqara'),
  ('−300 m','The most beautiful room that can kill you','Look for the person. In the Naica mine, gypsum crystals grew as long as a bus, in air at 58 °C and close to 100% humidity. Without a cooling suit, you have minutes.','Watch the Naica chapter','Giant gypsum crystals in the Naica mine, with a person for scale'),
  ('−2,209 m','The bottom of the deepest known cave','Veryovkina, in the Caucasus, takes days to descend. In 2018 a team camped near the bottom had to climb for their lives as floodwater rose behind them.','Watch the Veryovkina chapter','A caver on a rope in a huge shaft of Veryovkina Cave'),
  ('−3,769 m','A lake that has not seen the sky for millions of years','That smooth shape is Lake Vostok, seen by radar from space. Drillers reached its water in 2012, through almost four kilometres of Antarctic ice.','Watch the Lake Vostok chapter','Radar satellite image of the ice above Lake Vostok')],
 latest='Latest videos', all='All videos on YouTube', jh='From the journal',
 lh='One pack, fourteen languages', lp='The same stories, retold for each audience on its own channel. English is the original version.',
 wh='How a video gets made', wp=['We start with a question and look for published research before writing a word. If scientists disagree, we say so.','Each script is written from scratch. Films use maps, archive images and short excerpts from other creators, credited on screen.'], wl='Read the full method',
 cred='Photo credits', cl='Photos cropped and resized. All come from Wikimedia Commons.', pd='Public domain', foot='Curious Wolf is an independent channel. To reach us, leave a comment under any video.',
 src='Sources', watch='Watch the video', more='More from the journal'),
fr=dict(
 home='Curious Wolf : étrange mais vrai', desc='Curious Wolf raconte des histoires vraies sur les lieux et les trouvailles les plus étranges de la planète, d’un sommet gelé des Andes à un lac scellé sous la glace de l’Antarctique.',
 vid='Vidéos', jour='Journal', how='Notre méthode', other='English', skip='Aller au contenu',
 intro='Des histoires vraies sur les lieux les plus étranges de la planète. Partez du sommet d’un volcan, puis descendez.', sub='Voir la chaîne YouTube', gauge='Altitude', stops='Étapes',
 S=[('6 723 m','Trois enfants dorment au sommet d’un volcan','En 1999, des archéologues creusent une plateforme de pierre près du sommet du Llullaillaco, entre l’Argentine et le Chili. Ils y trouvent trois enfants incas, gelés depuis 500 ans et presque intacts.','Voir le documentaire, 1 h','Le volcan Llullaillaco'),
  ('3 210 m','Un homme assassiné attend sa radio pendant 5 300 ans','Deux randonneurs croient avoir trouvé un alpiniste perdu. Ötzi portait une hache de cuivre comme celle-ci et, dans l’épaule, une pointe de flèche que personne n’a remarquée pendant dix ans.','Voir l’histoire d’Ötzi, 16 min','Réplique de la hache en cuivre d’Ötzi'),
  ('400 m','On peut traverser l’Œil du Sahara sans le voir','Depuis l’espace, c’est une cible parfaite d’environ 40 km de large. Depuis le sol, voilà ce qu’on voit. Ce n’est pas un cratère de météorite, mais un dôme de roche que l’érosion a tranché.','Voir ce passage de la vidéo sur le désert','La structure de Richat vue du sol'),
  ('La surface','Cette masse dans la rivière est un animal. Des milliers, même.','Au toucher, de la gelée. À l’œil, un cerveau. Pectinatella magnifica est une colonie de minuscules animaux filtreurs, chacun plus petit qu’un grain de riz.','La voir au numéro un','Des mains tiennent une colonie de Pectinatella magnifica'),
  ('−6 m','Pompéi a été ensevelie, puis mal comprise','La cendre et la ponce ont recouvert la ville sur parfois six mètres. Pendant des générations, on a raconté la vie de ses victimes. En 2024, leur ADN a contredit plusieurs de ces récits.','Voir le documentaire, 20 min','Un mur de Pompéi, avec le Vésuve derrière'),
  ('−11 m','Cinquante-neuf cercueils encore scellés','En 2020, près de la plus vieille pyramide d’Égypte, des archéologues descendent dans des puits creusés sous le sable. Des cercueils peints y sont empilés dans le noir. Personne ne les avait ouverts depuis 2 500 ans.','Voir le documentaire, 19 min','La pyramide à degrés de Djéser, à Saqqarah'),
  ('−300 m','La plus belle salle qui puisse vous tuer','Cherchez la personne. Dans la mine de Naica, des cristaux de gypse longs comme un bus ont poussé dans un air à 58 °C, presque saturé d’humidité. Sans combinaison refroidie, on y tient quelques minutes.','Voir le chapitre sur Naica','Cristaux de gypse géants de la mine de Naica, avec une personne pour l’échelle'),
  ('−2 209 m','Le fond de la grotte la plus profonde connue','Il faut des jours pour descendre Veryovkina, dans le Caucase. En 2018, une équipe installée près du fond a dû remonter en urgence, l’eau à ses trousses.','Voir le chapitre sur Veryovkina','Un spéléologue sur corde dans un immense puits de Veryovkina'),
  ('−3 769 m','Un lac qui n’a pas vu le ciel depuis des millions d’années','Cette forme lisse, c’est le lac Vostok, vu par radar depuis l’espace. Des foreurs ont atteint son eau en 2012, à travers près de quatre kilomètres de glace antarctique.','Voir le chapitre sur le lac Vostok','Image satellite radar de la glace au-dessus du lac Vostok')],
 latest='Dernières vidéos', all='Toutes les vidéos sur YouTube', jh='Dans le journal',
 lh='Une meute, quatorze langues', lp='Les mêmes histoires, adaptées pour chaque public sur sa propre chaîne. La version originale est en anglais.',
 wh='Comment naît une vidéo', wp=['Nous partons d’une question et cherchons les études publiées avant d’écrire un mot. Quand les scientifiques ne sont pas d’accord, nous le disons.','Chaque script est écrit pour l’occasion. Les films utilisent des cartes, des images d’archives et de courts extraits d’autres créateurs, crédités à l’écran.'], wl='Lire toute la méthode',
 cred='Crédits photo', cl='Photos recadrées et redimensionnées. Toutes viennent de Wikimedia Commons.', pd='Domaine public', foot='Curious Wolf est une chaîne indépendante. Pour nous joindre, laissez un commentaire sous une vidéo.',
 src='Sources', watch='Voir la vidéo', more='À lire aussi'))

# étapes : id, image, classe, altitude en mètres, vidéo, seconde
ST = [('summit','','first',6723,'448ehU4YamE',0),('otzi','axe','otzi',3210,'mexy21AJCuo',0),('sahara','richat','richat fill',400,'OJKKEqnegSA',770),
 ('river','blob','blob',0,'f3Yx1VNbktQ',645),('pompeii','pompeii','pomp',-6,'oz6UeSkdEPU',0),('saqqara','saqqara','saq',-11,'pe-2SqsVTuc',0),
 ('naica','naica','naica fill',-300,'DHvMsG4Gcu8',188),('veryovkina','veryovkina','very fill',-2209,'DHvMsG4Gcu8',314),('vostok','vostok','vostok',-3769,'NdaMZjWmaTE',970)]

ARTS = [
 dict(slug='river-blob', img='blob', cls='riv', v='f3Yx1VNbktQ', t=645,
  src=[('USGS Nonindigenous Aquatic Species: Pectinatella magnifica','https://nas.er.usgs.gov/queries/FactSheet.aspx?SpeciesID=277'),('Missouri Department of Conservation: Bryozoans','https://mdc.mo.gov/discover-nature/field-guide/bryozoans-moss-animals')],
  en=('What the river blob really is','We titled the video “no one can explain it”. Biologists can. Here is the answer, without the suspense.',
   '''<p>Every summer, someone pulls a slimy, football-sized lump out of a lake and posts the picture. Alien egg? Dinosaur brain? The guesses are better than the usual horror film.</p>
<p>The real name is <em>Pectinatella magnifica</em>, the magnificent bryozoan. Bryozoans are small aquatic animals, and this species has a habit of building together.</p>
<h2>One lump, thousands of animals</h2>
<p>The patterns on the surface are groups of individuals called zooids. Each has its own tiny crown of tentacles, and uses it to catch algae and other particles drifting past. The jelly underneath is something they make themselves. It is almost entirely water, which explains why a colony lifted into the air sags and starts to smell.</p>
<h2>How it travels</h2>
<p>When the water cools, the colony dies. It leaves behind hard little discs called statoblasts, edged with hooks. They survive the cold, cling to feathers and boats, and start new colonies in spring. The species comes from eastern North America and now lives in parts of Europe and Asia too.</p>
<h2>Should you worry?</h2>
<p>No. It does not sting, and it is not a sign that the water is poisoned. Large colonies can block pipes and grates, which is mostly a problem for the people who look after them. If you find one, take a photo and leave it in the water.</p>'''),
  fr=('Ce qu’est vraiment la masse de la rivière','Notre titre disait « personne ne peut l’expliquer ». Les biologistes, si. Voici la réponse, sans suspense.',
   '''<p>Chaque été, quelqu’un sort d’un lac une boule visqueuse grosse comme un ballon et publie la photo. Œuf d’extraterrestre ? Cerveau de dinosaure ? Les hypothèses valent bien un film d’horreur.</p>
<p>Son vrai nom est <em>Pectinatella magnifica</em>, la pectinatelle. C’est un bryozoaire, un petit animal aquatique, et cette espèce aime construire à plusieurs.</p>
<h2>Une boule, des milliers d’animaux</h2>
<p>Les motifs de la surface sont des groupes d’individus appelés zoïdes. Chacun possède sa minuscule couronne de tentacules, avec laquelle il attrape les algues et les particules qui passent. La gelée, en dessous, est fabriquée par la colonie. C’est presque uniquement de l’eau : voilà pourquoi une colonie sortie du lac s’affaisse et se met à sentir mauvais.</p>
<h2>Comment elle voyage</h2>
<p>Quand l’eau refroidit, la colonie meurt. Elle laisse de petits disques durs bordés de crochets, les statoblastes. Ils résistent au froid, s’accrochent aux plumes et aux bateaux, puis donnent de nouvelles colonies au printemps. L’espèce vient de l’est de l’Amérique du Nord et vit aujourd’hui aussi dans certaines régions d’Europe et d’Asie.</p>
<h2>Faut-il s’inquiéter ?</h2>
<p>Non. Elle ne pique pas et n’indique pas une eau empoisonnée. Les grosses colonies peuvent boucher des tuyaux et des grilles, ce qui embête surtout ceux qui les entretiennent. Si vous en trouvez une, prenez une photo et laissez-la dans l’eau.</p>''')),
 dict(slug='otzi-new-face', img='axe', cls='axe', v='mexy21AJCuo', t=0,
  src=[('Wang et al., Cell Genomics (2023), genome','https://doi.org/10.1016/j.xgen.2023.100377'),('Maixner et al., Current Biology (2018), last meal','https://doi.org/10.1016/j.cub.2018.05.067'),('Artioli et al., PLOS ONE (2017), copper','https://doi.org/10.1371/journal.pone.0179263')],
  en=('Ötzi did not look like his portrait','The bearded, long-haired Iceman is famous. His genome describes someone else.',
   '''<p>Most of us picture Ötzi the same way: weathered pale skin, tangled hair, a thick beard. That face comes from a museum reconstruction, and it was a careful piece of work for its time.</p>
<p>Then, in 2023, a team published a much more complete reading of his genome. It pointed to skin darker than that of today’s southern Europeans, and to a strong likelihood of baldness. The dark tone of the mummy, long blamed on the ice, may be closer to the living man than we thought.</p>
<h2>A family from far away</h2>
<p>The same study found that more than 90% of his ancestry came from early farmers whose roots lay in Anatolia, in present-day Turkey. That is unusually high for a European of his time, and suggests that his community in the Alps was fairly isolated.</p>
<h2>But well connected</h2>
<p>Isolated did not mean cut off. The copper in his axe did not come from the nearby mountains. Its chemistry matches ore from southern Tuscany, hundreds of kilometres to the south.</p>
<h2>And well fed</h2>
<p>His stomach still held dried ibex and red deer, einkorn wheat, a lot of fat and traces of bracken, a toxic fern. Shortly after that meal, an arrow hit him from behind. Who shot it, and why, is still an open question.</p>'''),
  fr=('Ötzi ne ressemblait pas à son portrait','L’homme des glaces barbu et chevelu est célèbre. Son génome décrit quelqu’un d’autre.',
   '''<p>Nous imaginons presque tous Ötzi de la même façon : peau claire et burinée, cheveux emmêlés, barbe épaisse. Ce visage vient d’une reconstitution de musée, un travail soigné pour son époque.</p>
<p>Puis, en 2023, une équipe a publié une lecture bien plus complète de son génome. Elle indique une peau plus foncée que celle des Européens du Sud actuels, et une forte probabilité de calvitie. La teinte sombre de la momie, longtemps attribuée à la glace, serait plus proche de l’homme vivant qu’on ne le pensait.</p>
<h2>Une famille venue de loin</h2>
<p>La même étude montre que plus de 90 % de ses ancêtres étaient des premiers agriculteurs originaires d’Anatolie, dans la Turquie actuelle. C’est beaucoup pour un Européen de son temps, et cela suggère que sa communauté alpine était assez isolée.</p>
<h2>Mais bien reliée</h2>
<p>Isolée ne veut pas dire coupée du monde. Le cuivre de sa hache ne vient pas des montagnes voisines. Sa chimie correspond à un minerai du sud de la Toscane, à des centaines de kilomètres.</p>
<h2>Et bien nourrie</h2>
<p>Son estomac contenait encore du bouquetin et du cerf séchés, du blé engrain, beaucoup de gras et des traces de fougère aigle, une plante toxique. Peu après ce repas, une flèche l’a touché dans le dos. Qui l’a tirée, et pourquoi ? La question reste ouverte.</p>''')),
 dict(slug='pompeii-dna', img='pompeii', cls='ash', v='oz6UeSkdEPU', t=507,
  src=[('Pellecchia et al., Current Biology (2024)','https://doi.org/10.1016/j.cub.2024.10.007')],
  en=('The mother of Pompeii was a man','Four people sheltered under a staircase. We turned them into a family.',
   '''<p>In a house in Pompeii, an adult wearing a heavy golden bracelet died with a child close by. Once their bodies were cast in plaster, the story seemed to write itself: a mother and her son, together to the end.</p>
<p>In 2024, geneticists published DNA recovered from bone fragments still inside several casts. The adult with the bracelet was a man. He was not related to the child.</p>
<h2>The embrace</h2>
<p>Another famous pair, locked in each other’s arms, was often described as two sisters, or as a mother and daughter. The DNA showed that at least one of them was male. Who they were to each other, the genes cannot say.</p>
<h2>A port city</h2>
<p>The study also found that the people tested descended largely from recent immigrants from the eastern Mediterranean. Pompeii was part of a very mobile empire.</p>
<h2>What this does not prove</h2>
<p>Only a handful of people gave usable DNA, so this is not a portrait of the whole city. And two people who were not related could still have loved each other. The lesson is a more modest one: a pose is not a biography.</p>'''),
  fr=('La mère de Pompéi était un homme','Quatre personnes s’étaient abritées sous un escalier. Nous en avons fait une famille.',
   '''<p>Dans une maison de Pompéi, un adulte portant un lourd bracelet d’or est mort près d’un enfant. Une fois leurs corps moulés dans le plâtre, l’histoire semblait s’écrire toute seule : une mère et son fils, ensemble jusqu’au bout.</p>
<p>En 2024, des généticiens ont publié l’ADN tiré de fragments d’os encore présents dans plusieurs moulages. L’adulte au bracelet était un homme. Il n’avait aucun lien de parenté avec l’enfant.</p>
<h2>L’étreinte</h2>
<p>Un autre couple célèbre, enlacé, était souvent décrit comme deux sœurs, ou une mère et sa fille. L’ADN montre qu’au moins l’un des deux était un homme. Ce qu’ils étaient l’un pour l’autre, les gènes ne le disent pas.</p>
<h2>Une ville ouverte sur la mer</h2>
<p>L’étude indique aussi que les personnes testées descendaient en grande partie d’immigrés récents venus de l’est de la Méditerranée. Pompéi appartenait à un empire où l’on bougeait beaucoup.</p>
<h2>Ce que cela ne prouve pas</h2>
<p>Seules quelques personnes ont livré un ADN exploitable : ce n’est donc pas le portrait de toute la ville. Et deux personnes sans lien de parenté ont très bien pu s’aimer. La leçon est plus modeste : une pose n’est pas une biographie.</p>'''))]

ABOUT = dict(
 en=('How we work','Curious Wolf tells true stories about places, finds and phenomena that sound made up. This is how we go about it.',
 '''<h2>Research first</h2><p>A subject only becomes a video once there is something solid to read: a published study, an excavation report, a museum or agency page. Research sources go in the video description. If one is missing, or if we got something wrong, tell us in the comments.</p>
<h2>Known, or still debated</h2><p>Mysteries are more interesting with their evidence attached. We separate what has been established from what is still being argued about, and when a legend has an ordinary explanation, we give it.</p>
<h2>Script and picture</h2><p>We write a new script for every video. The pictures combine maps, diagrams, museum and archive photographs, and short excerpts from other creators used for commentary. Each excerpt is credited on screen.</p>
<h2>Where we use AI</h2><p>Narration and translation rely on AI tools, and so do some illustrations, including thumbnails. An illustration sets a mood. It is not a photograph and never counts as evidence. The photographs on this website are real, and their authors are listed at the bottom of each page.</p>
<h2>Fourteen languages</h2><p>English comes first. The stories are then adapted for thirteen other channels, so that people can hear them in the language they think in.</p>'''),
 fr=('Notre méthode','Curious Wolf raconte des histoires vraies sur des lieux, des trouvailles et des phénomènes qui semblent inventés. Voici comment nous travaillons.',
 '''<h2>La recherche d’abord</h2><p>Un sujet ne devient une vidéo que s’il existe du solide à lire : une étude publiée, un rapport de fouilles, la page d’un musée ou d’une agence. Les sources vont dans la description de la vidéo. S’il en manque une, ou si nous nous sommes trompés, dites-le-nous en commentaire.</p>
<h2>Établi, ou encore débattu</h2><p>Un mystère est plus intéressant avec ses preuves. Nous séparons ce qui est établi de ce qui se discute encore, et quand une légende a une explication ordinaire, nous la donnons.</p>
<h2>Le texte et l’image</h2><p>Nous écrivons un nouveau script pour chaque vidéo. Les images mêlent cartes, schémas, photographies de musées et d’archives, et de courts extraits d’autres créateurs utilisés pour le commentaire. Chaque extrait est crédité à l’écran.</p>
<h2>Où nous utilisons l’IA</h2><p>La narration et la traduction s’appuient sur des outils d’IA, tout comme certaines illustrations, dont les miniatures. Une illustration donne une ambiance. Ce n’est pas une photographie et elle ne sert jamais de preuve. Les photographies de ce site sont réelles, et leurs auteurs sont cités en bas de chaque page.</p>
<h2>Quatorze langues</h2><p>L’anglais vient en premier. Les histoires sont ensuite adaptées pour treize autres chaînes, afin que chacun les entende dans la langue où il pense.</p>'''))

def page(l, name, title, desc, body, cls='', js=''):
    t = T[l]; up = '../' if l == 'fr' else ''; o = f'../{name}' if l == 'fr' else f'fr/{name}'
    ph = ''.join(f'<p>{E(a)}: <a href="{E(W+f)}">{E(b)}</a>, ' + (f'<a href="{u}">{c}</a>' if u else t['pd']) + '</p>' for a,b,c,u,f in PH)
    alt = f'<a class="h" href="index.html#videos">{t["vid"]}</a><a class="h" href="index.html#journal">{t["jour"]}</a><a href="about.html">{t["how"]}</a><a href="{o}" hreflang="{"en" if l=="fr" else "fr"}">{t["other"]}</a>'
    brand = 'Curious Wolf' if cls else ''
    out = f'''<!DOCTYPE html>
<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="Website of the YouTube channel Curious Wolf: a scroll-driven descent through real places by altitude, latest videos, a journal of short science articles and links to its fourteen language channels. Full-bleed photographs and poster lettering.">
<meta name="description" content="{E(desc)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image"><meta property="og:image" content="{BASE}img/share.jpg">
<link rel="icon" href="{up}img/icon.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Hanken+Grotesk:wght@400;500;600;700&display=swap"><link rel="stylesheet" href="{up}style.css"></head>
<body class="{cls}"><a class="skip" href="#main">{t["skip"]}</a>
<header><a href="index.html" aria-label="Curious Wolf"><img src="{up}img/wolf.webp" alt="" width="46" height="46">{brand}</a>{alt}</header>
<main id="main">{body}</main>
<footer><div class="in"><p>{t["foot"]}</p><nav><a href="{YT}">YouTube</a><a href="about.html">{t["how"]}</a><a href="{o}">{t["other"]}</a></nav>
<details><summary>{t["cred"]}</summary>{ph}<p>{t["cl"]}</p></details></div></footer>{js}</body></html>'''
    p = R/('fr' if l == 'fr' else '.')/name; p.parent.mkdir(exist_ok=True); p.write_text(out)

def date(d, l):
    y, m, j = d.split('-'); return f'{int(j)} {MO[l][int(m)-1]} {y}'

for l, t in T.items():
    up = '../' if l == 'fr' else ''
    s = ''
    for (i, im, c, m, v, sec), (a, h, p, w, al) in zip(ST, t['S']):
        pic = f'<img src="{up}img/{im}.webp" alt="{E(al)}" loading="lazy">' if im else ''
        inner = f'<span class="alt">{a}</span><h2>{h}</h2><p>{p}</p><a href="{E(yt(v,sec))}">{w}</a>'
        if i == 'summit': inner = f'<div><span class="alt">{a}</span><h2>{h}</h2></div><div><p>{p}</p><a href="{yt(v)}">{w}</a></div>'
        block = f'<div class="t">{inner}</div>'
        s += f'<section class="stop {c}" id="{i}" data-m="{m}">' + (block+pic if i == 'vostok' else pic+block) + '</section>'
    vids = ''.join(f'<li><a href="{yt(v["id"])}"><span>{date(v["date"],l)}</span><b>{E(v["title"])}</b><span>{v.get("len","")}</span></a></li>' for v in V[:10])
    card = lambda a: f'<a href="{a["slug"]}.html"><i><img class="{"ax" if a["img"]=="axe" else ""}" src="{up}img/{a["img"]}.webp" alt="" loading="lazy"></i><h3>{a[l][0]}</h3><p>{a[l][1]}</p></a>'
    chan = ''.join(f'<li><a href="https://www.youtube.com/channel/{i}"><bdi lang="{c}">{n}</bdi><small lang="{c}">{g}</small></a></li>' for n,g,i,c in LANGS)
    dots = ''.join(f'<a href="#{x[0]}" aria-label="{y[0]}"></a>' for x,y in zip(ST,t['S']))
    body = f'''<div class="top" data-m="6723"><h1>Curious Wolf</h1><img src="{up}img/summit.webp" alt="{t["S"][0][4]}"><div class="intro"><p>{t["intro"]}</p><a class="btn" href="{YT}">{t["sub"]}</a></div></div>{s}
<section class="band vids" id="videos"><div class="in"><div class="head"><h2>{t["latest"]}</h2><a href="{YT}/videos">{t["all"]}</a></div><ol>{vids}</ol></div></section>
<section class="band jour" id="journal"><div class="in"><div class="head"><h2>{t["jh"]}</h2></div><div class="arts">{"".join(map(card,ARTS))}</div></div></section>
<section class="band lang" id="languages"><div class="in"><div class="head"><h2>{t["lh"]}</h2></div><ul>{chan}</ul><p>{t["lp"]}</p></div></section>
<section class="band wolf"><img src="{up}img/wolf.webp" alt="" loading="lazy"><div><h2>{t["wh"]}</h2>{"".join(f"<p>{p}</p>" for p in t["wp"])}<a class="btn" href="about.html">{t["wl"]}</a></div></section>
<div class="gauge" id="gauge"><output aria-hidden="true">{t["S"][0][0]}</output><nav aria-label="{t["stops"]}">{dots}</nav></div>'''
    page(l, 'index.html', t['home'], t['desc'], body, js=f'<script src="{up}gauge.js"></script>')
    for a in ARTS:
        h, d, tx = a[l]
        rest = ''.join(f'<li><a href="{b["slug"]}.html">{b[l][0]}</a></li>' for b in ARTS if b is not a)
        src = ''.join(f'<li><a href="{E(u)}">{E(n)}</a></li>' for n,u in a['src'])
        page(l, a['slug']+'.html', h, d, f'<article><div class="lead {a["cls"]}"><div><h1>{h}</h1><p>{d}</p></div><img src="{up}img/{a["img"]}.webp" alt=""></div><div class="txt">{tx}<a class="btn" href="{E(yt(a["v"],a["t"]))}">{t["watch"]}</a><h2>{t["src"]}</h2><ul>{src}</ul><h2>{t["more"]}</h2><ul>{rest}</ul></div></article>', 'page')
    h, d, tx = ABOUT[l]
    page(l, 'about.html', h, d, f'<article><div class="lead blk"><div><h1>{h}</h1><p>{d}</p></div><img src="{up}img/wolf.webp" alt=""></div><div class="txt">{tx}<a class="btn" href="{YT}">{t["sub"]}</a></div></article>', 'page')
print('Site construit')
