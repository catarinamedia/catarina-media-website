#!/usr/bin/env python3
"""Render the blog from POSTS below.

Plain HTML out, no build tools, no dependencies - GitHub Pages serves it as-is.
Each post gets its own directory so the URL is /blog/<slug>/ rather than a .html
file, which reads better and is what search engines index.

    python3 assets/build_blog.py
"""
import os, re, html

BANNER = '<!-- GENERATED FILE - DO NOT EDIT.\n     Built from assets/source.html by ./build.sh.\n     Anything written here is deleted the next time the build runs.\n     Edit assets/source.html or assets/site.css, then run ./build.sh. -->\n'

SITE = "https://catarina.media"


# Blog chrome, per language. The main site's strings live in assets/i18n_pt.py;
# these are the handful the blog needs, kept here so the blog builds on its own.
NAV = {
    "en": {"tag": "Creative Direction &amp; Post-Production", "essays": "Video essays on YouTube →", "home": "Home", "portfolio": "Portfolio",
           "services": "Services", "about": "About", "agencies": "For Agencies",
           "blog": "Blog", "contact": "Contact", "cta": "Start a project",
           "rights": "All rights reserved", "back": "All posts",
           "index_title": "Blog", "index_lede": "Notes on editing, post-production, and working with video."},
    "pt": {"tag": "Direção Criativa &amp; Pós-Produção", "essays": "Ensaios em vídeo no YouTube →", "home": "Início", "portfolio": "Portfólio",
           "services": "Serviços", "about": "Sobre", "agencies": "Para Agências",
           "blog": "Blog", "contact": "Contacto", "cta": "Começar um projeto",
           "rights": "Todos os direitos reservados", "back": "Todos os artigos",
           "index_title": "Blog", "index_lede": "Notas sobre edição, pós-produção e trabalhar com vídeo."},
    "es": {"tag": "Dirección Creativa &amp; Posproducción", "essays": "Ensayos en vídeo en YouTube →", "home": "Inicio", "portfolio": "Portafolio",
           "services": "Servicios", "about": "Sobre mí", "agencies": "Para Agencias",
           "blog": "Blog", "contact": "Contacto", "cta": "Empezar un proyecto",
           "rights": "Todos los derechos reservados", "back": "Todos los artículos",
           "index_title": "Blog", "index_lede": "Notas sobre montaje, postproducción y trabajar con vídeo."}
}

