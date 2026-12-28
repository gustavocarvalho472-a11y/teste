# None = acervo da skill; senão, id do museu (Met e Cleveland, domínio público)
ESTATUAS = {
 'g_zeus': 'MET_252511',      # gigante principal (capa, Aimã)
 'g_amon': 'MET_257864',      # gigante 2 (Ogue)
 'g_herma': 'MET_256121',     # Sesai
 'g_rude': 'MET_248112',      # Talmai
 'g_fenda': 'MET_254640',     # rosto partido (espíritos)
 'g_colosso': None, 'g_barba': None,
 'h_velho': 'MET_248117',     # Calebe, 85
 'h_busto': 'MET_248118',     # Calebe, 40
 'h_severo': 'MET_251040', 'h_gasto': 'MET_248314',   # espias
 'h_profeta': 'CMA_149040',   # Moisés
 'm_velada': None, 'm_ouro': None,      # Raabe; esposas
 'cativo': 'MET_545919', 'cativo2': 'MET_548237',     # cananeus vistos pelo Egito
 'a_asas': None,
}
G = (.03, .03, .97, .97)
GRAVURAS = {   # nome: (id, corte, rampa, gama)
 'diluvio': None, 'diluvio2': None, 'noe': None, 'arca': None, 'folha1': None, 'folha2': None, 'evangelho': None, 'gigante': None, 'queda': None, 'martin': None, 'ruinas2': None,
 'viajantes': ('MET_381679', (.05, .04, .95, .95), 'sangue', 1.2), 'viajantes_n': ('MET_381679', (.05, .04, .95, .95), 'noite', 1.2),
 'mortos': ('MET_414786', (.03, .04, .97, .86), 'sangue', 1.3), 'saida': ('MET_414785', (.03, .04, .97, .86), 'velino', 1.2), 'entrada': ('MET_414789', (.03, .04, .97, .86), 'lapis', 1.2),
 'moises': ('MET_642839', (.05, .03, .95, .97), 'noite', 1.1), 'moises_o': ('MET_642839', (.05, .03, .95, .97), 'ouro', 1.1), 'moises2': ('MET_13200', (.02, .02, .98, .98), None, 1.),
 'mana': ('MET_642899', (.04, .05, .96, .95), 'ouro', 1.1), 'caravana': ('MET_441358', (.05, .08, .95, .92), None, 1.),
 'hebrom': ('CMA_108974', (.03, .05, .97, .93), 'ouro', 1.), 'hebrom_n': ('CMA_108974', (.03, .05, .97, .93), 'noite', 1.05), 'hebrom_c': ('CMA_108974', (.03, .05, .97, .93), None, 1.),
 'marvermelho': ('MET_416724', (.05, .04, .95, .96), 'lapis', 1.2), 'marvermelho2': ('CMA_153408', G, None, 1.),
 'queda_g': ('MET_361884', (.04, .03, .96, .97), 'sangue', 1.2), 'golias': ('MET_633682', (.02, .03, .98, .97), 'sangue', 1.1),
 'papiro': ('MET_454138', (.06, .03, .92, .97), None, 1.), 'gafanhoto': ('MET_385461', (.12, .52, .98, .97), None, 1.),
 'jerico': ('MET_679879', (.04, .06, .96, .72), 'noite', 1.1), 'altar': ('MET_390306', (.05, .05, .95, .95), 'noite', 1.1), 'miriam': ('MET_642926', (.04, .03, .96, .97), 'sangue', 1.1),
}
VIDEOS = {   # nome: (mp4, início, duração, rampa, gama) · Pexels: Zaheer Ahmad, ArtHouse Studio, addy dajah
 'v_chuva': ('https://videos.pexels.com/video-files/36344044/15415146_1920_1080_60fps.mp4', 1, 6, None, 1),
 'v_andar': ('https://videos.pexels.com/video-files/6573928/6573928-hd_1920_1080_24fps.mp4', 2, 8, 'sangue', .95),
 'v_fogueira': ('https://videos.pexels.com/video-files/41077435/17584686_1920_1080_50fps.mp4', 1, 7, 'ouro', 1.7),
 'v_mar': ('https://videos.pexels.com/video-files/11287848/11287848-hd_1920_1080_24fps.mp4', 3, 6, 'lapis', .9),
 'v_mar2': ('https://videos.pexels.com/video-files/40200251/17176110_1920_1080_25fps.mp4', 0, 7, 'lapis', .85),
 'v_nuvem': ('https://videos.pexels.com/video-files/13310119/13310119-hd_1920_1080_30fps.mp4', 6, 5, 'noite', 1.1),
 'v_nuvem2': ('https://videos.pexels.com/video-files/6508285/6508285-hd_1920_1080_30fps.mp4', 0, 6, 'noite', 1.3),
 'v_fogo': ('https://videos.pexels.com/video-files/35117150/14877324_1920_1080_60fps.mp4', 1, 5, None, 1),
 'v_vulcao': ('https://videos.pexels.com/video-files/35495263/15036889_1920_1080_60fps.mp4', 1, 7, None, 1),
}
