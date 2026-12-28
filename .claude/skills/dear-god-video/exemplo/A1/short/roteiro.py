# Short em laço: a última fala deixa a frase aberta e a PRIMEIRA fala a completa. Uma cena por ideia, 1 a 3 s cada.
LACO = True
NOME = 'A1'
OUTRA_VOZ = {5, 10}
INICIO = 0.
PAUSA = {i: 0. for i in range(15)}   # só neste exemplo: os respiros já estão dentro dos tempos gravados
R = [
 (0, 'Two *hundred* women married *fallen angels*.', 'Duzentas *mulheres* se casaram com *anjos caídos*.'),
 (0, 'The angels were *chained*.', 'Os anjos foram *acorrentados*.'),
 (0, 'Their sons *killed* each other.', 'Os filhos *mataram* uns aos outros.'),
 (0, 'And the *wives*? ||', 'E as *esposas*? ||'),
 (0, 'The Book of *Enoch* gives them *one line*.', 'O Livro de *Enoque* dá a elas *uma única linha*.'),
 (0, 'The women shall become *sirens*. ||', 'As mulheres se tornarão *sereias*. ||'),
 (0, 'Not *mermaids*.', 'Não é a moça com *cauda de peixe*.'),
 (0, 'In ancient Greece, a siren was half *woman*, half *bird*.', 'Na Grécia antiga, sereia era metade *mulher*, metade *pássaro*.'),
 (0, 'A *monster*. ||', 'Um *monstro*. ||'),
 (0, 'But the only complete copies, in *Ethiopia*, end that same line with a different *word*. ||', 'Mas as únicas cópias completas, na *Etiópia*, terminam essa mesma linha com outra *palavra*. ||'),
 (0, '*Peaceful*. ||', '*Pacíficas*. ||'),
 (0, "In Greek, they're a *few letters* apart.", 'Em grego, são *poucas letras* de diferença.'),
 (0, 'One word makes them *monsters*. | The other lets them *rest*. ||', 'Uma palavra faz delas *monstros*. | A outra deixa que elas *descansem*. ||'),
 (0, 'So tell me: *sirens*, or *peaceful*?', 'Então me diz: *sereias*, ou *pacíficas*?'),
 (0, 'And the next time you open *Genesis six*, | *remember*:', 'E da próxima vez que você abrir *Gênesis seis*, | *lembra*:'),
]