POSTS = [
    {
        "slug": "making-the-history-of-the-business-card",
        "image": "nfc-history",
        "image_alt": "A paper collage page from the video: red Chinese visiting cards, a lantern, a gate and a blue and white vase under the label 1400s China",
        "title": "Making The History of the Business Card for NFC.cool",
        "excerpt": "Ten minutes, six centuries, one paper collage. How I made an animated explainer for "
                   "NFC.cool, from the first brief to the final render, and the six shorts cut from it.",
        "body": '\n<p class="lede">In November, NFC.cool brought me in as more than an editor: creative direction, content\nand the marketing around it. NFC.cool is the independent studio behind NFC.cool Business Card, an app for\nsharing your contact details with a tap. The first big project is now out on their YouTube channel:\n<a href="https://www.youtube.com/watch?v=EDrxeeOpadg">The History of the Business Card</a>, a ten-minute animated explainer.</p>\n\n<figure class="post-hero"><a href="https://www.youtube.com/watch?v=EDrxeeOpadg" aria-label="Watch The History of the Business Card on YouTube"><img src="../../assets/img/blog/nfc-video-900.webp" srcset="../../assets/img/blog/nfc-video-900.webp 900w, ../../assets/img/blog/nfc-video-1400.webp 1400w" sizes="(max-width: 560px) 100vw, 520px" width="900" height="506" alt="Watch The History of the Business Card on YouTube" loading="lazy"></a></figure>\n\n<p>It\'s the kind of project I love, because the job was much bigger than the edit. Here is what went into\nit, from the first brief to the final render.</p>\n\n<h3>The brief changed, and got better</h3>\n<p>It started as a series. I wrote a proposal for ten short episodes, each explaining one idea about the\napp, with titles, characters, a visual style and a sample script, and storyboarded the first episode so\nNico Stanciu, NFC.cool\'s founder, could see it before anything was animated.</p>\n<p>As the script grew, the second half started turning into a sales pitch. We pulled it back. The video\nbecame an explainer first: where the business card came from, what a digital one actually is, and only\nat the very end, the product. Later it stopped being an episode at all and became one film, with one\nplain title.</p>\n\n<h3>Research, then more research</h3>\n<p>Before writing, I went through the whole product, the brand\'s 3D library and the footage they already\nhad, so I knew what existed and what would have to be made.</p>\n<p>The history needed the same care. The opening runs through famous business cards: Steve Jobs\'s, which\nsold at auction for $181,183, then Lincoln, Houdini, Newton and Walt Disney. Every price and date goes back\nto an auction record, a museum collection or a published source. Some popular claims didn\'t survive the\ncheck, like the claim that 88% of business cards are thrown away within a week, which traces back to a\nblog post with no source behind it. The sources are on the end screen.</p>\n\n<h3>Six centuries in ten minutes</h3>\n<p>The story starts before paper, with Cai Lun, the Chinese court official credited with inventing it, and\nfollows paper along the Silk Road to Baghdad and to Europe\'s first printing presses. From there it\'s the\ncard itself: Chinese visiting cards sent ahead to announce a visit, London trade cards that doubled as maps\nbecause the streets had no house numbers, Victorian calling cards with their folded corners and their\nrules, the Rolodex, and then the phone.</p>\n<p>The second half explains what a digital business card is, in plain words: how the tap works, why the\nother person doesn\'t need an app, what it means to edit once and update everywhere, and who uses one.\nNFC.cool only arrives in the last minutes.</p>\n\n<h3>A world made of paper</h3>\n<p>I wanted it to look like nothing else in the category, so every era is a page of a paper collage: torn\npapers, cut-out props, tape and handwritten notes, layered so the camera can move between them. The papers\nare tinted to the exact blues of the NFC.cool website. When the story reaches the present, the app arrives\ntoo: I turned 22 of the 3D scenes from NFC.cool\'s own website into paper cut-outs, so the product and the\nhistory live in the same world.</p>\n\n<h3>Animation that follows the voice</h3>\n<p>The voiceover came first. I wrote it to be heard, with a tone note on every line, and once it was\nrecorded it became the timeline. The animation is built in code, with every movement tied to a word in the\nvoiceover. If the picture fights the voice, the voice wins.</p>\n\n<h3>Fifty rounds</h3>\n<p>Every round became a numbered version, watched frame by frame and sent to Nico with a short note on\nwhat changed. The file I delivered is version 50. Along the way it gained a real portrait of Cai Lun, a\ntimeline from the 1400s to today, a fully restored Victorian section, and an ending with QR codes you can\nactually scan.</p>\n\n<h3>Six shorts from one film</h3>\n<p>A ten-minute video does one job. Vertical shorts do another, so I cut six, each under a minute and each\nable to stand on its own: Steve Jobs\' $181,000 business card, where business cards came from, paper versus\ndigital, tap or scan, digital cards at conferences, and digital cards for teams.</p>\n\n<h3>The tools, honestly</h3>\n<p>I used AI where it saved time without costing quality: ElevenLabs for the voice, image generators for\nthe portraits and some of the papers (they\'re credited at the end), and Claude as an assistant for\nresearch, fact-checking and the repetitive production work. It never ran on its own. The idea, the story,\nthe look, what\'s funny, what\'s true and when it was finished were my calls. I wrote separately about\n<a href="../working-with-claude-honestly/">what it can and can\'t do</a>.</p>\n\n<p><a href="https://www.youtube.com/watch?v=EDrxeeOpadg">Watch The History of the Business Card</a>. And if your product is hard to explain in a\nsentence, that\'s exactly the kind of brief I like. <a href="../../contact/">Get in touch</a>.</p>\n',
        "pt": {
            "title": "Como fiz The History of the Business Card para a NFC.cool",
            "image_alt": "Uma página em colagem de papel do vídeo: cartões de visita chineses vermelhos, uma lanterna, um portão e uma jarra azul e branca com a etiqueta 1400s China",
            "excerpt": "Dez minutos, seis séculos, uma colagem de papel. Como fiz um vídeo explicativo animado "
                       "para a NFC.cool, do primeiro briefing ao render final, e os seis shorts que saíram dele.",
            "body": '\n<p class="lede">Em novembro, a NFC.cool chamou-me para mais do que editar: direção criativa, conteúdo e o\nmarketing à volta disso. A NFC.cool é o estúdio independente por trás do NFC.cool Business Card, uma app\npara partilhar os seus contactos com um toque. O primeiro grande projeto já está no canal de YouTube deles:\n<a href="https://www.youtube.com/watch?v=EDrxeeOpadg">The History of the Business Card</a>, um vídeo explicativo animado de dez minutos.</p>\n\n<figure class="post-hero"><a href="https://www.youtube.com/watch?v=EDrxeeOpadg" aria-label="Ver The History of the Business Card no YouTube"><img src="../../../assets/img/blog/nfc-video-900.webp" srcset="../../../assets/img/blog/nfc-video-900.webp 900w, ../../../assets/img/blog/nfc-video-1400.webp 1400w" sizes="(max-width: 560px) 100vw, 520px" width="900" height="506" alt="Ver The History of the Business Card no YouTube" loading="lazy"></a></figure>\n\n<p>É o tipo de projeto de que mais gosto, porque o trabalho foi muito além da edição. Fica aqui o que\nentrou nele, do primeiro briefing ao render final.</p>\n\n<h3>O briefing mudou, para melhor</h3>\n<p>Começou como uma série. Escrevi uma proposta para dez episódios curtos, cada um a explicar uma ideia\nsobre a app, com títulos, personagens, um estilo visual e um guião de exemplo, e fiz o storyboard do\nprimeiro episódio para o Nico Stanciu, fundador da NFC.cool, o ver antes de haver qualquer animação.</p>\n<p>À medida que o guião crescia, a segunda metade começou a parecer um anúncio. Voltámos atrás. O vídeo\npassou a ser primeiro um explicativo: de onde vem o cartão de visita, o que é afinal um cartão digital e,\nsó mesmo no fim, o produto. Mais tarde deixou de ser um episódio e passou a ser um filme só, com um título\nsimples.</p>\n\n<h3>Pesquisa, e depois mais pesquisa</h3>\n<p>Antes de escrever, passei pelo produto todo, pela biblioteca 3D da marca e pelas imagens que já\nexistiam, para saber o que havia e o que teria de ser feito.</p>\n<p>A história pedia o mesmo cuidado. A abertura passa por cartões de visita famosos: o de Steve Jobs,\nvendido em leilão por 181 183 dólares, e depois Lincoln, Houdini, Newton e Walt Disney. Cada preço e cada\ndata vêm de um registo de leilão, de uma coleção de museu ou de uma fonte publicada. Algumas afirmações\npopulares não passaram na verificação, como a ideia de que 88% dos cartões vão para o lixo numa\nsemana, que afinal vem de um blog sem fonte nenhuma. As fontes estão no ecrã final.</p>\n\n<h3>Seis séculos em dez minutos</h3>\n<p>A história começa antes do papel, com Cai Lun, o funcionário da corte chinesa a quem se atribui a sua\ninvenção, e segue o papel pela Rota da Seda até Bagdade e às primeiras prensas da Europa. Depois vem o\ncartão: os cartões de visita chineses enviados à frente para anunciar uma visita, os cartões comerciais de\nLondres que serviam de mapa porque as ruas não tinham números, os cartões vitorianos com o canto dobrado e\nas suas regras, o Rolodex e, por fim, o telemóvel.</p>\n<p>A segunda metade explica, em palavras simples, o que é um cartão de visita digital: como funciona o\ntoque, porque é que a outra pessoa não precisa de app, o que quer dizer editar uma vez e atualizar em todo\no lado, e quem o usa. A NFC.cool só chega nos últimos minutos.</p>\n\n<h3>Um mundo feito de papel</h3>\n<p>Queria que não se parecesse com mais nada nesta categoria, por isso cada época é uma página de uma\ncolagem de papel: papéis rasgados, objetos recortados, fita-cola e notas escritas à mão, em camadas para a\ncâmara se mover entre elas. Os papéis estão tingidos com os azuis exatos do site da NFC.cool. Quando a\nhistória chega ao presente, a app também chega: transformei 22 das cenas 3D do próprio site da NFC.cool em\nrecortes de papel, para que o produto e a história vivam no mesmo mundo.</p>\n\n<h3>Animação que segue a voz</h3>\n<p>A voz-off veio primeiro. Escrevi-a para ser ouvida, com uma nota de tom em cada linha, e depois de\ngravada passou a ser a linha de tempo. A animação é feita em código, com cada movimento preso a uma\npalavra da voz-off. Se a imagem luta contra a voz, ganha a voz.</p>\n\n<h3>Cinquenta voltas</h3>\n<p>Cada volta deu uma versão numerada, vista fotograma a fotograma e enviada ao Nico com uma nota curta\nsobre o que mudou. O ficheiro que entreguei é a versão 50. Pelo caminho ganhou um retrato verdadeiro de\nCai Lun, uma linha do tempo dos anos 1400 até hoje, a secção vitoriana completa de volta e um final com\ncódigos QR que se podem mesmo ler.</p>\n\n<h3>Seis shorts a partir de um filme</h3>\n<p>Um vídeo de dez minutos faz um trabalho. Os shorts verticais fazem outro, por isso cortei seis, cada um\ncom menos de um minuto e capaz de viver sozinho: o cartão de visita de 181 mil dólares de Steve Jobs, de\nonde vêm os cartões de visita, papel contra digital, tocar ou ler o código, cartões digitais em\nconferências e cartões digitais para equipas.</p>\n\n<h3>As ferramentas, com honestidade</h3>\n<p>Usei IA onde poupava tempo sem custar qualidade: o ElevenLabs para a voz, geradores de imagem para os\nretratos e alguns dos papéis (estão creditados no fim), e o Claude como assistente para pesquisa,\nverificação de factos e o trabalho de produção mais repetitivo. Nunca trabalhou sozinho. A ideia, a\nhistória, o aspeto, o que tem graça, o que é verdade e quando estava pronto foram decisões minhas. Escrevi à parte sobre\n<a href="../working-with-claude-honestly/">o que consegue e não consegue fazer</a>.</p>\n\n<p><a href="https://www.youtube.com/watch?v=EDrxeeOpadg">Veja The History of the Business Card</a>. E se o seu produto é difícil de explicar numa\nfrase, é exatamente o tipo de briefing de que gosto. <a href="../../contact/">Fale comigo</a>.</p>\n',
        },
        "es": {
            "title": "Cómo hice The History of the Business Card para NFC.cool",
            "image_alt": "Una página en collage de papel del vídeo: tarjetas de visita chinas rojas, un farol, una puerta y un jarrón azul y blanco con la etiqueta 1400s China",
            "excerpt": "Diez minutos, seis siglos, un collage de papel. Cómo hice un vídeo explicativo animado "
                       "para NFC.cool, del primer briefing al render final, y los seis shorts que salieron de él.",
            "body": '\n<p class="lede">En noviembre, NFC.cool me llamó para algo más que editar: dirección creativa, contenido y\nel marketing que lo rodea. NFC.cool es el estudio independiente detrás de NFC.cool Business Card, una app\npara compartir tus datos de contacto con un toque. El primer gran proyecto ya está en su canal de YouTube:\n<a href="https://www.youtube.com/watch?v=EDrxeeOpadg">The History of the Business Card</a>, un vídeo explicativo animado de diez minutos.</p>\n\n<figure class="post-hero"><a href="https://www.youtube.com/watch?v=EDrxeeOpadg" aria-label="Ver The History of the Business Card en YouTube"><img src="../../../assets/img/blog/nfc-video-900.webp" srcset="../../../assets/img/blog/nfc-video-900.webp 900w, ../../../assets/img/blog/nfc-video-1400.webp 1400w" sizes="(max-width: 560px) 100vw, 520px" width="900" height="506" alt="Ver The History of the Business Card en YouTube" loading="lazy"></a></figure>\n\n<p>Es el tipo de proyecto que más me gusta, porque el trabajo fue mucho más allá de la edición. Esto es lo\nque llevó, del primer briefing al render final.</p>\n\n<h3>El briefing cambió, y para mejor</h3>\n<p>Empezó como una serie. Escribí una propuesta para diez episodios cortos, cada uno explicando una idea\nsobre la app, con títulos, personajes, un estilo visual y un guion de ejemplo, e hice el storyboard del\nprimer episodio para que Nico Stanciu, el fundador de NFC.cool, pudiera verlo antes de animar nada.</p>\n<p>A medida que crecía el guion, la segunda mitad empezó a parecer un anuncio. Dimos marcha atrás. El vídeo\npasó a ser primero un explicativo: de dónde viene la tarjeta de visita, qué es en realidad una tarjeta\ndigital y, solo al final, el producto. Más tarde dejó de ser un episodio y se convirtió en una sola\npelícula, con un título sencillo.</p>\n\n<h3>Investigación, y después más investigación</h3>\n<p>Antes de escribir, repasé todo el producto, la biblioteca 3D de la marca y el material que ya tenían,\npara saber qué existía y qué habría que hacer.</p>\n<p>La historia pedía el mismo cuidado. La apertura recorre tarjetas de visita famosas: la de Steve Jobs,\nvendida en subasta por 181 183 dólares, y después Lincoln, Houdini, Newton y Walt Disney. Cada precio y\ncada fecha salen de un registro de subasta, una colección de museo o una fuente publicada. Algunas\nafirmaciones populares no pasaron la comprobación, como la idea de que el 88% de las tarjetas\nacaban en la basura en una semana, que resulta venir de un blog sin ninguna fuente. Las fuentes están en\nla pantalla final.</p>\n\n<h3>Seis siglos en diez minutos</h3>\n<p>La historia empieza antes del papel, con Cai Lun, el funcionario de la corte china al que se atribuye\nsu invención, y sigue el papel por la Ruta de la Seda hasta Bagdad y las primeras imprentas de Europa.\nLuego llega la tarjeta: las tarjetas de visita chinas enviadas por delante para anunciar una visita, las\ntarjetas comerciales de Londres que hacían de mapa porque las calles no tenían números, las tarjetas\nvictorianas con la esquina doblada y sus reglas, el Rolodex y, por último, el móvil.</p>\n<p>La segunda mitad explica con palabras sencillas qué es una tarjeta de visita digital: cómo funciona el\ntoque, por qué la otra persona no necesita una app, qué significa editar una vez y actualizarlo en todas\npartes, y quién la usa. NFC.cool solo aparece en los últimos minutos.</p>\n\n<h3>Un mundo hecho de papel</h3>\n<p>Quería que no se pareciera a nada más en su categoría, así que cada época es una página de un collage\nde papel: papeles rasgados, objetos recortados, cinta adhesiva y notas a mano, en capas para que la cámara\nse mueva entre ellas. Los papeles están teñidos con los azules exactos de la web de NFC.cool. Cuando la\nhistoria llega al presente, la app también llega: convertí 22 de las escenas 3D de la propia web de\nNFC.cool en recortes de papel, para que el producto y la historia vivan en el mismo mundo.</p>\n\n<h3>Una animación que sigue a la voz</h3>\n<p>La voz en off fue lo primero. La escribí para ser escuchada, con una nota de tono en cada línea, y una\nvez grabada se convirtió en la línea de tiempo. La animación está hecha con código, con cada movimiento\natado a una palabra de la voz en off. Si la imagen pelea con la voz, gana la voz.</p>\n\n<h3>Cincuenta rondas</h3>\n<p>Cada ronda dio una versión numerada, revisada fotograma a fotograma y enviada a Nico con una nota corta\nsobre lo que cambió. El archivo que entregué es la versión 50. Por el camino ganó un retrato auténtico de\nCai Lun, una línea de tiempo de los años 1400 a hoy, la sección victoriana completa de vuelta y un final\ncon códigos QR que de verdad se pueden escanear.</p>\n\n<h3>Seis shorts a partir de una película</h3>\n<p>Un vídeo de diez minutos hace un trabajo. Los shorts verticales hacen otro, así que corté seis, cada\nuno de menos de un minuto y capaz de funcionar solo: la tarjeta de visita de 181 000 dólares de Steve\nJobs, de dónde vienen las tarjetas de visita, papel contra digital, tocar o escanear, tarjetas digitales\nen conferencias y tarjetas digitales para equipos.</p>\n\n<h3>Las herramientas, con honestidad</h3>\n<p>Usé IA donde ahorraba tiempo sin restar calidad: ElevenLabs para la voz, generadores de imágenes para\nlos retratos y algunos de los papeles (están acreditados al final), y Claude como asistente para la\ninvestigación, la verificación de datos y el trabajo de producción más repetitivo. Nunca trabajó solo. La\nidea, la historia, el aspecto, lo que tiene gracia, lo que es verdad y cuándo estaba terminado fueron\ndecisiones mías. Escribí aparte sobre\n<a href="../working-with-claude-honestly/">lo que puede y no puede hacer</a>.</p>\n\n<p><a href="https://www.youtube.com/watch?v=EDrxeeOpadg">Mira The History of the Business Card</a>. Y si tu producto es difícil de explicar en una\nfrase, es justo el tipo de briefing que me gusta. <a href="../../contact/">Escríbeme</a>.</p>\n',
        },
    },
    {
        "slug": 'how-i-build-an-animated-explainer',
        "image": 'nfc-process',
        "image_alt": 'A paper collage postcard from the video, addressed to Nicolo Stanciu at NFC.cool in Portugal and signed Cai Lun',
        "title": 'How I build an animated explainer, step by step',
        "excerpt": 'There was no footage. Every frame was built. The ten steps behind The History of the Business Card, from knowing the product to the final version.',
        "body": '\n<p class="lede">People often picture editing as the bit at the end, where someone sits with the footage\nand makes it shorter. For <a href="https://www.youtube.com/watch?v=EDrxeeOpadg">The History of the Business Card</a>, the explainer I made for\nNFC.cool, there was no footage. Every frame was built. So the edit started long before the timeline,\nwith words.</p>\n\n<figure class="post-hero"><a href="https://www.youtube.com/watch?v=EDrxeeOpadg" aria-label="Watch The History of the Business Card on YouTube"><img src="../../assets/img/blog/nfc-video-900.webp" srcset="../../assets/img/blog/nfc-video-900.webp 900w, ../../assets/img/blog/nfc-video-1400.webp 1400w" sizes="(max-width: 560px) 100vw, 520px" width="900" height="506" alt="Watch The History of the Business Card on YouTube" loading="lazy"></a></figure>\n\n<p>This is the process, step by step. If you want the story of the project itself, it\'s\n<a href="../making-the-history-of-the-business-card/">here</a>.</p>\n\n<h3>1. Know the product better than the website does</h3>\n<p>Before writing anything, I went through every page of the product, its pricing, its tone of voice and\nits blog. Then I went through what the brand already had: its library of 3D scenes and the footage on its\ndisk, logged clip by clip. The website tells you what a product does. Knowing what already exists tells\nyou what\'s worth making.</p>\n\n<h3>2. Text first, always</h3>\n<p>Nothing gets built until the words are approved. Titles, proposals, scripts: I want to read all of it\nas plain text and argue about it before a single frame exists. Changing a sentence costs nothing.\nRe-rendering a scene costs an afternoon. And without visuals to hide behind, every idea has to justify\nitself.</p>\n\n<h3>3. Storyboard before animating</h3>\n<p>The client needs to see the film before it\'s made. A storyboard of key frames, each with its camera\nmove, on-screen text and voiceover line, is how the founder said yes to the look, and how we caught that\nthe second half was turning into a sales pitch before anyone had animated it.</p>\n\n<h3>4. Check every fact, then check it again</h3>\n<p>History is full of good stories that aren\'t quite true. Every claim in the script goes back to a\nmuseum collection, an auction record or a published article, and the sources go on the end screen. If\nhistorians aren\'t sure, the script says "may have". A video that explains a product has to be\ntrustworthy about everything else too.</p>\n\n<h3>5. Write for the voice, not the page</h3>\n<p>The voiceover is written to be heard: short lines, one idea each, numbers spelled out so they\'re read\nthe way you\'d say them. Each line gets a tone note in brackets, like [dry] or [amused], and the whole\nscript gets one voice direction: warm, business casual, a little cheeky, never pushing the joke. I\ngenerate the voice with ElevenLabs, always with the same voice and settings, and if one line comes out\nflat I regenerate that line rather than over-directing it.</p>\n\n<h3>6. The animation follows the voice</h3>\n<p>Once the voiceover is recorded, it becomes the timeline. I know when every word lands, and every\nmovement is tied to one. The animation is built in code, which makes that precise: pieces land with a\nlittle weight and overshoot, they arrive slightly staggered, layers move at different speeds as the\ncamera passes, and small things keep moving, like paper fluttering or tape pressing down. If the picture\nfights the voice, the voice wins.</p>\n\n<h3>7. Build the world out of paper</h3>\n<p>Every era is a page of a paper collage. Some props come from element sheets I license. The papers I\ngenerate myself in Gemini, on a flat green background so they cut out cleanly, in shades matched to the\nblues on the NFC.cool website, with whites, creams and pale yellows for contrast. Each paper is rotated,\nflipped and cropped, so no two neighbouring pages look alike. When the story reaches the app, the\nproduct\'s own 3D scenes from the website become paper cut-outs too, so everything lives in the same\nworld.</p>\n\n<h3>8. Version, watch, fix, repeat</h3>\n<p>Every round becomes a numbered version, and every version gets watched frame by frame. A price tag\nthat blinks out a second too early. A vase that\'s suddenly too big. Handwriting that cuts off mid-word.\nNone of these show up in a script, and all of them show up for a viewer. The final file was version\n50.</p>\n\n<h3>9. Cut the shorts as films, not trims</h3>\n<p>The six vertical shorts aren\'t the long video with the middle cut out. Each one has its own opening\nline, its own end card and notes big enough to read on a phone, and each one makes sense to someone who\nhas never seen the full film.</p>\n\n<h3>10. Keep the client in the loop</h3>\n<p>At the end of every working day, the client gets a short update: what changed, what\'s next, and a new\nversion when there is one. It takes five minutes, and nobody is ever surprised.</p>\n\n<p>If you\'d like to work this way on your own product, <a href="../../contact/">let\'s talk</a>.</p>\n',
        "pt": {
            "title": 'Como faço um vídeo explicativo animado, passo a passo',
            "excerpt": 'Não havia imagens filmadas. Cada fotograma foi construído. Os dez passos por trás de The History of the Business Card, de conhecer o produto à versão final.',
            "body": '\n<p class="lede">Muita gente imagina a edição como a parte do fim, em que alguém se senta com as imagens e\nas encurta. Em <a href="https://www.youtube.com/watch?v=EDrxeeOpadg">The History of the Business Card</a>, o vídeo explicativo que fiz para a\nNFC.cool, não havia imagens filmadas. Cada fotograma foi construído. Por isso a edição começou muito antes\nda linha de tempo, com palavras.</p>\n\n<figure class="post-hero"><a href="https://www.youtube.com/watch?v=EDrxeeOpadg" aria-label="Ver The History of the Business Card no YouTube"><img src="../../../assets/img/blog/nfc-video-900.webp" srcset="../../../assets/img/blog/nfc-video-900.webp 900w, ../../../assets/img/blog/nfc-video-1400.webp 1400w" sizes="(max-width: 560px) 100vw, 520px" width="900" height="506" alt="Ver The History of the Business Card no YouTube" loading="lazy"></a></figure>\n\n<p>Este é o processo, passo a passo. Se quiser a história do projeto em si, está\n<a href="../making-the-history-of-the-business-card/">aqui</a>.</p>\n\n<h3>1. Conhecer o produto melhor do que o site</h3>\n<p>Antes de escrever o que quer que fosse, passei por todas as páginas do produto, os preços, o tom de\nvoz e o blog. Depois vi o que a marca já tinha: a biblioteca de cenas 3D e as imagens no disco,\nregistadas clip a clip. O site diz o que um produto faz. Saber o que já existe diz o que vale a pena\nfazer.</p>\n\n<h3>2. Texto primeiro, sempre</h3>\n<p>Nada se constrói antes de as palavras estarem aprovadas. Títulos, propostas, guiões: quero ler tudo em\ntexto simples e discutir antes de existir um único fotograma. Mudar uma frase não custa nada. Voltar a\nrenderizar uma cena custa uma tarde. E sem imagens atrás das quais se esconder, cada ideia tem de se\njustificar sozinha.</p>\n\n<h3>3. Storyboard antes de animar</h3>\n<p>O cliente precisa de ver o filme antes de ele existir. Um storyboard com os fotogramas principais,\ncada um com o movimento de câmara, o texto no ecrã e a frase da voz-off, foi como o fundador disse que\nsim ao aspeto, e como percebemos que a segunda metade estava a virar anúncio antes de alguém a\nanimar.</p>\n\n<h3>4. Verificar cada facto, e verificar outra vez</h3>\n<p>A história está cheia de boas histórias que não são bem verdade. Cada afirmação do guião vem de uma\ncoleção de museu, de um registo de leilão ou de um artigo publicado, e as fontes vão para o ecrã final.\nSe os historiadores não têm certeza, o guião diz "pode ter". Um vídeo que explica um produto tem de ser\nde confiança em tudo o resto também.</p>\n\n<h3>5. Escrever para a voz, não para a página</h3>\n<p>A voz-off é escrita para ser ouvida: frases curtas, uma ideia cada, números por extenso para serem\nlidos como se dizem. Cada frase leva uma nota de tom entre parênteses retos, como [seco] ou [divertido],\ne o guião todo leva uma só direção de voz: calorosa, descontraída mas profissional, um pouco atrevida,\nsem forçar a piada. Gero a voz no ElevenLabs, sempre com a mesma voz e as mesmas definições, e se uma\nfrase sai sem vida volto a gerar essa frase em vez de a dirigir demais.</p>\n\n<h3>6. A animação segue a voz</h3>\n<p>Depois de gravada, a voz-off passa a ser a linha de tempo. Sei quando cai cada palavra, e cada\nmovimento está preso a uma. A animação é feita em código, o que torna isso preciso: as peças pousam com\nalgum peso e um pequeno ressalto, chegam ligeiramente desfasadas, as camadas mexem-se a velocidades\ndiferentes quando a câmara passa, e há pequenas coisas sempre em movimento, como papel a esvoaçar ou fita\n-cola a assentar. Se a imagem luta contra a voz, ganha a voz.</p>\n\n<h3>7. Construir o mundo em papel</h3>\n<p>Cada época é uma página de uma colagem de papel. Alguns objetos vêm de folhas de elementos que\nlicencio. Os papéis gero-os eu no Gemini, sobre um fundo verde liso para se recortarem bem, em tons\niguais aos azuis do site da NFC.cool, com brancos, cremes e amarelos claros para dar contraste. Cada papel\né rodado, invertido e cortado, para que duas páginas seguidas nunca pareçam iguais. Quando a história\nchega à app, as próprias cenas 3D do site do produto também passam a recortes de papel, para que tudo\nviva no mesmo mundo.</p>\n\n<h3>8. Versão, ver, corrigir, repetir</h3>\n<p>Cada volta dá uma versão numerada, e cada versão é vista fotograma a fotograma. Uma etiqueta de preço\nque desaparece um segundo cedo demais. Uma jarra que de repente está enorme. Uma letra manuscrita cortada\na meio. Nada disto aparece num guião, e tudo isto aparece para quem vê. O ficheiro final foi a versão\n50.</p>\n\n<h3>9. Cortar os shorts como filmes, não como aparas</h3>\n<p>Os seis shorts verticais não são o vídeo longo sem o meio. Cada um tem a sua frase de abertura, o seu\necrã final e notas grandes o suficiente para se lerem no telemóvel, e cada um faz sentido para quem\nnunca viu o filme completo.</p>\n\n<h3>10. Manter o cliente a par</h3>\n<p>No fim de cada dia de trabalho, o cliente recebe uma atualização curta: o que mudou, o que vem a\nseguir e uma versão nova quando a há. Leva cinco minutos, e ninguém é apanhado de surpresa.</p>\n\n<p>Se quiser trabalhar assim no seu produto, <a href="../../contact/">fale comigo</a>.</p>\n',
        },
        "es": {
            "title": 'Cómo hago un vídeo explicativo animado, paso a paso',
            "excerpt": 'No había material grabado. Cada fotograma se construyó. Los diez pasos detrás de The History of the Business Card, de conocer el producto a la versión final.',
            "body": '\n<p class="lede">Mucha gente imagina la edición como la parte final, en la que alguien se sienta con el\nmaterial y lo acorta. En <a href="https://www.youtube.com/watch?v=EDrxeeOpadg">The History of the Business Card</a>, el vídeo explicativo que\nhice para NFC.cool, no había material grabado. Cada fotograma se construyó. Así que la edición empezó\nmucho antes de la línea de tiempo, con palabras.</p>\n\n<figure class="post-hero"><a href="https://www.youtube.com/watch?v=EDrxeeOpadg" aria-label="Ver The History of the Business Card en YouTube"><img src="../../../assets/img/blog/nfc-video-900.webp" srcset="../../../assets/img/blog/nfc-video-900.webp 900w, ../../../assets/img/blog/nfc-video-1400.webp 1400w" sizes="(max-width: 560px) 100vw, 520px" width="900" height="506" alt="Ver The History of the Business Card en YouTube" loading="lazy"></a></figure>\n\n<p>Este es el proceso, paso a paso. Si quieres la historia del proyecto en sí, está\n<a href="../making-the-history-of-the-business-card/">aquí</a>.</p>\n\n<h3>1. Conocer el producto mejor que su web</h3>\n<p>Antes de escribir nada, repasé todas las páginas del producto, sus precios, su tono de voz y su blog.\nDespués revisé lo que la marca ya tenía: su biblioteca de escenas 3D y el material de su disco,\nregistrado clip a clip. La web te dice qué hace un producto. Saber qué existe ya te dice qué merece la\npena hacer.</p>\n\n<h3>2. Primero el texto, siempre</h3>\n<p>No se construye nada hasta que las palabras están aprobadas. Títulos, propuestas, guiones: quiero\nleerlo todo en texto plano y discutirlo antes de que exista un solo fotograma. Cambiar una frase no\ncuesta nada. Volver a renderizar una escena cuesta una tarde. Y sin imágenes detrás de las que\nesconderse, cada idea tiene que justificarse sola.</p>\n\n<h3>3. Storyboard antes de animar</h3>\n<p>El cliente necesita ver la película antes de que exista. Un storyboard con los fotogramas clave, cada\nuno con su movimiento de cámara, su texto en pantalla y su frase de voz en off, fue como el fundador dio\nel sí al estilo, y como vimos que la segunda mitad se estaba convirtiendo en un anuncio antes de que\nnadie la animara.</p>\n\n<h3>4. Comprobar cada dato, y volver a comprobarlo</h3>\n<p>La historia está llena de buenas anécdotas que no son del todo ciertas. Cada afirmación del guion sale\nde una colección de museo, un registro de subasta o un artículo publicado, y las fuentes van en la\npantalla final. Si los historiadores no están seguros, el guion dice "puede que". Un vídeo que explica un\nproducto tiene que ser fiable en todo lo demás también.</p>\n\n<h3>5. Escribir para la voz, no para la página</h3>\n<p>La voz en off se escribe para ser escuchada: frases cortas, una idea cada una, números escritos con\nletras para que se lean como se dicen. Cada frase lleva una nota de tono entre corchetes, como [seco] o\n[divertido], y todo el guion lleva una sola dirección de voz: cálida, profesional pero cercana, un poco\npícara, sin forzar el chiste. Genero la voz con ElevenLabs, siempre con la misma voz y los mismos\najustes, y si una frase sale plana vuelvo a generar esa frase en lugar de dirigirla de más.</p>\n\n<h3>6. La animación sigue a la voz</h3>\n<p>Una vez grabada, la voz en off se convierte en la línea de tiempo. Sé cuándo cae cada palabra, y cada\nmovimiento está atado a una. La animación está hecha con código, lo que lo vuelve preciso: las piezas\naterrizan con algo de peso y un pequeño rebote, llegan ligeramente escalonadas, las capas se mueven a\nvelocidades distintas cuando pasa la cámara, y hay pequeñas cosas siempre en movimiento, como un papel que\nondea o una cinta que se pega. Si la imagen pelea con la voz, gana la voz.</p>\n\n<h3>7. Construir el mundo con papel</h3>\n<p>Cada época es una página de un collage de papel. Algunos objetos salen de hojas de elementos con\nlicencia. Los papeles los genero yo en Gemini, sobre un fondo verde liso para recortarlos limpiamente, en\ntonos iguales a los azules de la web de NFC.cool, con blancos, cremas y amarillos claros para dar\ncontraste. Cada papel se gira, se voltea y se recorta, para que dos páginas seguidas nunca se parezcan.\nCuando la historia llega a la app, las propias escenas 3D de la web del producto también se convierten en\nrecortes de papel, para que todo viva en el mismo mundo.</p>\n\n<h3>8. Versión, revisar, corregir, repetir</h3>\n<p>Cada ronda da una versión numerada, y cada versión se revisa fotograma a fotograma. Una etiqueta de\nprecio que desaparece un segundo antes de tiempo. Un jarrón que de repente es enorme. Una letra a mano\ncortada a mitad de palabra. Nada de eso aparece en un guion, y todo eso lo ve el espectador. El archivo\nfinal fue la versión 50.</p>\n\n<h3>9. Cortar los shorts como películas, no como recortes</h3>\n<p>Los seis shorts verticales no son el vídeo largo sin la parte del medio. Cada uno tiene su frase de\napertura, su pantalla final y notas lo bastante grandes para leerse en el móvil, y cada uno tiene sentido\npara alguien que nunca ha visto la película completa.</p>\n\n<h3>10. Mantener al cliente al día</h3>\n<p>Al final de cada jornada, el cliente recibe una actualización corta: qué ha cambiado, qué viene después\ny una versión nueva cuando la hay. Lleva cinco minutos, y nadie se lleva sorpresas.</p>\n\n<p>Si quieres trabajar así en tu producto, <a href="../../contact/">hablemos</a>.</p>\n',
        },
    },
    {
        "slug": 'working-with-claude-honestly',
        "image": 'nfc-claude',
        "image_alt": 'A paper collage page from the video: a terminal window running NFC.cool commands under the label Bring your AI assistant, with notes for Claude Code, Codex and Cursor',
        "title": "I made a ten-minute film with Claude. Here's what it can't do.",
        "excerpt": "What an AI assistant actually did on The History of the Business Card, and the seven things it couldn't do, with real examples.",
        "body": '\n<p class="lede">I\'ll say it plainly: a lot of <a href="https://www.youtube.com/watch?v=EDrxeeOpadg">The History of the Business Card</a>, the\nexplainer I made for NFC.cool, was made with Claude, Anthropic\'s AI assistant. Not one prompt and a\nfinished video. Hours of it, every working day for weeks, in one long chat that doubled as my production\noffice.</p>\n\n<figure class="post-hero"><a href="https://www.youtube.com/watch?v=EDrxeeOpadg" aria-label="Watch The History of the Business Card on YouTube"><img src="../../assets/img/blog/nfc-video-900.webp" srcset="../../assets/img/blog/nfc-video-900.webp 900w, ../../assets/img/blog/nfc-video-1400.webp 1400w" sizes="(max-width: 560px) 100vw, 520px" width="900" height="506" alt="Watch The History of the Business Card on YouTube" loading="lazy"></a></figure>\n\n<p>I\'m writing this because the conversation about AI in creative work swings between two stories. Either\nit does everything and editors are finished, or it\'s useless and you can tell. Neither matches what I\nsaw. So here are both sides, with real examples.</p>\n\n<h3>What Claude actually did</h3>\n<ul>\n<li><strong>Research and fact-checking.</strong> It read the sources, pulled out the dates and prices, and\ntold me when a famous story didn\'t hold up. The claim that 88% of business cards are thrown away within a\nweek turned out to trace back to a blog post with no source. Several of the famous cards I wanted in the\nopening turned out to have stranger, truer stories than the versions everyone repeats.</li>\n<li><strong>Drafting scripts in my format.</strong> Short lines, tone notes in brackets, numbers written\nout for the voice. I rewrote, cut and redirected, but it gave me something to push against fast.</li>\n<li><strong>Building the animation.</strong> The film is animated in code, and Claude wrote and ran that\ncode, timing each movement to the words in my recorded voiceover.</li>\n<li><strong>The repetitive production work.</strong> Cutting out dozens of props and papers, matching them\nto the brand\'s blues, turning the website\'s 3D scenes into paper cut-outs, rendering version after\nversion, and checking frames for errors.</li>\n<li><strong>The admin.</strong> Logging my hours, adding up my days, and drafting the end-of-day update for\nthe client.</li>\n</ul>\n<p>That\'s a lot. Without it, one person couldn\'t have made a film like this in a few weeks.</p>\n\n<h3>What it can\'t do</h3>\n<p><strong>It doesn\'t know what the idea is.</strong> The famous-cards opening was mine: Steve Jobs for the\ntech crowd, a rabbit coming out of Houdini\'s hat holding his card, a card falling from the tree onto\nNewton. The paper collage look was mine. Turning a sales pitch back into an explainer was mine. Claude\nexecuted ideas well. It didn\'t have them.</p>\n<p><strong>It doesn\'t know when to stop.</strong> Early on, I asked to see a proposal as text so we could\nargue about it. It went ahead and built the whole designed PDF instead. Nicely made, and not what I asked\nfor. I ended up saying "text first, nothing gets built" at the start of almost every task.</p>\n<p><strong>It fills gaps with assumptions.</strong> When I mentioned footage from Web Summit, it started\nplanning around reactions from real people at the event. There weren\'t any. The footage was of the setup\nthe night before. It corrected itself as soon as I said so, but it had already built on something that\ndidn\'t exist.</p>\n<p><strong>Its taste is safe.</strong> When I asked for a punchy opening, its first options were fine:\naccurate, tidy, forgettable. I had to say no, and no again, until the details were good enough. On the\nvoice, its first suggestion was to drop the bracket tone notes that I knew worked.</p>\n<p><strong>It misses things a viewer would see.</strong> It checks its own renders, and it catches real\nmistakes: broken handwriting, a vase that was suddenly too big, a stray phone behind a badge. But I\'m the\none who spotted a price tag blinking out a second too early at the start of the Lincoln section. Every\nversion still got watched by me, frame by frame.</p>\n<p><strong>It can\'t take responsibility.</strong> Licensing, rights, and whether a character can appear in\na brand\'s video are not things I hand to an AI. Neither is deciding whether a fact is solid enough to say\nout loud. It can find the source. I decide whether I trust it.</p>\n<p><strong>It stops when I stop.</strong> It works inside the session. When I closed the laptop, renders\nthat were still running could just be cut off, and the next day started with finishing them.</p>\n\n<h3>So, will AI replace editors?</h3>\n<p>Not this kind of editing. What it replaces is the slow, mechanical part: the cut-outs, the re-renders,\nthe hunting through sources. What\'s left is the part that was always the job: deciding what the story\nis, what it looks like, what\'s funny, what\'s true, and when it\'s finished.</p>\n<p>I\'d rather be honest about using it than pretend I don\'t. And I\'d rather show where it falls short than\npretend it doesn\'t. The film is better because of both. The full process is in\n<a href="../how-i-build-an-animated-explainer/">how I build an animated explainer</a>.</p>\n',
        "pt": {
            "title": 'Fiz um filme de dez minutos com o Claude. Isto é o que ele não consegue fazer.',
            "excerpt": 'O que um assistente de IA fez mesmo em The History of the Business Card, e as sete coisas que não conseguiu fazer, com exemplos reais.',
            "body": '\n<p class="lede">Digo-o sem rodeios: boa parte de <a href="https://www.youtube.com/watch?v=EDrxeeOpadg">The History of the Business Card</a>, o\nvídeo explicativo que fiz para a NFC.cool, foi feita com o Claude, o assistente de IA da Anthropic. Não\nfoi um pedido e um vídeo pronto. Foram horas, todos os dias de trabalho durante semanas, numa longa\nconversa que servia também de escritório de produção.</p>\n\n<figure class="post-hero"><a href="https://www.youtube.com/watch?v=EDrxeeOpadg" aria-label="Ver The History of the Business Card no YouTube"><img src="../../../assets/img/blog/nfc-video-900.webp" srcset="../../../assets/img/blog/nfc-video-900.webp 900w, ../../../assets/img/blog/nfc-video-1400.webp 1400w" sizes="(max-width: 560px) 100vw, 520px" width="900" height="506" alt="Ver The History of the Business Card no YouTube" loading="lazy"></a></figure>\n\n<p>Escrevo isto porque a conversa sobre IA no trabalho criativo oscila entre duas histórias. Ou faz tudo e\nos editores acabaram, ou é inútil e nota-se. Nenhuma corresponde ao que vi. Por isso aqui ficam os dois\nlados, com exemplos reais.</p>\n\n<h3>O que o Claude fez mesmo</h3>\n<ul>\n<li><strong>Pesquisa e verificação de factos.</strong> Lia as fontes, tirava as datas e os preços, e\navisava-me quando uma história famosa não se aguentava. A ideia de que 88% dos cartões de visita vão para\no lixo numa semana afinal vinha de um blog sem fonte nenhuma. Vários dos cartões famosos que eu queria na\nabertura tinham histórias mais estranhas, e mais verdadeiras, do que as versões que toda a gente\nrepete.</li>\n<li><strong>Rascunhos de guião no meu formato.</strong> Frases curtas, notas de tom entre parênteses,\nnúmeros por extenso para a voz. Eu reescrevia, cortava e mudava o rumo, mas dava-me depressa algo contra\no qual trabalhar.</li>\n<li><strong>Construir a animação.</strong> O filme é animado em código, e foi o Claude que escreveu e\ncorreu esse código, a acertar cada movimento com as palavras da minha voz-off gravada.</li>\n<li><strong>O trabalho de produção repetitivo.</strong> Recortar dezenas de objetos e papéis, acertá-los\ncom os azuis da marca, transformar as cenas 3D do site em recortes de papel, renderizar versão atrás de\nversão e procurar erros nos fotogramas.</li>\n<li><strong>A parte administrativa.</strong> Registar as minhas horas, somar os dias e escrever o rascunho\nda atualização diária para o cliente.</li>\n</ul>\n<p>É muito. Sem isto, uma pessoa sozinha não teria feito um filme assim em poucas semanas.</p>\n\n<h3>O que não consegue fazer</h3>\n<p><strong>Não sabe qual é a ideia.</strong> A abertura com os cartões famosos foi minha: Steve Jobs para o\npúblico da tecnologia, um coelho a sair da cartola do Houdini com o cartão dele, um cartão a cair da\nárvore em cima do Newton. A colagem de papel foi minha. Transformar um anúncio outra vez num explicativo\nfoi meu. O Claude executou bem as ideias. Não as teve.</p>\n<p><strong>Não sabe quando parar.</strong> Logo no início, pedi para ver uma proposta em texto, para a\ndiscutirmos. Avançou e construiu o PDF todo, já paginado. Bem feito, e não era o que eu tinha pedido.\nAcabei por dizer "primeiro o texto, não se constrói nada" no início de quase todas as tarefas.</p>\n<p><strong>Preenche as falhas com suposições.</strong> Quando falei de imagens da Web Summit, começou a\nplanear com reações de pessoas reais no evento. Não havia nenhumas. As imagens eram da preparação na\nnoite anterior. Corrigiu-se logo que eu disse, mas já tinha construído em cima de algo que não\nexistia.</p>\n<p><strong>O gosto dele é seguro.</strong> Quando pedi uma abertura com força, as primeiras opções eram\nrazoáveis: corretas, arrumadas, esquecíveis. Tive de dizer que não, e outra vez que não, até os detalhes\nestarem bons. Na voz, a primeira sugestão foi tirar as notas de tom entre parênteses, que eu sabia que\nfuncionavam.</p>\n<p><strong>Falha coisas que quem vê nota.</strong> Revê os próprios renders e apanha erros reais: letra\nmanuscrita partida, uma jarra que de repente estava enorme, um telemóvel perdido atrás de um crachá. Mas\nfui eu que vi uma etiqueta de preço a desaparecer um segundo cedo demais no início da parte do Lincoln.\nCada versão continuou a ser vista por mim, fotograma a fotograma.</p>\n<p><strong>Não pode assumir responsabilidade.</strong> Licenças, direitos, e se uma personagem pode\naparecer no vídeo de uma marca, não são coisas que entregue a uma IA. Nem decidir se um facto é sólido o\nsuficiente para ser dito em voz alta. Ela encontra a fonte. Eu decido se confio nela.</p>\n<p><strong>Para quando eu paro.</strong> Trabalha dentro da sessão. Quando eu fechava o portátil, os\nrenders que ainda corriam podiam simplesmente ser interrompidos, e o dia seguinte começava por\nterminá-los.</p>\n\n<h3>Então, a IA vai substituir os editores?</h3>\n<p>Não este tipo de edição. O que substitui é a parte lenta e mecânica: os recortes, os renders repetidos,\na caça às fontes. O que fica é o que sempre foi o trabalho: decidir qual é a história, que aspeto tem, o\nque tem graça, o que é verdade e quando está pronto.</p>\n<p>Prefiro ser honesta sobre usá-la do que fingir que não. E prefiro mostrar onde falha do que fingir que\nnão falha. O filme é melhor por causa das duas coisas. O processo completo está em\n<a href="../how-i-build-an-animated-explainer/">como faço um vídeo explicativo animado</a>.</p>\n',
        },
        "es": {
            "title": 'Hice una película de diez minutos con Claude. Esto es lo que no puede hacer.',
            "excerpt": 'Lo que un asistente de IA hizo de verdad en The History of the Business Card, y las siete cosas que no pudo hacer, con ejemplos reales.',
            "body": '\n<p class="lede">Lo digo sin rodeos: buena parte de <a href="https://www.youtube.com/watch?v=EDrxeeOpadg">The History of the Business Card</a>, el\nvídeo explicativo que hice para NFC.cool, se hizo con Claude, el asistente de IA de Anthropic. No fue una\npetición y un vídeo terminado. Fueron horas, cada día de trabajo durante semanas, en una larga\nconversación que también hacía de oficina de producción.</p>\n\n<figure class="post-hero"><a href="https://www.youtube.com/watch?v=EDrxeeOpadg" aria-label="Ver The History of the Business Card en YouTube"><img src="../../../assets/img/blog/nfc-video-900.webp" srcset="../../../assets/img/blog/nfc-video-900.webp 900w, ../../../assets/img/blog/nfc-video-1400.webp 1400w" sizes="(max-width: 560px) 100vw, 520px" width="900" height="506" alt="Ver The History of the Business Card en YouTube" loading="lazy"></a></figure>\n\n<p>Escribo esto porque la conversación sobre la IA en el trabajo creativo oscila entre dos relatos. O lo\nhace todo y los editores están acabados, o es inútil y se nota. Ninguno coincide con lo que vi. Así que\naquí van los dos lados, con ejemplos reales.</p>\n\n<h3>Lo que Claude hizo de verdad</h3>\n<ul>\n<li><strong>Investigación y verificación de datos.</strong> Leía las fuentes, sacaba las fechas y los\nprecios, y me avisaba cuando una historia famosa no se sostenía. La idea de que el 88% de las tarjetas de\nvisita acaban en la basura en una semana resultó venir de un blog sin ninguna fuente. Varias de las\ntarjetas famosas que quería en la apertura tenían historias más raras, y más ciertas, que las versiones\nque repite todo el mundo.</li>\n<li><strong>Borradores de guion en mi formato.</strong> Frases cortas, notas de tono entre corchetes,\nnúmeros escritos con letras para la voz. Yo reescribía, recortaba y cambiaba el rumbo, pero me daba\nrápido algo contra lo que trabajar.</li>\n<li><strong>Construir la animación.</strong> La película está animada con código, y Claude escribió y\nejecutó ese código, ajustando cada movimiento a las palabras de mi voz en off grabada.</li>\n<li><strong>El trabajo de producción repetitivo.</strong> Recortar decenas de objetos y papeles,\najustarlos a los azules de la marca, convertir las escenas 3D de la web en recortes de papel, renderizar\nversión tras versión y buscar errores en los fotogramas.</li>\n<li><strong>La parte administrativa.</strong> Registrar mis horas, sumar los días y redactar la\nactualización diaria para el cliente.</li>\n</ul>\n<p>Es mucho. Sin eso, una sola persona no habría hecho una película así en pocas semanas.</p>\n\n<h3>Lo que no puede hacer</h3>\n<p><strong>No sabe cuál es la idea.</strong> La apertura con las tarjetas famosas fue mía: Steve Jobs para\nel público tecnológico, un conejo saliendo del sombrero de Houdini con su tarjeta, una tarjeta cayendo del\nárbol sobre Newton. El collage de papel fue mío. Convertir un anuncio otra vez en un explicativo fue mío.\nClaude ejecutó bien las ideas. No las tuvo.</p>\n<p><strong>No sabe cuándo parar.</strong> Al principio, pedí ver una propuesta en texto para discutirla.\nSiguió adelante y construyó el PDF entero, ya maquetado. Bien hecho, y no era lo que había pedido. Acabé\ndiciendo "primero el texto, no se construye nada" al empezar casi cada tarea.</p>\n<p><strong>Rellena los huecos con suposiciones.</strong> Cuando mencioné material de Web Summit, empezó a\nplanear con reacciones de gente real en el evento. No había ninguna. El material era de la preparación de\nla noche anterior. Se corrigió en cuanto se lo dije, pero ya había construido sobre algo que no\nexistía.</p>\n<p><strong>Su gusto es seguro.</strong> Cuando pedí una apertura con fuerza, sus primeras opciones estaban\nbien: correctas, ordenadas, olvidables. Tuve que decir que no, y otra vez que no, hasta que los detalles\nfueron buenos. Con la voz, su primera sugerencia fue quitar las notas de tono entre corchetes, que yo\nsabía que funcionaban.</p>\n<p><strong>Se le escapan cosas que el espectador vería.</strong> Revisa sus propios renders y detecta\nerrores reales: letra a mano rota, un jarrón que de repente era enorme, un móvil olvidado detrás de una\ninsignia. Pero fui yo quien vio una etiqueta de precio que desaparecía un segundo antes de tiempo al\nempezar la parte de Lincoln. Cada versión la seguí revisando yo, fotograma a fotograma.</p>\n<p><strong>No puede asumir responsabilidad.</strong> Las licencias, los derechos y si un personaje puede\naparecer en el vídeo de una marca no son cosas que deje en manos de una IA. Tampoco decidir si un dato es\nlo bastante sólido para decirlo en voz alta. Puede encontrar la fuente. Yo decido si me fío.</p>\n<p><strong>Se para cuando yo paro.</strong> Trabaja dentro de la sesión. Cuando cerraba el portátil, los\nrenders que seguían en marcha podían cortarse sin más, y el día siguiente empezaba terminándolos.</p>\n\n<h3>Entonces, ¿la IA va a sustituir a los editores?</h3>\n<p>No a este tipo de edición. Lo que sustituye es la parte lenta y mecánica: los recortes, los renders\nrepetidos, la búsqueda de fuentes. Lo que queda es lo que siempre fue el trabajo: decidir cuál es la\nhistoria, qué aspecto tiene, qué tiene gracia, qué es verdad y cuándo está terminada.</p>\n<p>Prefiero ser honesta sobre usarla que fingir que no. Y prefiero mostrar dónde falla que fingir que no\nfalla. La película es mejor por las dos cosas. El proceso completo está en\n<a href="../how-i-build-an-animated-explainer/">cómo hago un vídeo explicativo animado</a>.</p>\n',
        },
    },
    {
        "slug": "video-editing-cost",
        "image": "video-cost",
        "image_alt": "Purple scales balancing a clock, a gem, and a brush, pen and film strip",
        "title": "How much does video editing cost?",
        "excerpt": "It's almost always the first question. What actually moves the price, why the "
                   "length of the video tells you little, and how to get a quote that matches what "
                   "you'll receive.",
        "pt": {
            "title": "Quanto custa editar um vídeo?",
            "excerpt": "É quase sempre a primeira pergunta. O que faz o preço subir ou descer, "
                       "porque é que a duração do vídeo diz pouco, e como pedir um orçamento que "
                       "corresponda ao que vai receber.",
        "body": """
<p class="lede">É quase sempre a primeira pergunta. A resposta depende muito menos da duração do vídeo
final do que a maioria das pessoas espera.</p>

<h3>O que muda mesmo o preço</h3>
<ul>
  <li><strong>A quantidade de material.</strong> Tirar um filme de dois minutos de duas horas de
  entrevistas demora mais do que tirá-lo de vinte minutos de b-roll.</li>
  <li><strong>O que é preciso construir.</strong> Títulos, motion graphics, animação de logótipo,
  legendas.</li>
  <li><strong>Som e cor.</strong> Limpar o diálogo e acertar a cor de câmaras diferentes para que
  pareçam a mesma filmagem.</li>
  <li><strong>Música e stock.</strong> As licenças de bibliotecas premium entram no custo, e são parte
  do que paga para não ter de se preocupar com isso.</li>
  <li><strong>Quantas versões.</strong> Um filme 16:9, ou esse filme mais cortes verticais, um teaser e
  três línguas.</li>
  <li><strong>Rondas de alterações.</strong> Duas rondas de notas são normais. Dez já são outro
  projeto.</li>
</ul>

<h3>Porque é que a duração engana</h3>
<p>Um anúncio de trinta segundos pode dar mais trabalho do que uma entrevista de cinco minutos. Numa
peça curta não há espaço para momentos fracos, por isso cada plano é escolhido e cronometrado ao
frame. O trabalho está nas decisões, não nos minutos.</p>

<h3>À hora ou por projeto</h3>
<p>Um preço à hora parece simples e torna o valor final difícil de prever. Prefiro orçamentar por
projeto quando já conheço os detalhes. Assim sabe o custo antes de começar, e qualquer mudança de
âmbito é combinada antes, não descoberta na fatura.</p>

<h3>O que o torna mais barato</h3>
<p>A maior parte da poupança acontece antes da montagem: saber onde o vídeo vai passar, mandar
<a href="../what-to-send-your-editor/">o material todo de uma vez</a> e ter uma só pessoa a dar
notas. Encomendar <a href="../brand-video-package/">todos os formatos ao mesmo tempo</a> também sai
mais barato do que voltar por cada um mais tarde.</p>

<h3>Quanto tempo demora</h3>
<p>Tempo e preço andam juntos. Uma peça curta para redes sociais pode levar dias. Um filme de marca
com grafismos e várias versões leva mais, e a maior parte desse tempo são as rondas de notas pelo
meio, não a montagem em si. Se tem uma data fixa, diga-o logo, para o calendário ser feito à volta
dela.</p>

<h3>O que deve ter um bom orçamento</h3>
<p>Um orçamento deve dizer o que vai receber, não só quanto custa: as peças e os formatos, quantas
rondas de alterações, se as licenças de música e stock estão incluídas e para que plataformas,
legendas e línguas, e a data de entrega. Se faltar algo de que precisa, pergunte antes de aceitar,
porque acrescentar depois custa sempre mais do que incluir no início.</p>

<h3>Como ter um número a sério</h3>
<p>Diga-me para que é o vídeo, mais ou menos quanto material tem, onde vai passar e para quando
precisa dele. Chega para um orçamento. <a href="../../contact/">Fale comigo</a> e respondo com o
que custaria.</p>
""",
        },
        "es": {
            "title": "¿Cuánto cuesta editar un vídeo?",
            "excerpt": "Casi siempre es la primera pregunta. Qué hace subir o bajar el precio, por "
                       "qué la duración del vídeo dice poco, y cómo pedir un presupuesto que se "
                       "ajuste a lo que vas a recibir.",
        "body": """
<p class="lede">Casi siempre es la primera pregunta. La respuesta depende mucho menos de la duración
del vídeo final de lo que la mayoría espera.</p>

<h3>Qué cambia de verdad el precio</h3>
<ul>
  <li><strong>La cantidad de material.</strong> Sacar una pieza de dos minutos de dos horas de
  entrevistas lleva más tiempo que sacarla de veinte minutos de b-roll.</li>
  <li><strong>Lo que hay que construir.</strong> Títulos, motion graphics, animación de logotipo,
  subtítulos.</li>
  <li><strong>Sonido y color.</strong> Limpiar el diálogo e igualar el color de cámaras distintas para
  que parezca el mismo rodaje.</li>
  <li><strong>Música y stock.</strong> Las licencias de bibliotecas premium forman parte del coste, y
  de lo que pagas para no tener que preocuparte por ello.</li>
  <li><strong>Cuántas versiones.</strong> Una pieza 16:9, o esa pieza más cortes verticales, un teaser
  y tres idiomas.</li>
  <li><strong>Rondas de cambios.</strong> Dos rondas de notas son normales. Diez ya son otro
  proyecto.</li>
</ul>

<h3>Por qué la duración engaña</h3>
<p>Un anuncio de treinta segundos puede dar más trabajo que una entrevista de cinco minutos. En una
pieza corta no hay sitio para momentos flojos, así que cada plano se elige y se ajusta al
fotograma. El trabajo está en las decisiones, no en los minutos.</p>

<h3>Por horas o por proyecto</h3>
<p>Un precio por horas parece sencillo y hace que la cifra final sea difícil de prever. Prefiero
presupuestar por proyecto cuando ya conozco los detalles. Así sabes el coste antes de empezar, y
cualquier cambio de alcance se acuerda antes, no se descubre en la factura.</p>

<h3>Qué lo abarata</h3>
<p>Casi todo el ahorro ocurre antes del montaje: saber dónde se va a ver el vídeo, mandar
<a href="../what-to-send-your-editor/">todo el material de una vez</a> y que una sola persona dé
las notas. Encargar <a href="../brand-video-package/">todos los formatos a la vez</a> también sale
más barato que volver a por cada uno más tarde.</p>

<h3>Cuánto tarda</h3>
<p>Tiempo y precio van juntos. Una pieza corta para redes puede llevar días. Una película de marca
con grafismos y varias versiones lleva más, y casi todo ese tiempo son las rondas de notas, no el
montaje en sí. Si tienes una fecha fija, dilo desde el principio, para que el calendario se haga a
su alrededor.</p>

<h3>Qué debe incluir un buen presupuesto</h3>
<p>Un presupuesto debe decir qué vas a recibir, no solo cuánto cuesta: las piezas y sus formatos,
cuántas rondas de cambios, si las licencias de música y stock están incluidas y para qué
plataformas, subtítulos e idiomas, y la fecha de entrega. Si falta algo que necesitas, pregunta
antes de aceptar, porque añadirlo después siempre cuesta más que incluirlo desde el principio.</p>

<h3>Cómo tener una cifra real</h3>
<p>Cuéntame para qué es el vídeo, más o menos cuánto material tienes, dónde se va a ver y para
cuándo lo necesitas. Con eso basta para un presupuesto. <a href="../../contact/">Escríbeme</a> y te
digo cuánto costaría.</p>
""",
        },
        "body": """
<p class="lede">It's almost always the first question. The answer depends far less on how long the
finished video is than most people expect.</p>


<h3>What actually changes the price</h3>

<ul>
  <li><strong>How much footage there is.</strong> Cutting a two-minute film from two hours of
  interviews takes longer than cutting it from twenty minutes of b-roll.</li>

  <li><strong>What has to be built.</strong> Titles, motion graphics, a logo animation,
  subtitles.</li>

  <li><strong>Sound and color.</strong> Cleaning up dialogue and matching footage from different
  cameras so it looks like one shoot.</li>

  <li><strong>Music and stock.</strong> Licenses from premium libraries are part of the cost, and
  part of what you're paying not to worry about.</li>

  <li><strong>How many versions.</strong> One 16:9 film, or that film plus vertical cuts, a teaser
  and three languages.</li>

  <li><strong>Rounds of changes.</strong> Two rounds of notes are normal. Ten are a different
  project.</li>

</ul>

<h3>Why length is a poor guide</h3>

<p>A thirty-second ad can take more work than a five-minute interview. A short piece has no room
for weak moments, so every shot is chosen and timed to the frame. The work is in the decisions, not
the minutes.</p>


<h3>Hourly or per project</h3>

<p>An hourly rate looks simple and makes the final number hard to predict. I prefer to quote per
project once I know the details. That way you know the cost before anything starts, and any change
in scope is agreed up front rather than discovered on the invoice.</p>


<h3>What makes it cheaper</h3>

<p>Most of the savings happen before the edit: knowing where the video will run, sending
<a href="../what-to-send-your-editor/">all the footage in one go</a>, and having one person give
notes. Commissioning <a href="../brand-video-package/">every format at once</a> also costs less
than coming back for each one later.</p>


<h3>How long it takes</h3>

<p>Time and price move together. A short social piece can take days. A brand film with graphics and
several versions takes longer, and most of that time is the rounds of notes in between rather than
the editing itself. If you have a fixed date, say so at the start, so the schedule is built around
it.</p>


<h3>What a good quote includes</h3>

<p>A quote should say what you'll get, not only what it costs: the pieces and their formats, how
many rounds of changes, whether music and stock licenses are included and for which platforms,
subtitles and languages, and the delivery date. If something you need isn't on it, ask before you
agree, because adding it later always costs more than including it at the start.</p>


<h3>Getting a real number</h3>

<p>Tell me what the video is for, roughly how much footage you have, where it will run and when you
need it. That's enough for a quote. <a href="../../contact/">Get in touch</a> and I'll come back
with what it would cost.</p>
""",
    },
    {
        "slug": "freelance-video-editor-portugal",
        "image": "freelance-portugal",
        "image_alt": "Two people at laptops on floating purple islands, passing video frames "
                     "between them",
        "title": "Hiring a freelance video editor in Portugal",
        "excerpt": "How working with a freelance editor in Portugal works, what to check before you "
                   "hire one, and when a freelancer makes more sense than a production company.",
        "pt": {
            "title": "Contratar um editor de vídeo freelancer em Portugal",
            "excerpt": "Como funciona trabalhar com um editor de vídeo freelancer em Portugal, o "
                       "que verificar antes de contratar, e quando faz mais sentido do que uma "
                       "produtora.",
        "body": """
<p class="lede">Cada vez mais empresas em Portugal contratam um editor de vídeo freelancer em vez de
montarem uma equipa de vídeo ou passarem por uma produtora. Se está à procura de um, eis o que
envolve e o que convém verificar.</p>

<h3>Trabalhar à distância é o normal</h3>
<p>A edição não precisa de ninguém na mesma sala. O material chega por link de transferência ou
pasta partilhada, os cortes voltam como links privados de revisão, e as notas chegam com
timecodes. Estar no Porto, em Madrid, em Londres ou em Nova Iorque faz muito
pouca diferença. Portugal tem o mesmo fuso horário do Reino Unido, está uma hora atrás de Espanha,
e as manhãs na costa leste dos Estados Unidos coincidem com as tardes cá, por isso há sempre parte
do dia de trabalho em comum.</p>

<h3>Línguas</h3>
<p>Muitas empresas portuguesas precisam do mesmo vídeo em português e inglês, e muitas vezes em
espanhol para o mercado vizinho. Trabalho nas três, o que significa que as legendas e as versões
completas são feitas por quem montou o filme, e não enviadas para outro lado depois.</p>

<h3>O que verificar antes de contratar</h3>
<ul>
  <li><strong>Um <a href="../../#portfolio">portfólio</a> com trabalho parecido com o seu.</strong>
  Vídeo corporativo, redes sociais, documentário e publicidade são competências diferentes.</li>
  <li><strong>Um orçamento claro</strong>, com o que está incluído: rondas de alterações, versões,
  música.</li>
  <li><strong>Música e stock licenciados.</strong> Pergunte de onde vêm, porque a música sem
  licença é o que faz vídeos serem retirados.</li>
  <li><strong>Os formatos que vai receber.</strong> 16:9 para o site, vertical para Reels, quadrado
  para feeds, legendas gravadas na imagem ou em ficheiro.</li>
  <li><strong>Como funcionam as notas.</strong> Um link de revisão e um conjunto de notas por ronda
  mantêm tudo rápido.</li>
</ul>

<h3>Freelancer ou produtora</h3>
<p>Uma produtora faz sentido quando há uma filmagem para organizar, com equipa, locais e
equipamento. Se o material já existe, ou se o vídeo pode ser feito com stock e com o que a empresa
já tem, um editor freelancer costuma ser mais rápido e mais barato, porque paga a edição e não a
estrutura à volta dela. Muitas agências trabalham com editores freelancers exatamente por isso.</p>

<h3>Custo e prazos</h3>
<p>O preço depende do material, do que é preciso construir e de quantas versões precisa, não de
onde vive o editor. Escrevi à parte sobre <a href="../video-editing-cost/">o que faz variar o custo
de editar um vídeo</a>. Quanto a prazos, a montagem raramente é a parte lenta. As notas é que são,
por isso combinar antes de começar quem dá as notas, e em quanto tempo, faz mais diferença do que
qualquer outra coisa.</p>

<h3>Próximo passo</h3>
<p>Se está em Portugal, ou noutro país à procura de um editor cá, <a href="../../contact/">fale-me
do projeto</a> e respondo com o que seria preciso. Se trabalha numa agência,
<a href="../../agencies/">esta página</a> explica como trabalho com equipas.</p>
""",
        },
        "es": {
            "title": "Contratar un editor de vídeo freelance en Portugal",
            "excerpt": "Cómo funciona trabajar con un editor de vídeo freelance en Portugal, qué "
                       "comprobar antes de contratarlo, y cuándo tiene más sentido que una "
                       "productora.",
        "body": """
<p class="lede">Cada vez más empresas contratan a un editor de vídeo freelance en vez de montar un
equipo de vídeo o pasar por una productora, y Portugal es un buen sitio donde buscarlo. Esto es lo
que implica y lo que conviene comprobar.</p>

<h3>Trabajar a distancia es lo normal</h3>
<p>La edición no necesita a nadie en la misma sala. El material llega por un enlace de
transferencia o una carpeta compartida, los cortes vuelven como enlaces privados de revisión, y las
notas llegan con timecodes. Estar en Madrid, Barcelona, Londres o Nueva York cambia muy poco.
Portugal va una hora por detrás de España, y las mañanas en la costa este de Estados Unidos
coinciden con las tardes aquí, así que siempre hay parte de la jornada en común.</p>

<h3>Idiomas</h3>
<p>Muchas empresas necesitan el mismo vídeo en español e inglés, y a veces en portugués. Trabajo en
los tres, así que los subtítulos y las versiones completas los hace quien montó la pieza, en lugar
de mandarlos a otro sitio después.</p>

<h3>Qué comprobar antes de contratar</h3>
<ul>
  <li><strong>Un <a href="../../#portfolio">portafolio</a> con trabajos parecidos al tuyo.</strong>
  Vídeo corporativo, redes sociales, documental y publicidad son habilidades distintas.</li>
  <li><strong>Un presupuesto claro</strong>, con lo que incluye: rondas de cambios, versiones,
  música.</li>
  <li><strong>Música y stock con licencia.</strong> Pregunta de dónde salen, porque la música sin
  licencia es lo que hace que retiren los vídeos.</li>
  <li><strong>Los formatos que vas a recibir.</strong> 16:9 para la web, vertical para Reels,
  cuadrado para feeds, subtítulos incrustados o en archivo.</li>
  <li><strong>Cómo funcionan las notas.</strong> Un enlace de revisión y un solo conjunto de notas
  por ronda lo mantienen todo ágil.</li>
</ul>

<h3>Freelance o productora</h3>
<p>Una productora tiene sentido cuando hay un rodaje que organizar, con equipo, localizaciones y
material. Si el material ya existe, o si el vídeo se puede hacer con stock y con lo que la empresa
ya tiene, un editor freelance suele ser más rápido y más barato, porque pagas la edición y no la
estructura que la rodea. Muchas agencias trabajan con editores freelance justo por eso.</p>

<h3>Coste y plazos</h3>
<p>El precio depende del material, de lo que hay que construir y de cuántas versiones necesitas, no
de dónde vive el editor. He escrito aparte sobre <a href="../video-editing-cost/">qué hace variar
el coste de editar un vídeo</a>. En cuanto a plazos, el montaje rara vez es lo lento. Las notas sí,
así que acordar antes de empezar quién da las notas, y en cuánto tiempo, marca más diferencia que
cualquier otra cosa.</p>

<h3>Siguiente paso</h3>
<p>Estés en Portugal, en España o en otro país, <a href="../../contact/">cuéntame el proyecto</a> y
te digo qué haría falta. Si trabajas en una agencia, <a href="../../agencies/">esta página</a>
explica cómo trabajo con equipos.</p>
""",
        },
        "body": """
<p class="lede">More companies in Portugal now hire a freelance video editor instead of building a
video team or going through a production company. If you're looking for one, here's what it
involves and what to check.</p>


<h3>Working remotely is the normal way</h3>

<p>Editing doesn't need anyone in the same room. Footage arrives through a transfer link or a
shared drive, cuts go back as private review links, and notes come in with timecodes. Whether you're in Porto, Madrid, London or New York makes very little
difference. Portugal shares the UK's time zone and is an hour behind Spain, and mornings on the US
East Coast overlap with afternoons here, so there's always part of the working day in common.</p>


<h3>Languages</h3>

<p>Many companies in Portugal need the same video in Portuguese and English, and often in Spanish
for the neighboring market. I work in all three, so subtitles and full language versions are made
by the person who cut the film rather than sent somewhere else afterwards.</p>


<h3>What to check before you hire</h3>

<ul>
  <li><strong>A <a href="../../#portfolio">portfolio</a> with work like yours.</strong> Corporate,
  social, documentary and advertising are different skills.</li>

  <li><strong>A clear quote</strong>, with what's included: rounds of changes, versions,
  music.</li>

  <li><strong>Licensed music and stock.</strong> Ask where it comes from, because unlicensed music
  is what gets videos taken down.</li>

  <li><strong>The formats you'll get.</strong> 16:9 for your website, vertical for Reels, square for
  feeds, subtitles burned in or as files.</li>

  <li><strong>How feedback works.</strong> One review link and one set of notes per round keeps
  things moving.</li>

</ul>

<h3>Freelancer or production company</h3>

<p>A production company makes sense when there's a shoot to organize, with crew, locations and
equipment. If the footage already exists, or the video can be built from stock and material the
company already has, a freelance editor is usually faster and costs less, because you're paying for
the edit rather than the structure around it. Plenty of agencies work with freelance editors for
exactly that reason.</p>


<h3>Cost and timing</h3>

<p>The price depends on the footage, what has to be built and how many versions you need, not on
where the editor lives. I've written separately about <a href="../video-editing-cost/">what moves
the cost of a video edit</a>. On timing, the edit itself is rarely the slow part. Feedback is, so
agreeing before you start on who gives notes, and how quickly, makes more difference than anything
else.</p>


<h3>Next step</h3>

<p>Whether you're in Portugal or abroad and looking for an editor here, <a href="../../contact/">tell
me about the project</a> and I'll come back with what it would take. If you're at an agency,
<a href="../../agencies/">this page</a> explains how I work with teams.</p>
""",
    },
    {
        "slug": "ai-video-needs-an-editor",
        "image": "ai-edit",
        "image_alt": "Scattered purple film frames of landscapes flowing into an editing timeline "
                     "with a playhead",
        "title": "AI can make the shots. It can't make the video",
        "excerpt": "Almost every day someone gets in touch after trying to make their video with AI. "
                   "Where it stalls, where it helps, and why a good ad is more than footage that "
                   "looks real.",
        "pt": {
            "title": "A IA faz os planos. Não faz o vídeo",
            "excerpt": "Quase todos os dias alguém me contacta depois de tentar fazer o vídeo com "
                       "IA. Onde emperra, onde ajuda, e porque é que um bom anúncio é mais do que "
                       "imagens com ar real.",
        "body": """
<p class="lede">Quase todos os dias recebo uma mensagem de alguém que tentou primeiro fazer o vídeo
com IA. Uns passaram um fim de semana a escrever prompts e nunca chegaram a um vídeo acabado.
Outros chegaram, e não gostaram do resultado.</p>
<p>Não acho que tenham feito mal em tentar. As ferramentas impressionam, e eu também as uso. Mas as
mensagens descrevem quase sempre o mesmo problema, e não é o que as pessoas esperam.</p>

<h3>Mesmo quando parece real, não funciona</h3>
<p>A maior parte do que me mandam é lixo gerado por IA: caras que mudam de plano para plano, mãos
com dedos a mais, texto que se desfaz em rabiscos, tudo com o mesmo brilho de plástico. É esse o
ponto de partida habitual.</p>
<p>No melhor dos casos, as imagens parecem realistas plano a plano. A luz é boa, as caras aguentam,
o produto está lá. Mas veja-se do princípio ao fim e continua a não acontecer nada. Não há razão para continuar
a ver depois dos primeiros três segundos, a mensagem chega tarde ou não chega, e o fim limita-se a
parar.</p>
<p>Parecer realista nunca foi o que fez um vídeo bom. Um anúncio funciona pelo que fica de fora, pelo
que vem primeiro, pelo tempo que se segura um plano e pelo sítio onde a música muda. São decisões
de montagem. Um gerador dá-lhe um plano bonito. Não faz ideia se esse plano pertence ao seu vídeo,
nem onde.</p>

<h3>Porque é que horas de prompts não chegam lá</h3>
<p>Escrever prompts é uma forma lenta de montar. Cada tentativa sai um pouco diferente, por isso não
dá para ajustar uma coisa e manter o resto. Uma mão muda, um logótipo derrete, alguém que estava
de casaco azul aparece de verde. Corrige um plano e perde outro.</p>
<p>Numa timeline consigo mudar um corte em quatro frames, trocar uma take, mover a música meio
tempo. Esse controlo é o trabalho todo, e é para isso que serve um programa de edição como o
Premiere, o DaVinci Resolve ou o After Effects. Uma caixa de texto não o dá.</p>

<h3>Como eu uso a IA</h3>
<p>Uso-a onde poupa tempo sem decidir nada: limpar áudio, transcrever entrevistas, prolongar um
fundo, gerar um plano que nunca foi filmado quando o stock não o tem.</p>
<p>A diferença é que a uso dentro de uma montagem. Sei do que o vídeo precisa antes de gerar o que
quer que seja, por isso peço um plano concreto em vez de um filme inteiro, e quando sai mal corrijo
na timeline em vez de recomeçar. É saber montar que torna a ferramenta útil.</p>

<h3>Se já tentou</h3>
<p>Mande-me o que tem. Os planos gerados, os prompts que ficaram perto, a versão de que não gosta.
Muitas vezes há bom material ali dentro que só ainda não foi montado, e é mais rápido partir dele
do que começar de novo.</p>
<p>Se ainda não começou, diga-me para que é o vídeo e onde vai passar. Isso decide mais do que
qualquer ferramenta. <a href="../../contact/">Fale comigo</a> e eu digo-lhe o que vale a pena gerar
e o que não vale.</p>
""",
        },
        "es": {
            "title": "La IA hace los planos. No hace el vídeo",
            "excerpt": "Casi todos los días alguien me escribe después de intentar hacer su vídeo "
                       "con IA. Dónde se atasca, dónde ayuda, y por qué un buen anuncio es más que "
                       "imágenes que parecen reales.",
        "body": """
<p class="lede">Casi todos los días me llega un mensaje de alguien que intentó primero hacer su
vídeo con IA. Algunos pasaron un fin de semana escribiendo prompts y nunca llegaron a un vídeo
terminado. Otros llegaron, y no les gustó el resultado.</p>
<p>No creo que se equivocaran al intentarlo. Las herramientas impresionan, y yo también las uso.
Pero los mensajes describen casi siempre el mismo problema, y no es el que la gente espera.</p>

<h3>Aunque parezca real, no funciona</h3>
<p>Casi todo lo que me mandan es basura generada por IA: caras que cambian de un plano a otro,
manos con dedos de más, textos que se deshacen en garabatos, todo con el mismo brillo de plástico.
Ese es el punto de partida habitual.</p>
<p>En el mejor de los casos, las imágenes parecen realistas plano a plano. La luz es buena, las
caras aguantan, el producto está ahí. Pero míralo de principio a fin y sigue sin pasar nada. No hay motivo para seguir mirando
después de los tres primeros segundos, el mensaje llega tarde o no llega, y el final simplemente
se para.</p>
<p>Parecer realista nunca fue lo que hizo bueno a un vídeo. Un anuncio funciona por lo que se deja
fuera, por lo que va primero, por cuánto se sostiene un plano y por dónde cambia la música. Son
decisiones de montaje. Un generador te da un plano bonito. No tiene ni idea de si ese plano
pertenece a tu vídeo, ni de dónde.</p>

<h3>Por qué horas de prompts no llegan</h3>
<p>Escribir prompts es una forma lenta de montar. Cada intento sale un poco distinto, así que no
puedes ajustar una cosa y mantener el resto. Una mano cambia, un logotipo se derrite, alguien que
llevaba chaqueta azul aparece de verde. Arreglas un plano y pierdes otro.</p>
<p>En una línea de tiempo puedo mover un corte cuatro fotogramas, cambiar una toma, desplazar la
música medio tiempo. Ese control es todo el trabajo, y es para lo que sirve un programa de edición
como Premiere, DaVinci Resolve o After Effects. Una caja de texto no te lo da.</p>

<h3>Cómo uso yo la IA</h3>
<p>La uso donde ahorra tiempo sin decidir nada: limpiar audio, transcribir entrevistas, alargar un
fondo, generar un plano que nunca se rodó cuando el stock no lo tiene.</p>
<p>La diferencia es que la uso dentro de un montaje. Sé lo que necesita el vídeo antes de generar
nada, así que pido un plano concreto en lugar de una película entera, y cuando sale mal lo arreglo
en la línea de tiempo en vez de empezar de cero. Saber montar es lo que hace útil la
herramienta.</p>

<h3>Si ya lo has intentado</h3>
<p>Mándame lo que tengas. Los planos generados, los prompts que se acercaron, la versión que no te
gusta. Muchas veces hay buen material ahí dentro que simplemente no se ha montado aún, y es más
rápido partir de él que empezar de nuevo.</p>
<p>Si aún no has empezado, cuéntame para qué es el vídeo y dónde se va a ver. Eso decide más que
cualquier herramienta. <a href="../../contact/">Escríbeme</a> y te digo qué merece la pena generar
y qué no.</p>
""",
        },
        "body": """
<p class="lede">Almost every day I get a message from someone who tried to make their video with AI
first. Some spent a weekend writing prompts and never got to a finished video. Others got one, and
didn't like it.</p>

<p>I don't think they were wrong to try. The tools are impressive, and I use them myself. But the
messages nearly always describe the same problem, and it isn't the one people expect.</p>


<h3>Even when it looks real, it doesn't work</h3>

<p>Most of what people send me is AI slop: faces that drift between shots, hands with too many
fingers, text that melts into nonsense, everything with the same plastic sheen. That's the usual
starting point.</p>

<p>The best case is footage that looks realistic shot by shot. The light is good, the faces hold,
the product is there. Watch it from start to finish and still nothing happens. There's no reason to keep
watching after the first three seconds, the message arrives late or not at all, and the ending
just stops.</p>

<p>Looking realistic was never what made a video good. An ad works because of what's left out, what
comes first, how long a shot is held and where the music turns. Those are editing decisions. A
generator can give you a beautiful shot. It has no idea whether that shot belongs in your video,
or where.</p>


<h3>Why hours of prompts don't get there</h3>

<p>Prompting is a slow way to edit. Every attempt comes back slightly different, so you can't adjust
one thing and keep the rest. A hand changes, a logo melts, someone who was wearing a blue jacket is
now in green. You fix one shot and lose another.</p>

<p>In a timeline I can move a cut by four frames, swap one take, shift the music half a beat. That
control is the whole job, and it's what editing software like Premiere, DaVinci Resolve or After
Effects is for. A text box doesn't give you it.</p>


<h3>How I use AI</h3>

<p>I use it where it saves time without deciding anything: cleaning up audio, transcribing
interviews, extending a background, generating a shot that was never filmed when stock doesn't
have it.</p>

<p>The difference is that I'm using it inside an edit. I know what the video needs before I
generate anything, so I ask for one specific shot rather than a whole film, and when it comes back
wrong I fix it in the timeline instead of starting over. Knowing how to cut is what makes the tool
useful.</p>


<h3>If you've already tried</h3>

<p>Send me what you have. The generated clips, the prompts that got close, the version you're
unhappy with. There's often good material in there that just hasn't been cut yet, and it's quicker
to build from it than to start again.</p>

<p>If you haven't started, tell me what the video is for and where it will run. That decides more
than any tool will. <a href="../../contact/">Get in touch</a> and I'll tell you what's worth
generating and what isn't.</p>
""",
    },
    {
        "slug": "what-to-send-your-editor",
        "image": "what-to-send",
        "image_alt": "A purple set of drawers holding film strips, a waveform, music, "
                     "stills and color swatches",
        "title": "What to send me so the first cut is close",
        "excerpt": "Most of what slows an edit down is decided before the files are opened. What "
                   "to send, what to send originals of, and what you don't need to find at all.",
        "pt": {
            "title": "O que me mandar para o primeiro corte ficar perto",
            "excerpt": "A maior parte do que atrasa uma montagem decide-se antes de os ficheiros "
                       "serem abertos. O que mandar, de que é preciso mandar originais, e o que "
                       "não precisa de procurar.",
        "body": """
<p class="lede">A maior parte do que atrasa uma montagem decide-se antes de eu abrir os ficheiros.
Depende do que chegou.</p>

<h3>Para que serve</h3>
<p>Onde vai passar e que duração tem de ter moldam a montagem mais do que o material. Um filme de
noventa segundos para o site e um corte de quinze para redes sociais começam de maneira diferente,
por isso, se precisa dos dois, diga-o logo. Se ainda não sabe a duração, diga isso também.</p>
<p>Há duas coisas que costumam ficar de fora: se tem de funcionar sem som, como a maior parte dos
feeds e dos ecrãs de feiras, e em que línguas precisa dele. São baratas de planear e incómodas de
acrescentar depois.</p>

<h3>Mande tudo</h3>
<p>É tentador mandar só as takes de que gostou. As partes de que preciso são muitas vezes as que
cortaria: o segundo antes de alguém falar, a pausa em que baixa os olhos, o b-roll aborrecido que
salva uma transição. Mande o cartão todo. O volume não me incomoda.</p>

<h3>Originais, não exportações</h3>
<p>Mande os ficheiros como saíram da câmara, não uma cópia comprimida nem algo que tenha passado
pelo WhatsApp. Cada exportação deita dados fora, e isso nota-se quando o plano é tratado na cor,
abrandado ou cortado na vertical. Se só existir uma cópia comprimida, dá para trabalhar. Basta
dizer-mo cedo.</p>

<h3>Áudio e câmaras</h3>
<p>Se alguém usou microfone de lapela ou houve boom, esse áudio costuma estar num ficheiro à parte.
Mande-o, porque o diálogo é o que o público perdoa menos. Se esteve mais do que uma câmara a gravar,
mande todas sem cortes. Sincronizo-as pelo som que se sobrepõe, e os clips aparados tornam isso um
trabalho manual.</p>

<h3>Coisas da marca</h3>
<ul>
  <li><strong>Um logótipo vetorial</strong>: SVG, AI ou EPS, não um PNG tirado do site.</li>
  <li><strong>Fontes e cores</strong>, ou o manual de marca, se existir.</li>
  <li><strong>Duas ou três referências</strong>, com uma frase sobre o que gosta em cada uma. Um
  estilo que não quer é igualmente útil.</li>
</ul>

<h3>A música e o stock são comigo</h3>
<p>Não precisa de encontrar nem de comprar uma faixa. Trabalho com bibliotecas premium pagas, por
isso a procura e a licença são do meu lado. Uma direção chega: "calma, sem voz, nada corporativo"
já serve. Se já comprou uma faixa de que gosta, mande a licença, porque pode não cobrir as versões
para redes sociais.</p>
<p>Faltarem planos também não tem de atrasar nada. Licencio stock nas mesmas bibliotecas, por isso
diga-me o que falta em vez de esperar que passe a existir.</p>

<h3>Uma pessoa aprova</h3>
<p>Um nome com a palavra final, ou um grupo que manda as notas em conjunto. Cinco pessoas a
responder em separado, cada uma a uma versão diferente, é o que acrescenta dias.</p>
<p>Mande o resto e o primeiro corte vai ficar perto o suficiente para falarmos a sério.</p>
""",
        },
        "es": {
            "title": "Qué enviarme para que el primer corte se acerque",
            "excerpt": "Casi todo lo que retrasa un montaje se decide antes de abrir los archivos. "
                       "Qué enviar, de qué hacen falta originales, y qué no necesitas buscar.",
        "body": """
<p class="lede">Casi todo lo que retrasa un montaje se decide antes de que abra los archivos.
Depende de lo que haya llegado.</p>

<h3>Para qué es</h3>
<p>Dónde se va a ver y cuánto tiene que durar dan forma al montaje más que el material. Una pieza de
noventa segundos para tu web y un corte de quince para redes empiezan de forma distinta, así que, si
necesitas las dos, dilo desde el principio. Si aún no sabes la duración, dilo también.</p>
<p>Hay dos cosas que suelen quedar fuera: si tiene que funcionar sin sonido, como casi todos los
feeds y las pantallas de ferias, y en qué idiomas lo necesitas. Son baratas de planificar e
incómodas de añadir después.</p>

<h3>Mándalo todo</h3>
<p>Es tentador mandar solo las tomas que te gustaron. Las partes que necesito suelen ser las que
cortarías: el segundo antes de que alguien hable, la pausa en la que baja la mirada, el b-roll
aburrido que salva una transición. Manda la tarjeta entera. El volumen no me molesta.</p>

<h3>Originales, no exportaciones</h3>
<p>Manda los archivos tal como salieron de la cámara, no una copia comprimida ni algo que haya
pasado por WhatsApp. Cada exportación tira datos, y se nota cuando el plano se etalona, se ralentiza
o se recorta en vertical. Si solo existe una copia comprimida, se puede trabajar. Solo dímelo
pronto.</p>

<h3>Audio y cámaras</h3>
<p>Si alguien llevó micrófono de solapa o hubo pértiga, ese audio suele estar en un archivo aparte.
Mándalo, porque el diálogo es lo que menos perdona el público. Si grababa más de una cámara, mándalas
todas sin recortar. Las sincronizo por el sonido que se solapa, y los clips recortados lo convierten
en un trabajo manual.</p>

<h3>Cosas de marca</h3>
<ul>
  <li><strong>Un logotipo vectorial</strong>: SVG, AI o EPS, no un PNG sacado de la web.</li>
  <li><strong>Tipografías y colores</strong>, o el manual de marca si existe.</li>
  <li><strong>Dos o tres referencias</strong>, con una frase sobre qué te gusta de cada una. Un
  estilo que no quieres es igual de útil.</li>
</ul>

<h3>La música y el stock son cosa mía</h3>
<p>No necesitas buscar ni comprar una pista. Trabajo con bibliotecas premium de pago, así que la
búsqueda y la licencia corren de mi parte. Basta con una dirección: "tranquila, sin voz, nada
corporativo" ya sirve. Si ya compraste una pista que te gusta, manda la licencia, porque puede no
cubrir las versiones para redes.</p>
<p>Que falten planos tampoco tiene por qué retrasar nada. Licencio stock en las mismas bibliotecas,
así que dime qué falta en lugar de esperar a que exista.</p>

<h3>Una persona aprueba</h3>
<p>Un nombre con la última palabra, o un grupo que manda las notas juntas. Cinco personas
respondiendo por separado, cada una a una versión distinta, es lo que añade días.</p>
<p>Manda el resto y el primer corte estará lo bastante cerca como para hablar de él en serio.</p>
""",
        },
        "body": """
<p class="lede">Most of what slows an edit down is decided before I open the files. It comes down to
what arrived.</p>


<h3>What it's for</h3>

<p>Where it runs and how long it has to be shape the edit more than the footage does. A
ninety-second homepage film and a fifteen-second social cut open differently, so if you need both,
say so at the start. If you don't know the length yet, say that too.</p>

<p>Two things usually get left out of briefs: whether it has to work with no sound, as most feeds and
trade show screens do, and which languages you need. Both are cheap to plan and awkward to add
later.</p>


<h3>Send everything</h3>

<p>It's tempting to send only the takes you liked. The parts I need are often the ones you'd cut:
the second before someone speaks, the pause where they look down, the boring b-roll that saves a
transition. Send the whole card. I don't mind the volume.</p>


<h3>Originals, not exports</h3>

<p>Send the files as they came off the camera, not a compressed copy or something that's been
through WhatsApp. Every export throws away data, and it shows once a shot is graded, slowed down or
cropped vertical. If a compressed copy is all there is, that's workable. Just tell me early.</p>


<h3>Audio and cameras</h3>

<p>If anyone wore a lav mic or there was a boom, that audio is usually a separate file. Send it,
because dialogue is what viewers forgive least. If more than one camera was running, send all of
them untrimmed. I sync them by their overlapping sound, and trimmed clips turn that into a manual
job.</p>


<h3>Brand things</h3>

<ul>
  <li><strong>A vector logo</strong>: SVG, AI or EPS, not a PNG pulled off the website.</li>

  <li><strong>Fonts and colors</strong>, or the brand guide if there is one.</li>

  <li><strong>Two or three references</strong>, with a sentence on what you like in each. A style
  you don't want is just as useful.</li>

</ul>

<h3>Music and stock are mine</h3>

<p>You don't need to find or buy a track. I work from paid premium libraries, so the searching and
the license are on my side. A direction is enough: "calm, no vocals, nothing corporate" works. If
you've already bought a track you love, send the license, because it may not cover the social
versions.</p>

<p>Missing shots don't need to hold anything up either. I license stock from the same libraries, so
tell me what's missing rather than waiting until it exists.</p>


<h3>One person signs off</h3>

<p>One name with final say, or a group that sends its notes together. Five people replying
separately, each to a different version, is what adds days.</p>

<p>Send the rest and the first cut will be close enough to talk about properly.</p>
""",
    },
    {
        "slug": "brand-video-package",
        "image": "one-campaign",
        "image_alt": "An editing timeline in purple with clips and a waveform, "
                     "beside film frames and a color wheel",
        "title": "One campaign, every platform: commission it all at once",
        "excerpt": "A campaign that runs on several platforms works better commissioned as one job. "
                   "Why separate commissions drift, and the formats that get forgotten in the "
                   "brief.",
        "pt": {
            "title": "Uma campanha, várias plataformas: encomende tudo de uma vez",
            "excerpt": "Uma campanha que corre em várias plataformas funciona melhor encomendada "
                       "como um só trabalho. Porque é que as encomendas separadas se desviam, e os "
                       "formatos que ficam esquecidos no briefing.",
        "body": """
<p class="lede">A mesma campanha tem agora de funcionar no seu site, num feed do LinkedIn, como reel
vertical e, às vezes, num ecrã sem som numa feira. São filmes diferentes. O erro é encomendá-los
como trabalhos diferentes.</p>

<h3>Como as encomendas separadas se desviam</h3>
<p>Encomendadas uma de cada vez, as peças deixam de parecer a mesma campanha. A cor está um pouco
mais quente no segundo lote, porque foi feita meses depois noutro monitor. Os títulos usam um tipo
de letra que não é bem o da marca. Os reels têm outra música, porque a primeira licença cobria um
filme só.</p>
<p>Ninguém sabe dizer o que está mal. Só não se ligam as peças umas às outras, e cada uma tem de o
apresentar do zero. Uma campanha pega pela repetição, e isso só funciona se as pessoas reconhecerem
a segunda peça como parte da primeira.</p>

<h3>O mesmo aspeto, filmes diferentes</h3>
<p>O outro erro comum é cortar as versões curtas a partir da longa. A peça de quinze segundos passa
a ser a de noventa sem o meio, e quem viu uma viu todas.</p>
<p>As peças devem partilhar a cor, a tipografia, a música e o ritmo, para que se perceba que é sua
antes de aparecer o logótipo. O que mostram deve mudar. Uma abre com a fundadora, outra é o produto
a ser usado, sem palavras, outra são trinta segundos de processo.</p>

<h3>O que tem de ficar decidido no início</h3>
<ul>
  <li><strong>Uma cor</strong> e um conjunto de referências.</li>
  <li><strong>Uma licença de música</strong> que cubra todos os cortes. Trato eu disso, mas preciso
  da lista completa de peças quando escolho a faixa.</li>
  <li><strong>Um conjunto de títulos</strong> e animação de logótipo, feitos uma vez e
  reaproveitados.</li>
  <li><strong>Material filmado a saber que vem aí a vertical.</strong> Um corte 9:16 perde cerca de
  60% de um enquadramento 16:9, sobretudo dos lados. Consigo reenquadrar plano a plano, mas custa um
  dia e continua a parecer salvo à última hora.</li>
</ul>

<h3>O que sai de um só trabalho</h3>
<ul>
  <li><strong>O filme de marca</strong>, de 60 a 120 segundos</li>
  <li><strong>Um trailer</strong>, de 30 a 45 segundos, que se aguenta sozinho</li>
  <li><strong>Um teaser</strong>, de 10 a 15 segundos</li>
  <li><strong>Três a seis reels</strong>, verticais e legendados para ver sem som</li>
  <li><strong>Um corte quadrado</strong> para os feeds que ainda o preferem</li>
</ul>
<p>Há mais dois que saem quase de graça e costumam ser esquecidos: um corte sem som para ecrãs de
eventos, e versões em português, inglês e espanhol. Feitos junto com o original são pouca coisa.
Feitos um ano depois obrigam a reabrir um projeto de que já ninguém se lembra.</p>

<h3>A versão curta</h3>
<p>Se o vídeo só vai viver no seu site, encomende um filme. Se vai correr em várias plataformas,
encomende a campanha inteira de uma vez. O que a mantém coesa escolhe-se no início e não se
acrescenta no fim.</p>
<p>Se está a planear alguma coisa, <a href="../../contact/">diga-me o que tem em mente</a> e eu
digo-lhe o que pedir. O resto é <a href="../../services/">comigo</a>.</p>
""",
        },
        "es": {
            "title": "Una campaña, todas las plataformas: encárgalo todo de una vez",
            "excerpt": "Una campaña que corre en varias plataformas funciona mejor encargada como "
                       "un solo trabajo. Por qué se desvían los encargos separados, y los formatos "
                       "que se olvidan en el briefing.",
        "body": """
<p class="lede">La misma campaña tiene que funcionar ahora en tu web, en un feed de LinkedIn, como
reel vertical y, a veces, en una pantalla sin sonido de una feria. Son películas distintas. El error
es encargarlas como trabajos distintos.</p>

<h3>Cómo se desvían los encargos separados</h3>
<p>Pedidas de una en una, las piezas dejan de parecer una sola campaña. El etalonaje está algo más
cálido en el segundo lote, porque se hizo meses después en otro monitor. Los títulos usan una
tipografía que no es del todo la de la marca. Los reels llevan otra música, porque la primera
licencia cubría una sola película.</p>
<p>Nadie sabe decir qué falla. Simplemente no se conectan las piezas entre sí, y cada una tiene que
presentarte desde cero. Una campaña cala por repetición, y eso solo funciona si la gente reconoce
la segunda pieza como parte de la primera.</p>

<h3>El mismo aspecto, películas distintas</h3>
<p>El otro error habitual es recortar las versiones cortas a partir de la larga. La pieza de quince
segundos acaba siendo la de noventa sin la parte de en medio, y quien ha visto una las ha visto
todas.</p>
<p>Las piezas deben compartir etalonaje, tipografía, música y ritmo, para que se sepa que eres tú
antes de que aparezca el logotipo. Lo que muestran debe cambiar. Una abre con la fundadora, otra es
el producto en uso, sin palabras, otra son treinta segundos de proceso.</p>

<h3>Lo que hay que decidir al principio</h3>
<ul>
  <li><strong>Un etalonaje</strong> y un conjunto de referencias.</li>
  <li><strong>Una licencia de música</strong> que cubra todos los cortes. Me encargo yo, pero
  necesito la lista completa de piezas cuando elijo la pista.</li>
  <li><strong>Un conjunto de títulos</strong> y animación de logotipo, hechos una vez y
  reutilizados.</li>
  <li><strong>Material rodado sabiendo que viene el vertical.</strong> Un recorte 9:16 pierde cerca
  del 60% de un encuadre 16:9, sobre todo por los lados. Puedo reencuadrar plano a plano, pero cuesta
  un día y sigue pareciendo un rescate.</li>
</ul>

<h3>Lo que sale de un solo trabajo</h3>
<ul>
  <li><strong>La película de marca</strong>, de 60 a 120 segundos</li>
  <li><strong>Un tráiler</strong>, de 30 a 45 segundos, que se sostiene solo</li>
  <li><strong>Un teaser</strong>, de 10 a 15 segundos</li>
  <li><strong>De tres a seis reels</strong>, verticales y subtitulados para verse sin sonido</li>
  <li><strong>Un corte cuadrado</strong> para los feeds que aún lo prefieren</li>
</ul>
<p>Hay dos más que salen casi gratis y suelen olvidarse: un corte sin sonido para pantallas de
eventos, y versiones en español, inglés y portugués. Hechas junto al original son poca cosa. Hechas
un año después obligan a reabrir un proyecto que ya nadie recuerda.</p>

<h3>La versión corta</h3>
<p>Si el vídeo solo va a vivir en tu web, encarga una película. Si va a correr en varias
plataformas, encarga la campaña entera de una vez. Lo que la mantiene unida se elige al principio y
no se puede añadir al final.</p>
<p>Si estás planeando algo, <a href="../../contact/">cuéntame qué tienes en mente</a> y te digo qué
pedir. El resto es <a href="../../services/">cosa mía</a>.</p>
""",
        },
        "body": """
<p class="lede">The same campaign now has to work on your homepage, in a LinkedIn feed, as a vertical
reel and sometimes on a silent screen at a trade show. Those are different films. The mistake is
commissioning them as different jobs.</p>


<h3>How separate commissions drift</h3>

<p>Ordered one at a time, the pieces stop looking like one campaign. The grade is a little warmer in
the second batch, because it was done months later on another monitor. The titles use a typeface
that isn't quite the brand's. The reels have different music, because the first license only
covered one film.</p>

<p>Nobody can say what's wrong. They just don't connect the pieces, so each one has to introduce you
from scratch. A campaign sticks through repetition, and that only works if people recognize the
second piece as part of the first.</p>


<h3>The same look, different films</h3>

<p>The other common mistake is cutting the short versions down from the long one. The
fifteen-second piece becomes the ninety-second one without its middle, and anyone who has seen one
has seen them all.</p>

<p>The pieces should share a grade, typography, music and rhythm, so people know it's you before the
logo appears. What they show should change. One opens on the founder, one is the product in use
with no words, one is thirty seconds of process.</p>


<h3>What has to be decided at the start</h3>

<ul>
  <li><strong>One grade</strong> and one set of references.</li>

  <li><strong>One music license</strong> covering every cut. I handle it, but I need the full list
  of pieces when I choose the track.</li>

  <li><strong>One set of titles</strong> and logo animation, built once and reused.</li>

  <li><strong>Footage shot knowing vertical is coming.</strong> A 9:16 crop loses about 60% of a
  16:9 frame, mostly from the sides. I can reframe shot by shot, but it costs a day and still looks
  rescued.</li>

</ul>

<h3>What you get from one job</h3>

<ul>
  <li><strong>The brand film</strong>, 60 to 120 seconds</li>

  <li><strong>A trailer</strong>, 30 to 45 seconds, that stands on its own</li>

  <li><strong>A teaser</strong>, 10 to 15 seconds</li>

  <li><strong>Three to six reels</strong>, vertical and subtitled for sound off</li>

  <li><strong>A square cut</strong> for feeds that still prefer it</li>

</ul>
<p>Two more come almost free and usually get forgotten: a silent cut for event screens, and versions
in English, Portuguese and Spanish. Done alongside the original they're small. Done a year later
they mean reopening a project nobody remembers.</p>


<h3>The short version</h3>

<p>If the video only lives on your website, buy one film. If it will run across platforms,
commission the whole campaign at once. The things that hold it together are chosen at the start
and can't be added at the end.</p>

<p>If you're planning something, <a href="../../contact/">tell me what you have in mind</a> and I'll
tell you what to ask for. The rest is <a href="../../services/">my department</a>.</p>
""",
    },
]

