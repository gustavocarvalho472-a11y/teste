# None = acervo da skill; senão, id do museu (Met e Cleveland, domínio público)
ESTATUAS = {
 'moises1': 'MET_471850',     # Moisés com as tábuas: o rosto deste vídeo
 'chifres': 'MET_828792',     # o Moisés de Michelangelo (gravura recortada)
 'h_profeta': 'CMA_149040', 'h_velho': 'MET_248117', 'h_severo': 'MET_251040', 'h_gasto': 'MET_248314',
 'arao': 'MET_466404', 'farao': 'MET_549032', 'farao2': 'MET_549030', 'egipcio': 'MET_543871',
 'veu': 'MET_255979', 'mao': 'MET_251036', 'josue': 'MET_248901',
 'miguel_e': 'MET_204330', 'miguel_s': 'MET_205103', 'bes': 'MET_551897',
 'cristo': 'CMA_103859', 'apostolo1': 'CMA_149403', 'apostolo2': 'CMA_149402',
 'garra': 'MET_191854', 'alcanca': 'MET_191862', 'mao_d': 'MET_191861',     # a mão negra que sobe; a mão que alcança; a mão que cobre
 'davi': 'MET_467647', 'bebe': 'CMA_318562', 'linho': 'MET_818086', 'achado_e': 'MET_3605', 'braco': 'CMA_112316',
 'cobra': 'MET_857670', 'caixao': 'MET_552356', 'm_velada': None, 'a_asas': None, 'a_ajoelha': None, 'g_davi': None,
}
G = (.03, .03, .97, .97)
GRAVURAS = {   # nome: (id, corte, rampa, gama)
 'achado': ('MET_437820', G, None, 1.), 'nilo': ('MET_420448', G, 'sangue', 1.1), 'nilo_n': ('MET_420448', G, 'lapis', 1.1), 'piramide': ('MET_441357', G, 'sangue', 1.1),
 'sarca': ('MET_387049', (.03, .02, .97, .97), 'ouro', 1.1), 'sarca2': ('MET_436205', (.06, .05, .94, .95), None, 1.),
 'rocha': ('MET_435680', G, None, 1.), 'sede': ('MET_412502', (.03, .03, .97, .96), 'sangue', 1.15), 'sede_v': ('MET_412502', (.03, .03, .97, .96), 'velino', 1.1),
 'moises': ('MET_642839', (.05, .03, .95, .97), 'noite', 1.1), 'moises_o': ('MET_642839', (.05, .03, .95, .97), 'ouro', 1.1), 'moises2': ('MET_13200', (.02, .02, .98, .98), None, 1.),
 'angelo': ('MET_828792', (.05, .03, .95, .93), 'velino', 1.),
 'transf': ('MET_429632', G, 'ouro', 1.), 'transf2': ('MET_652242', (.04, .04, .96, .96), 'noite', 1.), 'hermom': ('MET_260958', (.02, .02, .98, .98), 'noite', 1.05), 'hermom_o': ('MET_260958', (.02, .02, .98, .98), 'ouro', 1.),
 'miguel_d': ('MET_360117', G, 'noite', 1.1), 'miguel_p': ('CMA_126238', G, 'sangue', 1.1), 'miguel_v': ('MET_360117', G, 'velino', 1.), 'queda': None,
 'mortalha': ('MET_818086', (.05, .06, .95, .84), 'noite', 1.15), 'mortalha_o': ('MET_818086', (.05, .06, .95, .84), 'ouro', 1.1),
 'tumulo': ('MET_286958', (.02, .02, .98, .84), 'sangue', 1.1), 'porta': ('MET_270439', G, 'ouro', 1.05), 'vale': ('MET_286941', (.03, .03, .97, .86), 'noite', 1.1), 'jerusalem': ('MET_436418', G, None, 1.),
 'biblia': ('MET_773026', (.05, .05, .95, .92), None, 1.), 'fragmento': ('MET_475058', (.1, .04, .9, .96), None, 1.), 'pagina': ('MET_466281', G, None, 1.), 'grego_f': ('CMA_127472', G, None, 1.), 'folha1': None, 'folha2': None,
 'serpente': ('MET_464427', G, None, 1.), 'josue_g': ('MET_626011', (.05, .03, .95, .7), 'velino', 1.), 'zacarias': ('MET_626007', (.05, .03, .95, .72), 'velino', 1.), 'elias': ('CMA_155979', G, 'ouro', 1.05),
 'mortos': ('MET_414786', (.03, .04, .97, .86), 'sangue', 1.3), 'saida': ('MET_414785', (.03, .04, .97, .86), 'velino', 1.2), 'mana': ('MET_642899', (.04, .05, .96, .95), 'ouro', 1.1), 'altar': ('MET_390306', (.05, .05, .95, .95), 'noite', 1.1),
 'marvermelho': ('MET_416724', (.05, .04, .95, .96), 'lapis', 1.2), 'martin': None, 'hebrom_n': ('CMA_108974', (.03, .05, .97, .93), 'noite', 1.05), 'hebrom': ('CMA_108974', (.03, .05, .97, .93), 'ouro', 1.), 'jerico': ('MET_679879', (.04, .06, .96, .72), 'noite', 1.1), 'paulo': ('MET_437065', (.03, .03, .97, .6), None, 1.),
}
VIDEOS = {   # nome: (mp4, início, duração, rampa, gama) · Pexels: Zaheer Ahmad, ArtHouse Studio, addy dajah
 'v_andar': ('https://videos.pexels.com/video-files/6573928/6573928-hd_1920_1080_24fps.mp4', 2, 8, 'sangue', .95),
 'v_fogueira': ('https://videos.pexels.com/video-files/41077435/17584686_1920_1080_50fps.mp4', 1, 7, 'ouro', 1.7),
 'v_mar': ('https://videos.pexels.com/video-files/11287848/11287848-hd_1920_1080_24fps.mp4', 3, 6, 'lapis', .9),
 'v_mar2': ('https://videos.pexels.com/video-files/40200251/17176110_1920_1080_25fps.mp4', 0, 7, 'lapis', .85),
 'v_nuvem': ('https://videos.pexels.com/video-files/13310119/13310119-hd_1920_1080_30fps.mp4', 6, 5, 'noite', 1.1),
 'v_nuvem2': ('https://videos.pexels.com/video-files/6508285/6508285-hd_1920_1080_30fps.mp4', 0, 6, 'noite', 1.3),
 'v_fogo': ('https://videos.pexels.com/video-files/35117150/14877324_1920_1080_60fps.mp4', 1, 5, None, 1),
 'v_lamp': ('https://videos.pexels.com/video-files/32540543/13877365_1920_1080_30fps.mp4', 1, 7, None, 1),
}
