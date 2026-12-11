"""Configurações do Coletor de Pautas de Charges & Memes de Futebol (0 tokens de IA)."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

DOSSIER_FILE = OUTPUT_DIR / "pautas_humor_hoje.md"
PEOPLE_CACHE_FILE = DATA_DIR / "people_cache.json"
TEMPLATE_STATE_FILE = DATA_DIR / "template_rotation.json"

# Janela de jogos na API pública da ESPN
DAYS_BACK = 2
DAYS_AHEAD = 2

# Competições monitoradas via API pública JSON da ESPN (sem API key)
ESPN_LEAGUES = [
    {"slug": "bra.1", "name": "Brasileirão Série A", "priority": 10},
    {"slug": "bra.copa_do_brazil", "name": "Copa do Brasil", "priority": 10},
    {"slug": "conmebol.libertadores", "name": "Libertadores", "priority": 10},
    {"slug": "conmebol.sudamericana", "name": "Sul-Americana", "priority": 8},
    {"slug": "uefa.champions", "name": "Champions League", "priority": 10},
    {"slug": "eng.1", "name": "Premier League", "priority": 8},
    {"slug": "esp.1", "name": "La Liga", "priority": 8},
    {"slug": "ita.1", "name": "Serie A (Itália)", "priority": 7},
    {"slug": "ger.1", "name": "Bundesliga", "priority": 7},
    {"slug": "fra.1", "name": "Ligue 1", "priority": 6},
    {"slug": "fifa.world", "name": "Copa do Mundo", "priority": 10},
    {"slug": "fifa.cwc", "name": "Intercontinental / Mundial", "priority": 10},
    {"slug": "fifa.worldq.conmebol", "name": "Eliminatórias", "priority": 9},
    {"slug": "fifa.friendly", "name": "Amistosos Seleção", "priority": 6},
]

# Clubes e seleções de grande apelo de zoeira/audiência no Brasil
BIG_CLUBS = [
    # Brasil
    "flamengo", "palmeiras", "corinthians", "são paulo", "sao paulo", "santos",
    "botafogo", "fluminense", "vasco", "atlético-mg", "atletico-mg", "atlético mineiro",
    "galo", "cruzeiro", "grêmio", "gremio", "internacional", "inter", "bahia",
    "fortaleza", "athletico", "coritiba", "bragantino", "vitória", "sport", "ceará",
    "seleção brasileira", "selecao brasileira", "cbf",
    # América do Sul
    "boca juniors", "river plate", "peñarol", "racing", "argentina",
    # Europa
    "real madrid", "barcelona", "atlético de madrid", "atletico madrid",
    "manchester city", "city", "liverpool", "arsenal", "chelsea", "manchester united",
    "tottenham", "bayern", "psg", "paris saint-germain", "milan", "juventus",
    "inter de milão", "internazionale", "benfica", "porto", "al-hilal", "al-nassr",
    "inter miami",
]

# Feeds RSS diretos dos principais portais (URLs limpas e rápidas)
DIRECT_RSS_FEEDS = [
    {"name": "ge.globo", "url": "https://ge.globo.com/rss/ge/futebol/", "filter_football": False, "lang": "pt"},
    {"name": "ESPN Brasil", "url": "https://www.espn.com.br/espn/rss/futebol/news", "filter_football": False, "lang": "pt"},
    {"name": "UOL Esporte", "url": "https://rss.uol.com.br/feed/esporte.xml", "filter_football": True, "lang": "pt"},
    {"name": "Trivela", "url": "https://trivela.com.br/feed/", "filter_football": False, "lang": "pt"},
    {"name": "Gazeta Esportiva", "url": "https://www.gazetaesportiva.com/feed/", "filter_football": True, "lang": "pt"},
    {"name": "BBC Sport", "url": "https://feeds.bbci.co.uk/sport/football/rss.xml", "filter_football": False, "lang": "en"},
    {"name": "The Guardian", "url": "https://www.theguardian.com/football/rss", "filter_football": False, "lang": "en"},
]

# Queries no Google News RSS focadas no que a torcida está ZOANDO / COMENTANDO AGORA
# Cada bucket alimenta os blocos de Charges e Memes
HUMOR_QUERIES = [
    {
        "bucket": "zoeira_web",
        "label": "Reação da Torcida & Zoeira",
        "query": '("torcida reage" OR "vira meme" OR "memes" OR "web não perdoa" OR "zoeira" OR "detona" OR "ironiza") futebol when:2d',
    },
    {
        "bucket": "aspas_polemicas",
        "label": "Aspas, Entrevistas & Provocações",
        "query": '("disse" OR "desabafa" OR "rebate" OR "provoca" OR "cutuca" OR "alfineta" OR "reclama" OR "detona") (técnico OR treinador OR jogador OR presidente) futebol (site:ge.globo.com OR site:espn.com.br OR site:uol.com.br OR site:lance.com.br) when:2d',
    },
    {
        "bucket": "arbitragem_lances",
        "label": "Arbitragem, VAR & Lances Bizarros",
        "query": '(VAR OR arbitragem OR "pênalti" OR "expulsão" OR "frango" OR "bizarro" OR "polêmica" OR "golaço" OR "perdeu gol") futebol (site:ge.globo.com OR site:espn.com.br OR site:uol.com.br OR site:lance.com.br) when:2d',
    },
    {
        "bucket": "crise_bastidores",
        "label": "Crises, Dirigentes & Novelas de Mercado",
        "query": '(crise OR demissão OR "técnico" OR "presidente" OR "recusa" OR "chapéu" OR "salários" OR "transfer ban" OR "eleição" OR "SAF") futebol (site:ge.globo.com OR site:espn.com.br OR site:uol.com.br OR site:lance.com.br) when:2d',
    },
    {
        "bucket": "europa_selecao",
        "label": "Futebol Europeu & Seleção em Alta",
        "query": '("Real Madrid" OR "Barcelona" OR "Manchester City" OR "PSG" OR "Champions" OR "Seleção Brasileira" OR "Neymar" OR "Vini Jr" OR "Mbappé" OR "Messi" OR "Cristiano Ronaldo" OR "Ancelotti") (polêmica OR entrevista OR reação OR técnico OR goleada OR crise OR recorde) (site:ge.globo.com OR site:espn.com.br OR site:uol.com.br OR site:lance.com.br OR site:trivela.com.br) when:2d',
    },
]

# Google Trends Brasil (RSS oficial gratuito — capta picos virais em tempo real no Brasil)
GOOGLE_TRENDS_BR_RSS = "https://trends.google.com/trending/rss?geo=BR"

# Palavras-chave inequivocamente de futebol para filtrar Google Trends Brasil (evita falsos positivos como "Fórum Mundial")
STRICT_FOOTBALL_TREND_TERMS = [
    "futebol", "brasileirão", "brasileirao", "libertadores", "copa do brasil",
    "sul-americana", "champions league", "premier league", "la liga", "intercontinental",
    "flamengo", "palmeiras", "corinthians", "são paulo fc", "botafogo", "fluminense",
    "vasco", "atlético-mg", "atletico-mg", "cruzeiro", "grêmio", "gremio", "internacional",
    "real madrid", "barcelona", "manchester city", "manchester united", "liverpool",
    "arsenal", "chelsea", "bayern", "psg", "juventus", "ac milan", "tottenham",
    "seleção brasileira", "neymar", "vini jr", "mbappé", "mbappe", "messi",
    "cristiano ronaldo", "haaland", "raphinha", "endrick", "estêvão", "abel ferreira",
    "filipe luís", "ancelotti", "mourinho", "guardiola", "raphael veiga", "gabigol",
    "memphis depay", "john textor", "leila pereira", "craque neto", "mercado da bola",
    "transfer ban", "arbitragem", "pênalti", "goleiro", "atacante", "técnico", "treinador",
    "clube brasileiro", "estádio", "maracanã", "allianz parque", "neo química arena",
]

FOOTBALL_PORTAL_DOMAINS = (
    "ge.globo.com", "espn.com.br", "uol.com.br/esporte", "lance.com.br",
    "trivela.com.br", "gazetaesportiva.com", "tntsports.com.br", "meutimao.com.br",
    "colunadofla.com", "somosfanaticos.fans", "bolavip.com", "goal.com", "terra.com.br/esportes",
)

# Palavras-chave que indicam que o item é de futebol (usado para filtrar feeds gerais e Google Trends)
FOOTBALL_KEYWORDS = [
    "futebol", "gol", "gols", "campeonato", "brasileirão", "brasileirao", "libertadores",
    "copa do brasil", "sul-americana", "champions", "premier league", "la liga",
    "serie a", "série a", "série b", "bundesliga", "ligue 1", "seleção", "selecao",
    "fifa", "cbf", "conmebol", "uefa", "técnico", "treinador", "atacante", "goleiro",
    "zagueiro", "meia", "volante", "lateral", "árbitro", "arbitro", "arbitragem",
    "pênalti", "penalti", "var", "clássico", "classico", "estádio", "estadio", "torcida",
    "flamengo", "palmeiras", "corinthians", "são paulo", "sao paulo", "santos", "botafogo",
    "fluminense", "vasco", "atlético", "atletico", "cruzeiro", "grêmio", "gremio",
    "internacional", "bahia", "fortaleza", "athletico", "coritiba", "bragantino",
    "real madrid", "barcelona", "manchester", "liverpool", "arsenal", "chelsea",
    "bayern", "psg", "milan", "juventus", "messi", "cristiano", "ronaldo", "neymar",
    "vini", "vinicius", "mbappé", "mbappe", "haaland", "yamal", "endrick", "estêvão",
    "estevao", "rodrygo", "raphinha", "ancelotti", "abel ferreira", "mourinho", "guardiola",
    "mundial", "intercontinental", "copa", "jogador", "clube", "bola de ouro", "chuteira",
    "camisa 10", "transfer ban", "saf", "rebaixamento", "escalação", "escalacao",
    "toluca", "mamelodi", "boca juniors", "river plate", "filipe luís", "filipe luis",
    "leila pereira", "john textor", "pedrinho", "dorival", "tite", "jorge jesus",
    "renato gaúcho", "rogério ceni", "cuca", "diniz", "zubeldia", "ramón díaz",
]

# Termos de outros esportes/assuntos que devem ser descartados
NON_FOOTBALL_BLOCKLIST = [
    "nba", "basquete", "nfl", "beisebol", "vôlei", "volei", "tênis", "tenis",
    "fórmula 1", "formula 1", "motogp", "surfe", "skate", "natação", "natacao",
    "ufc", "mma", "boxe", "jiu-jitsu", "jiu jitsu", "ciclismo", "atletismo",
    "handebol", "futsal", "bbb", "big brother", "novela", "reality", "horóscopo",
    "loteria", "mega-sena", "senna tower", "dexter", "bicheiro", "jogo do bicho",
]

# FILTRO ESTRITO DE MONETIZAÇÃO (regra do Gui: evitar temas que restringem monetização!)
# Qualquer matéria contendo estes termos é descartada automaticamente antes de ir pro dossiê
MONETIZATION_UNSAFE_TERMS = [
    "estupro", "estupr", "abuso sexual", "assédio sexual", "violência sexual",
    "assassinato", "assassinado", "homicídio", "homicidio", "matou", "matam", "morto",
    "morre ", "morreu", "morte de", "faleceu", "falecimento", "óbito", "obito",
    "luto", "velório", "velorio", "enterro", "sepultamento",
    "tragédia", "tragedia", "acidente fatal", "atropelamento", "esfaqueado", "tiroteio",
    "tiro ", "baleado", "atentado", "explosão", "explosao", "bombing", "bomba",
    "suicídio", "suicidio", "automutilação",
    "violência doméstica", "agressão física", "agrediu a esposa", "agrediu a namorada",
    "preso por", "prisão preventiva", "condenado à prisão", "tráfico", "trafico",
    "racismo", "injúria racial", "injuria racial", "xenofobia", "homofobia",
    "briga generalizada", "torcedor morto", "espancado", "espancamento",
    "câncer", "cancer", "infarto", "avc", "overdose", "internado em estado grave",
    "guerra", "ataque aéreo", "terroris",
]

# Sinais de ALTO POTENCIAL CÔMICO / SATÍRICO (usados para ranquear as melhores pautas)
CHARGE_HUMOR_SIGNALS = [
    # Crise / caos / ironia institucional (ouro para charge editorial!)
    ("crise", 4), ("demissão", 4), ("demitido", 4), ("demitiu", 4), ("licença", 3),
    ("afastamento", 3), ("renúncia", 3), ("recusa", 4), ("recusou", 4), ("não quer", 3),
    ("transfer ban", 5), ("salários atrasados", 4), ("dívida", 3), ("calote", 5),
    ("escândalo", 4), ("investigação", 3), ("enganar", 4), ("traição", 4), ("racha", 4),
    ("instável", 4), ("estaca zero", 5), ("eleição", 3), ("eleições", 3), ("saf", 3),
    ("chapéu", 5), ("melou", 4), ("novela", 4), ("fila", 3), ("pressionado", 3),
    ("balança", 4), ("ultimato", 4), ("desespero", 4), ("caos", 5), ("vexame", 5),
    # Aspas / declarações / provocações
    ("disse", 2), ("desabafa", 4), ("ironiza", 5), ("provoca", 5), ("cutuca", 5),
    ("alfineta", 5), ("detona", 5), ("rebate", 4), ("dispara", 4), ("reclama", 4),
    ("chora", 4), ("culpa", 4), ("promete", 3), ("garante", 3), ("merecido", 3),
    ("'", 2), ('"', 2), ("“", 2),
    # Arbitragem / lances / resultados absurdos
    ("var", 4), ("arbitragem", 4), ("árbitro", 4), ("pênalti", 3), ("expulsão", 3),
    ("polêmica", 4), ("bizarro", 5), ("inacreditável", 5), ("frango", 5),
    ("goleada", 4), ("zebra", 5), ("virada", 3), ("jejum", 3), ("tabu", 3),
    ("rebaixamento", 4), ("série b", 4), ("lanterna", 4),
]

MEME_VIRAL_SIGNALS = [
    ("torcida reage", 6), ("vira meme", 7), ("memes", 6), ("web não perdoa", 7),
    ("zoeira", 6), ("zoam", 6), ("repercute", 4), ("viraliza", 6), ("viralizou", 6),
    ("torcedores", 3), ("torcida", 3), ("rivais", 4), ("rival", 3),
    ("aura", 4), ("inacreditável", 5), ("bizarro", 5), ("absurdo", 5),
    ("não perdoa", 6), ("provoca", 5), ("ironiza", 5), ("detona", 5),
    ("troca", 3), ("recusa", 4), ("chapéu", 5), ("estaca zero", 5),
    ("transfer ban", 5), ("série b", 4), ("mundial", 4), ("intercontinental", 4),
    ("champions", 3), ("bola de ouro", 4), ("frango", 5), ("var", 4),
    ("'", 2), ('"', 2), ("“", 2),
]

# Personagens reais recorrentes no futebol brasileiro e internacional
# Mapeia nome de busca -> (Nome de exibição, Título Wikipedia PT ou EN para baixar foto de referência)
KNOWN_PEOPLE = {
    # Técnicos & Ex-técnicos no Brasil
    "abel ferreira": ("Abel Ferreira", "pt:Abel Ferreira"),
    "filipe luís": ("Filipe Luís", "pt:Filipe Luís"),
    "filipe luis": ("Filipe Luís", "pt:Filipe Luís"),
    "dorival júnior": ("Dorival Júnior", "pt:Dorival Júnior"),
    "dorival junior": ("Dorival Júnior", "pt:Dorival Júnior"),
    "dorival": ("Dorival Júnior", "pt:Dorival Júnior"),
    "tite": ("Tite", "pt:Tite"),
    "jorge jesus": ("Jorge Jesus", "pt:Jorge Jesus"),
    "renato gaúcho": ("Renato Gaúcho", "pt:Renato Gaúcho"),
    "renato portaluppi": ("Renato Gaúcho", "pt:Renato Gaúcho"),
    "rogério ceni": ("Rogério Ceni", "pt:Rogério Ceni"),
    "rogerio ceni": ("Rogério Ceni", "pt:Rogério Ceni"),
    "fernando diniz": ("Fernando Diniz", "pt:Fernando Diniz"),
    "ramón díaz": ("Ramón Díaz", "pt:Ramón Díaz"),
    "ramon diaz": ("Ramón Díaz", "pt:Ramón Díaz"),
    "luis zubeldía": ("Luis Zubeldía", "pt:Luis Zubeldía"),
    "zubeldia": ("Luis Zubeldía", "pt:Luis Zubeldía"),
    "andré jardine": ("André Jardine", "pt:André Jardine"),
    "andre jardine": ("André Jardine", "pt:André Jardine"),
    "rafael guanaes": ("Rafael Guanaes", "pt:Rafael Guanaes"),
    "vojvoda": ("Juan Pablo Vojvoda", "pt:Juan Pablo Vojvoda"),
    "mano menezes": ("Mano Menezes", "pt:Mano Menezes"),
    "cuca": ("Cuca (treinador)", "pt:Cuca (treinador de futebol)"),
    "artur jorge": ("Artur Jorge", "pt:Artur Jorge (futebolista)"),
    "roger machado": ("Roger Machado", "pt:Roger Machado"),
    "carlo ancelotti": ("Carlo Ancelotti", "pt:Carlo Ancelotti"),
    "ancelotti": ("Carlo Ancelotti", "pt:Carlo Ancelotti"),
    "josé mourinho": ("José Mourinho", "pt:José Mourinho"),
    "jose mourinho": ("José Mourinho", "pt:José Mourinho"),
    "mourinho": ("José Mourinho", "pt:José Mourinho"),
    "pep guardiola": ("Pep Guardiola", "pt:Pep Guardiola"),
    "guardiola": ("Pep Guardiola", "pt:Pep Guardiola"),
    "hansi flick": ("Hansi Flick", "pt:Hansi Flick"),
    "mikel arteta": ("Mikel Arteta", "pt:Mikel Arteta"),
    "arteta": ("Mikel Arteta", "pt:Mikel Arteta"),
    "arne slot": ("Arne Slot", "pt:Arne Slot"),
    "luis enrique": ("Luis Enrique", "pt:Luis Enrique"),
    "unai emery": ("Unai Emery", "pt:Unai Emery"),
    "diego simeone": ("Diego Simeone", "pt:Diego Simeone"),
    "simeone": ("Diego Simeone", "pt:Diego Simeone"),
    "xabi alonso": ("Xabi Alonso", "pt:Xabi Alonso"),
    "jürgen klopp": ("Jürgen Klopp", "pt:Jürgen Klopp"),
    "klopp": ("Jürgen Klopp", "pt:Jürgen Klopp"),
    # Dirigentes / Presidentes
    "leila pereira": ("Leila Pereira", "pt:Leila Pereira"),
    "john textor": ("John Textor", "pt:John Textor"),
    "textor": ("John Textor", "pt:John Textor"),
    "augusto melo": ("Augusto Melo", "pt:Augusto Melo"),
    "osmar stabile": ("Osmar Stabile", "pt:Osmar Stabile"),
    "rodolfo landim": ("Rodolfo Landim", "pt:Rodolfo Landim"),
    "bap": ("Luiz Eduardo Baptista (Bap)", "pt:Luiz Eduardo Baptista"),
    "julio casares": ("Julio Casares", "pt:Julio Casares"),
    "marcelo teixeira": ("Marcelo Teixeira", "pt:Marcelo Teixeira"),
    "ednaldo rodrigues": ("Ednaldo Rodrigues", "pt:Ednaldo Rodrigues"),
    "samir xaud": ("Samir Xaud", "pt:Samir Xaud"),
    "florentino pérez": ("Florentino Pérez", "pt:Florentino Pérez"),
    "florentino perez": ("Florentino Pérez", "pt:Florentino Pérez"),
    "joan laporta": ("Joan Laporta", "pt:Joan Laporta"),
    "laporta": ("Joan Laporta", "pt:Joan Laporta"),
    "gianni infantino": ("Gianni Infantino", "pt:Gianni Infantino"),
    "infantino": ("Gianni Infantino", "pt:Gianni Infantino"),
    "alejandro domínguez": ("Alejandro Domínguez", "pt:Alejandro Domínguez (dirigente esportivo)"),
    # Jogadores (Brasil & Mundo)
    "neymar": ("Neymar", "pt:Neymar"),
    "vini jr": ("Vinícius Júnior", "pt:Vinícius Júnior"),
    "vinicius junior": ("Vinícius Júnior", "pt:Vinícius Júnior"),
    "vinícius júnior": ("Vinícius Júnior", "pt:Vinícius Júnior"),
    "mbappé": ("Kylian Mbappé", "pt:Kylian Mbappé"),
    "mbappe": ("Kylian Mbappé", "pt:Kylian Mbappé"),
    "messi": ("Lionel Messi", "pt:Lionel Messi"),
    "cristiano ronaldo": ("Cristiano Ronaldo", "pt:Cristiano Ronaldo"),
    "haaland": ("Erling Haaland", "pt:Erling Haaland"),
    "lamine yamal": ("Lamine Yamal", "pt:Lamine Yamal"),
    "yamal": ("Lamine Yamal", "pt:Lamine Yamal"),
    "raphinha": ("Raphinha", "pt:Raphinha"),
    "rodrygo": ("Rodrygo", "pt:Rodrygo"),
    "endrick": ("Endrick", "pt:Endrick"),
    "estêvão": ("Estêvão", "pt:Estêvão (futebolista)"),
    "estevao": ("Estêvão", "pt:Estêvão (futebolista)"),
    "bellingham": ("Jude Bellingham", "pt:Jude Bellingham"),
    "pedri": ("Pedri", "pt:Pedri"),
    "salah": ("Mohamed Salah", "pt:Mohamed Salah"),
    "kane": ("Harry Kane", "pt:Harry Kane"),
    "harry kane": ("Harry Kane", "pt:Harry Kane"),
    "lewandowski": ("Robert Lewandowski", "pt:Robert Lewandowski"),
    "gabigol": ("Gabigol", "pt:Gabriel Barbosa"),
    "pedro": ("Pedro (Flamengo)", "pt:Pedro (futebolista)"),
    "arrascaeta": ("Giorgian De Arrascaeta", "pt:Giorgian De Arrascaeta"),
    "bruno henrique": ("Bruno Henrique", "pt:Bruno Henrique (futebolista)"),
    "gerson": ("Gerson", "pt:Gerson (futebolista)"),
    "memphis depay": ("Memphis Depay", "pt:Memphis Depay"),
    "memphis": ("Memphis Depay", "pt:Memphis Depay"),
    "depay": ("Memphis Depay", "pt:Memphis Depay"),
    "craque neto": ("Craque Neto", "pt:Neto (futebolista)"),
    "ganso": ("Paulo Henrique Ganso", "pt:Paulo Henrique Ganso"),
    "paulo henrique ganso": ("Paulo Henrique Ganso", "pt:Paulo Henrique Ganso"),
    "oliver kahn": ("Oliver Kahn", "pt:Oliver Kahn"),
    "carlos vinícius": ("Carlos Vinícius", "pt:Carlos Vinícius"),
    "carlos vinicius": ("Carlos Vinícius", "pt:Carlos Vinícius"),
    "arthur cabral": ("Arthur Cabral", "pt:Arthur Cabral"),
    "richarlison": ("Richarlison", "pt:Richarlison"),
    "savinho": ("Savinho", "pt:Savinho"),
    "musiala": ("Jamal Musiala", "pt:Jamal Musiala"),
    "yuri alberto": ("Yuri Alberto", "pt:Yuri Alberto"),
    "garro": ("Rodrigo Garro", "pt:Rodrigo Garro"),
    "hugo souza": ("Hugo Souza", "pt:Hugo Souza"),
    "hulk": ("Hulk", "pt:Hulk (futebolista)"),
    "paulinho": ("Paulinho", "pt:Paulinho (futebolista, 2000)"),
    "vitor roque": ("Vitor Roque", "pt:Vitor Roque"),
    "veiga": ("Raphael Veiga", "pt:Raphael Veiga"),
    "raphael veiga": ("Raphael Veiga", "pt:Raphael Veiga"),
    "weverton": ("Weverton", "pt:Weverton"),
    "gómez": ("Gustavo Gómez", "pt:Gustavo Gómez"),
    "gustavo gomez": ("Gustavo Gómez", "pt:Gustavo Gómez"),
    "rias": ("Jhon Arias", "pt:Jhon Arias"),
    "arias": ("Jhon Arias", "pt:Jhon Arias"),
    "jhon arias": ("Jhon Arias", "pt:Jhon Arias"),
    "coutinho": ("Philippe Coutinho", "pt:Philippe Coutinho"),
    "vegetti": ("Pablo Vegetti", "pt:Pablo Vegetti"),
    "fabrício bruno": ("Fabrício Bruno", "pt:Fabrício Bruno"),
    "fabricio bruno": ("Fabrício Bruno", "pt:Fabrício Bruno"),
    "cássio": ("Cássio", "pt:Cássio (goleiro)"),
    "cassio": ("Cássio", "pt:Cássio (goleiro)"),
    "lucas moura": ("Lucas Moura", "pt:Lucas Moura"),
    "calleri": ("Jonathan Calleri", "pt:Jonathan Calleri"),
    "oscar": ("Oscar", "pt:Oscar (futebolista)"),
    "thiago silva": ("Thiago Silva", "pt:Thiago Silva"),
    "luiz henrique": ("Luiz Henrique", "pt:Luiz Henrique (futebolista)"),
    "igor jesus": ("Igor Jesus", "pt:Igor Jesus"),
    "matheus pereira": ("Matheus Pereira", "pt:Matheus Pereira (futebolista, 1996)"),
    "alan patrick": ("Alan Patrick", "pt:Alan Patrick"),
    "jefferson": ("Jefferson (goleiro)", "pt:Jefferson (futebolista)"),
    "alisson": ("Alisson Becker", "pt:Alisson Becker"),
    "ederson": ("Ederson", "pt:Ederson (goleiro)"),
    "casemiro": ("Casemiro", "pt:Casemiro"),
    "paquetá": ("Lucas Paquetá", "pt:Lucas Paquetá"),
    "paqueta": ("Lucas Paquetá", "pt:Lucas Paquetá"),
    "bruno guimarães": ("Bruno Guimarães", "pt:Bruno Guimarães"),
    "dibu martínez": ("Emiliano Martínez", "pt:Emiliano Martínez"),
    # Árbitros conhecidos
    "wilton pereira sampaio": ("Wilton Pereira Sampaio", "pt:Wilton Pereira Sampaio"),
    "raphael claus": ("Raphael Claus", "pt:Raphael Claus"),
    "anderson daronco": ("Anderson Daronco", "pt:Anderson Daronco"),
    "daronco": ("Anderson Daronco", "pt:Anderson Daronco"),
    "bráulio da silva machado": ("Bráulio da Silva Machado", "pt:Bráulio da Silva Machado"),
}

# Catálogo curado de templates CLÁSSICOS de meme (BR + Globais) com URL direta testada (Imgflip)
# Usado junto com a API pública da Imgflip para rotacionar sugestões prontas sem o Grok precisar procurar
CURATED_MEME_TEMPLATES = [
    {
        "id": "drake",
        "name": "Drake Hotline Bling (Rejeita / Aprova)",
        "url": "https://i.imgflip.com/30b1gx.jpg",
        "usage": "Comparação binária de hipocrisia ou preferência absurda (rejeita o sensato em cima / aprova o clubismo ou absurdo embaixo).",
    },
    {
        "id": "two_buttons",
        "name": "Two Buttons (Dois Botões Suando)",
        "url": "https://i.imgflip.com/1g8my4.jpg",
        "usage": "Dilema impossível ou contradição engraçada (clube, técnico ou torcedor suando frio entre duas opções ruins ou opostas).",
    },
    {
        "id": "distracted_boyfriend",
        "name": "Distracted Boyfriend (Namorado Distraído)",
        "url": "https://i.imgflip.com/1ur9b0.jpg",
        "usage": "Troca de foco / ilusão: clube, dirigente ou torcedor ignorando obrigação/realidade para cobiçar uma novidade.",
    },
    {
        "id": "nazare_confusa",
        "name": "Nazaré Confusa (Math Lady / Contas na Cabeça)",
        "url": "https://i.imgflip.com/1ihzfe.jpg",
        "usage": "Torcedor ou dirigente fazendo contas impossíveis (para escapar do Z-4, justificar derrota, fechar caixa com transfer ban ou entender o regulamento).",
    },
    {
        "id": "spiderman_pointing",
        "name": "Spider-Man Pointing (Homens-Aranha Apontando)",
        "url": "https://i.imgflip.com/1tkjq9.jpg",
        "usage": "Dois rivais, dirigentes ou clubes iguais acusando um ao outro do mesmo defeito/crise.",
    },
    {
        "id": "woman_yelling_cat",
        "name": "Woman Yelling at a Cat (Mulher Gritando com o Gato)",
        "url": "https://i.imgflip.com/345v97.jpg",
        "usage": "Torcida/imprensa/rival surtando de um lado vs. jogador/técnico/clube tranquilo e debochado do outro.",
    },
    {
        "id": "is_this_a_pigeon",
        "name": "Is This a Pigeon? (Isso é um Pombo?)",
        "url": "https://i.imgflip.com/1o00in.jpg",
        "usage": "Alguém confundindo completamente uma coisa óbvia com outra (ex.: dirigente olhando crise e perguntando 'isso é projeto de longo prazo?').",
    },
    {
        "id": "surprised_pikachu",
        "name": "Surprised Pikachu (Pikachu Surpreso)",
        "url": "https://i.imgflip.com/2kbn1e.jpg",
        "usage": "Fingir choque com um resultado totalmente previsível (ex.: demite técnico todo semestre -> ninguém quer assumir -> cara de choque).",
    },
    {
        "id": "clown_makeup",
        "name": "Putting On Clown Makeup (Maquiagem de Palhaço)",
        "url": "https://i.imgflip.com/38el31.jpg",
        "usage": "Escalando na ilusão em 4 passos (ex.: 'esse ano vai' -> perde clássico -> 'foco na copa' -> eliminado).",
    },
    {
        "id": "this_is_fine",
        "name": "This Is Fine (Cachorro no Fogo: Tá Tudo Bem)",
        "url": "https://i.imgflip.com/wxica.jpg",
        "usage": "Dirigente ou técnico dizendo que 'o ambiente está ótimo' enquanto o clube pega fogo atrás.",
    },
    {
        "id": "uno_draw_25",
        "name": "UNO Draw 25 Cards (Puxa 25 Cartas)",
        "url": "https://i.imgflip.com/3lmzyx.jpg",
        "usage": "Preferir sofrer uma punição absurda do que fazer algo simples e óbvio (ex.: 'pagar em dia ou comprar 25 cartas').",
    },
    {
        "id": "grus_plan",
        "name": "Gru's Plan (Plano do Gru)",
        "url": "https://i.imgflip.com/26jxvz.jpg",
        "usage": "Plano em 4 quadros que começa genial e dá errado no passo 3 (e o Gru olha chocado no quadro 4).",
    },
    {
        "id": "disaster_girl",
        "name": "Disaster Girl (Menina Sorrindo no Incêndio)",
        "url": "https://i.imgflip.com/23ls.jpg",
        "usage": "Rival, ex-técnico ou ex-jogador observando com sorriso malicioso o caos acontecendo no outro clube.",
    },
    {
        "id": "change_my_mind",
        "name": "Change My Mind (Mude Minha Ideia)",
        "url": "https://i.imgflip.com/24y43o.jpg",
        "usage": "Opinião polêmica / verdade inconveniente estampada no cartaz para gerar debate e comentários.",
    },
    {
        "id": "left_exit_12",
        "name": "Left Exit 12 Off Ramp (Carro Virando na Saída)",
        "url": "https://i.imgflip.com/22bdq6.jpg",
        "usage": "Ignorar o caminho reto e seguro para dar uma guinada brusca rumo à decisão mais caótica/impulsiva.",
    },
    {
        "id": "always_has_been",
        "name": "Always Has Been (Astronautas: Sempre Foi)",
        "url": "https://i.imgflip.com/46e43q.png",
        "usage": "Revelação irônica de algo que todo torcedor já sabia há anos.",
    },
    {
        "id": "monkey_puppet",
        "name": "Monkey Puppet (Macaquinho Olhando de Lado)",
        "url": "https://i.imgflip.com/2gnnjh.jpg",
        "usage": "Constrangimento / fingir que não é contigo quando o assunto queima o próprio clube ou jogador.",
    },
    {
        "id": "expanding_brain",
        "name": "Expanding Brain (Cérebro Expandindo)",
        "url": "https://i.imgflip.com/1jwhww.jpg",
        "usage": "Escalada irônica do raciocínio lógico até a maior genialidade absurda/clubista.",
    },
    {
        "id": "hide_the_pain_harold",
        "name": "Hide the Pain Harold (Sorriso Sofrendo por Dentro)",
        "url": "https://i.imgflip.com/gk5el.jpg",
        "usage": "Torcedor ou técnico dando entrevista sorrindo enquanto sofre por dentro depois de vexame ou recusa.",
    },
    {
        "id": "leo_pointing",
        "name": "Leonardo DiCaprio Pointing (Apontando pra TV)",
        "url": "https://i.imgflip.com/3pdf2w.png",
        "usage": "Torcedor reconhecendo instantaneamente uma cena clássica que se repete no futebol brasileiro.",
    },
    {
        "id": "batman_slapping",
        "name": "Batman Slapping Robin (Tapa do Batman)",
        "url": "https://i.imgflip.com/9ehk.jpg",
        "usage": "Cortar imediatamente uma desculpa esfarrapada ou ilusão de torcedor/dirigente.",
    },
    {
        "id": "waiting_skeleton",
        "name": "Waiting Skeleton (Esqueleto Esperando no Banco)",
        "url": "https://i.imgflip.com/2fm6x.jpg",
        "usage": "Espera eterna por um título, contratação, anúncio de técnico ou pagamento de dívida.",
    },
    {
        "id": "tuxedo_winnie",
        "name": "Tuxedo Winnie The Pooh (Ursinho Pooh Normal vs. Elegante)",
        "url": "https://i.imgflip.com/2ybua0.png",
        "usage": "Mesma coisa dita de jeito comum vs. jeito chique/marqueteiro de entrevista ou nota oficial.",
    },
    {
        "id": "anakin_padme",
        "name": "Anakin Padme 4-Panel (Pra Melhor, Né?)",
        "url": "https://i.imgflip.com/5c7lwq.png",
        "usage": "Anúncio ambíguo do clube/técnico que deixa a torcida apavorada perguntando 'é pra melhor, né?'.",
    },
]