PAGE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} - Catarina Fidalgo</title>
<meta name="description" content="{excerpt}">
<link rel="canonical" href="{canonical}">
{alts}
<link rel="icon" href="/favicon.ico?v=3" sizes="any">
<!-- Exact sizes for every surface that asks, so nothing is scaled: 16 and 32
     are the tab at 1x and 2x, which is where a resized 96 looked soft. -->
<link rel="icon" href="/assets/favicon-16.v3.png" type="image/png" sizes="16x16">
<link rel="icon" href="/assets/favicon-32.v3.png" type="image/png" sizes="32x32">
<link rel="icon" href="/assets/favicon-48.v3.png" type="image/png" sizes="48x48">
<link rel="icon" href="/assets/favicon-96.v3.png" type="image/png" sizes="96x96">
<link rel="icon" href="/assets/favicon-192.v3.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.v3.png">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{excerpt}">
<meta property="og:url" content="{canonical}">
{og_image}
<link rel="stylesheet" href="{root}assets/site.css?v=cd5">

<!-- Google Analytics (GA4), behind consent. It also measures Google Ads
     conversions (generate_lead, imported into Ads). Analytics sets a cookie,
     so under EU law it may not run until the visitor agrees. Nothing here loads until consent is stored: no script is fetched,
     no cookie is written, no request reaches Google. Declining is remembered
     too, so the bar is not shown again.
     The choice lives in localStorage, not a cookie - storing a consent record
     in a cookie you have not yet been allowed to set is its own problem. -->
<script>
  (function () {{
    var GA_ID = "G-DS7JJYXNM5";
    var KEY = "cm-consent";

    function load() {{
      if (!/^G-[A-Z0-9]+$/.test(GA_ID) || window.__gaLoaded) return;
      window.__gaLoaded = true;
      var s = document.createElement("script");
      s.async = true;
      s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
      document.head.appendChild(s);
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () {{ window.dataLayer.push(arguments); }};
      // Consent Mode v2. This only runs after the visitor said yes, so
      // the state is "granted" from the first call. Google Ads in the EU
      // needs ad_user_data and ad_personalization stated explicitly, or it
      // will not count conversions. Personalisation stays denied: ads are
      // measured, never used to follow anyone around the web.
      window.gtag("consent", "default", {{
        analytics_storage: "granted",
        ad_storage: "granted",
        ad_user_data: "granted",
        ad_personalization: "denied"
      }});
      window.gtag("js", new Date());
      window.gtag("config", GA_ID, {{ anonymize_ip: true }});
    }}

    function stored() {{
      try {{ return localStorage.getItem(KEY); }} catch (e) {{ return null; }}
    }}

    // Exposed so the bar and the privacy page can call them.
    window.setConsent = function (yes) {{
      try {{ localStorage.setItem(KEY, yes ? "granted" : "denied"); }} catch (e) {{}}
      var bar = document.getElementById("cookieBar");
      if (bar) bar.hidden = true;
      if (yes) load();
      else if (window.__gaLoaded && window.gtag) {{
        // Withdrawn after it had loaded: stop it for the rest of this page.
        window.gtag("consent", "update", {{
          analytics_storage: "denied",
          ad_storage: "denied",
          ad_user_data: "denied",
          ad_personalization: "denied"
        }});
      }}
    }};

    window.resetConsent = function () {{
      try {{ localStorage.removeItem(KEY); }} catch (e) {{}}
      var bar = document.getElementById("cookieBar");
      if (bar) bar.hidden = false;
    }};

    if (stored() === "granted") load();

    // Show the bar only when no choice has been made yet.
    document.addEventListener("DOMContentLoaded", function () {{
      if (stored()) return;
      var bar = document.getElementById("cookieBar");
      if (bar) bar.hidden = false;
    }});
  }})();
</script>
<script>
  /* Applied before the page paints, so a dark-theme visitor never sees a
     white flash. An explicit choice is remembered; otherwise the system
     setting decides and nothing is stamped on the element. */
  (function () {{
    // Browsers remember where you were on a page and put you back there on
    // your next visit. For a one-screen page that means arriving halfway down
    // the contact form with the heading already scrolled past. Turn it off and
    // start at the top unless the URL actually asks for a section.
    if ("scrollRestoration" in history) history.scrollRestoration = "manual";
    if (!location.hash) window.scrollTo(0, 0);
    try {{
      var t = localStorage.getItem("cm-theme");
      if (t === "dark" || t === "light") document.documentElement.setAttribute("data-theme", t);
    }} catch (e) {{}}
    window.toggleTheme = function () {{
      var el = document.documentElement, cur = el.getAttribute("data-theme");
      if (!cur) {{
        cur = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
      }}
      var next = cur === "dark" ? "light" : "dark";
      el.setAttribute("data-theme", next);
      try {{ localStorage.setItem("cm-theme", next); }} catch (e) {{}}
    }};
  }})();
</script>
<script>
  (function () {{
  }})();
</script>
</head>
<body>
{header}
{main}
{footer}
</body>
</html>
"""

def header(root, lang, other):
    """Blog chrome. `other` is the URL of this page in the other language, or
    None when it has not been translated - in which case the switcher points
    at that language's blog index rather than a page that does not exist."""
    nav = NAV[lang]
    pre = "" if lang == "en" else lang + "/"
    # One entry per language the blog is published in. `other` is this page in
    # another language when it exists; anything else falls back to that
    # language's index rather than a URL that is not there.
    def href(code):
        if code == lang:
            return None
        if other and ("/%s/blog/" % code in other or (code == "en" and "/blog/" in other
                                                      and "/pt/" not in other and "/es/" not in other)):
            return other
        return root + ("blog/" if code == "en" else "%s/blog/" % code)
    bits = []
    for code in ("en",) + LANGS:
        label = code.upper()
        h = href(code)
        bits.append('<span class="lang-current" aria-current="true">%s</span>' % label if h is None
                    else '<a href="%s">%s</a>' % (h, label))
    switch = "".join(bits)
    return f"""  <div class="lang-bar">
    <div class="container">
      <div class="lang-switch" aria-label="Language">{switch}</div>
      <button class="theme-toggle" type="button" onclick="toggleTheme()"
              aria-label="Light or dark" title="Light or dark">
        <svg class="icon-light" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.2 5.2l1.4 1.4M17.4 17.4l1.4 1.4M18.8 5.2l-1.4 1.4M6.6 17.4l-1.4 1.4"/></svg>
        <svg class="icon-dark" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8.2 8.2 0 0 1 9.5 4a8.3 8.3 0 1 0 10.5 10.5z"/></svg>
      </button>
    </div>
  </div>
  <div class="container">
    <header class="site">
      <div class="brand-block">
        <div class="brand">Catarina <i>Fidalgo</i>
      </div>
        <span class="brand-tag">{nav['tag']}</span>
      </div>
      <nav class="main" id="siteNav">
        <a href="{root}{pre}">{nav['home']}</a>
        <a href="{root}{pre}#portfolio">{nav['portfolio']}</a>
        <a href="{root}{pre}about/">{nav['about']}</a>
        <a href="{root}{pre}services/">{nav['services']}</a>
        <a href="{root}{pre}agencies/">{nav['agencies']}</a>
        <a href="{root}{pre}blog/" class="active">{nav['blog']}</a>
        <a href="{root}{pre}contact/">{nav['contact']}</a>
      </nav>
    </header>
  </div>"""

def footer(root, lang):
    nav = NAV[lang]
    pre = "" if lang == "en" else lang + "/"
    return f"""  <footer class="site">
    <div class="container">
      <div class="foot-brand">
        <div class="foot-logo">Catarina <i>Fidalgo</i></div>
        <div class="foot-service">{nav['tag']}</div>
        <div class="foot-link"><a href="https://www.youtube.com/@catarinamedia" target="_blank" rel="noopener">{nav['essays']}</a></div>
        <div class="copy">&copy; 2026 Catarina Fidalgo &middot; {nav['rights']}</div>
      </div>
      <div class="foot-cta">
        <a class="btn btn--ghost-light" href="{root}{pre}contact/">{nav['cta']}</a>
      </div>
    </div>
  </footer>"""

def content(post, lang):
    """A post's fields for one language. English lives at the top level; other
    languages sit in a nested dict, absent until the post is translated."""
    return post if lang == "en" else post[lang]


LANGS = ("pt", "es")            # translations, in the order they are offered


def langs_of(post):
    return ["en"] + [l for l in LANGS if l in post]


def hreflang(paths):
    """paths: {lang: url}. Emitted only where a post exists in more than one
    language - claiming a translation that is not there is worse than none."""
    if len(paths) < 2:
        return ""
    codes = {"en": "en", "pt": "pt-PT", "es": "es-ES"}
    out = [f'<link rel="alternate" hreflang="{codes[l]}" href="{u}">'
           for l, u in paths.items()]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{paths["en"]}">')
    return "\n".join(out)



def index_og(posts):
    """The blog index has no picture of its own, so it borrows the newest
    post's. Without this, sharing /blog/ falls back to the site-wide portrait,
    which says nothing about what the page is."""
    for p in posts:
        if p.get("image"):
            img = p["image"]
            return (f'<meta property="og:image" content="{SITE}/assets/img/blog/{img}-og.jpg">\n'
                    f'<meta property="og:image:width" content="1200">\n'
                    f'<meta property="og:image:height" content="630">\n'
                    f'<meta name="twitter:card" content="summary_large_image">\n'
                    f'<meta name="twitter:image" content="{SITE}/assets/img/blog/{img}-og.jpg">')
    return ""


def build():
    for lang in ("en",) + LANGS:
        base = "blog" if lang == "en" else os.path.join(lang, "blog")
        posts = [p for p in POSTS if lang in langs_of(p)]
        if not posts and lang != "en":
            continue
        os.makedirs(base, exist_ok=True)
        nav = NAV[lang]

        # individual posts
        for p in posts:
            c = content(p, lang)
            d = os.path.join(base, p["slug"])
            os.makedirs(d, exist_ok=True)
            root = "../../" if lang == "en" else "../../../"
            urls = {l: (f"{SITE}/blog/{p['slug']}/" if l == "en"
                        else f"{SITE}/{l}/blog/{p['slug']}/") for l in langs_of(p)}
            other = None
            if len(urls) > 1:
                other = urls["en"] if lang != "en" else next(
                    (urls[l] for l in LANGS if l in urls), None)
            img = p.get("image")
            hero = ""
            og_image = ""
            if img:
                alt = html.escape(p.get("image_alt", ""), quote=True)
                hero = (f"""<figure class="post-hero">
          <img src="{root}assets/img/blog/{img}-1400.webp"
               srcset="{root}assets/img/blog/{img}-640.webp 640w, """
                        f"""{root}assets/img/blog/{img}-900.webp 900w, """
                        f"""{root}assets/img/blog/{img}-1400.webp 1400w"
               sizes="(max-width: 560px) 100vw, 520px"
               width="1672" height="941" alt="{alt}" fetchpriority="high">
        </figure>""")
                og_image = (f'<meta property="og:image" content="{SITE}/assets/img/blog/{img}-og.jpg">\n'
                            f'<meta property="og:image:width" content="1200">\n'
                            f'<meta property="og:image:height" content="630">\n'
                            f'<meta name="twitter:card" content="summary_large_image">\n'
                            f'<meta name="twitter:image" content="{SITE}/assets/img/blog/{img}-og.jpg">')

            main = f"""  <div class="container section">
    <article class="article">
      <h1>{c['title']}</h1>
      {hero}
      {c['body'].strip()}
      <a class="back-link" href="{root}{'' if lang == 'en' else lang + '/'}blog/">&larr; {nav['back']}</a>
    </article>
  </div>"""
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(BANNER + PAGE.format(
                lang={"en": "en", "pt": "pt-PT", "es": "es-ES"}[lang],
                alts=hreflang(urls),
                title=html.escape(c["title"], quote=True),
                excerpt=html.escape(c["excerpt"], quote=True),
                canonical=urls[lang], root=root, og_image=og_image,
                header=header(root, lang, other), main=main, footer=footer(root, lang)))

        # index
        root = "../" if lang == "en" else "../../"
        pre = "" if lang == "en" else lang + "/"
        items = "\n".join(
            f"""        <li class="post-item"><a href="{root}{pre}blog/{p['slug']}/">
          {f'<span class="post-thumb"><img src="{root}assets/img/blog/{p["image"]}-640.webp" width="640" height="360" alt="" loading="lazy"></span>' if p.get("image") else ""}
          <span class="post-text">
            <span class="post-title">{content(p, lang)['title']}</span>
            <span class="post-excerpt">{content(p, lang)['excerpt']}</span>
          </span>
        </a></li>""" for p in posts)
        main = f"""  <div class="container section">
    <h2 class="eyebrow">{nav['index_title']}</h2>
    <p class="copy">{nav['index_lede']}</p>
    <ul class="post-list">
{items}
    </ul>
  </div>"""
        index_urls = {"en": f"{SITE}/blog/"}
        for l in LANGS:
            if any(l in p for p in POSTS):
                index_urls[l] = f"{SITE}/{l}/blog/"
        # the switcher points at English from a translation, and at the first
        # translation that exists from English
        other = None
        if len(index_urls) > 1:
            other = index_urls["en"] if lang != "en" else next(
                (index_urls[l] for l in LANGS if l in index_urls), None)
        open(os.path.join(base, "index.html"), "w", encoding="utf-8").write(BANNER + PAGE.format(
            lang={"en": "en", "pt": "pt-PT", "es": "es-ES"}[lang],
            alts=hreflang(index_urls),
            title=nav["index_title"], excerpt=nav["index_lede"],
            canonical=index_urls[lang], root=root, og_image=index_og(posts),
            header=header(root, lang, other), main=main, footer=footer(root, lang)))
        print(f"  built {base}/index.html and {len(posts)} post page(s)")


if __name__ == "__main__":
    build()
