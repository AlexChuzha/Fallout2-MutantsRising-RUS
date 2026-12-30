#BRICK IN THE WALL
#..................... By Jinx.
#NOTE: The '1000's are for female specific interaction.

#DESCRIPTION: ONLY ENABLED AFTER DUDE FLOAT HAS APPEARED.
{100}{}{Ловушек обнаружить не удалось.}
{101}{}{Здесь кладка заметно хуже, чем по соседству. Чтобы разобраться, в чем дело, примените навык "Ловушки".}

#SCREEN MESSAGES
{102}{}{Из канализации доносятся сдавленные крики ужаса. Похоже, пробуждение у Луиджи было не из приятных.} #Given if Dude is topside '22:00' when the rats break through the wall. +50xp, -4 Karma.
{103}{}{Да вам лечиться надо.} #Given if Dude stays and watches Luigi being killed by the rats. +50xp, -8 Karma.
{105}{}{Луиджи Сантьяго мертв.}

#FLOATS: APPEARS OVER DUDE IF PER:>=7 OR PERK: AWARENESS. WALL PIECE CAN NOW BE INTERACTED WITH.
{110}{}{[Кирпичи над самодельной лежанкой держатся куда хуже остальных...]}
{111}{}{Осмотрите ветхую кладку с помощью навыка "Ловушки".}
{112}{}{Не трогай!}
{113}{}{А ну отойди оттуда!}
{114}{}{Да убери ты свои чертовы руки от стены!}

#FLOATS: USED BY GIANT RATS AND PIG RATS AFTER KILLING LUIGI SANTIAGO.
{120}{}{*Хрум-хрум-хрум*}
{121}{}{*Чавк* *Ням-ням-ням*}

#---NORMAL DUDE NODES---

#NODE_001: Used upon interaction with wall. Enabled after Dude has noticed the wall with PER:>=7 OR Perk: Awareness.
{200}{}{[Раствор между кирпичами здесь крошится куда сильнее, чем в остальной стене. Если его выскрести, крысам с той стороны останется лишь немного поработать зубами...]}
{201}{}{[Выскрести раствор между кирпичами]} #Fade-out-fade-in screen. N002
{202}{}{[Оставить стену в покое]} #end

#NODE_002
{210}{}{[Вы выскребли раствор. Кирпичи еле держатся. Как стемнеет и крысы выйдут на промысел, того, кто спит на лежанке, наверняка навестят незваные гости... Хотите дождаться ночи и посмотреть на веселье?]}
{211}{}{[Спрятаться и ждать]} #Fade-out-fade-in screen, placing Dude in the north-western corner of the dead end corridor. Forward game-time to '22:00'. N004.
{212}{}{[Уйти]} #end. Set greeting node to N003

#NODE_003
{220}{}{[Хотите спрятаться и дождаться нападения крыс?]}
{221}{}{[Да. Спрятаться и ждать]} #Fade-out-fade-in screen, placing Dude in the north-western corner of the dead end corridor. Forward game-time to '22:00'. N004.
{222}{}{[Нет. Уйти]} #end

#NODE_004: Note that if Dude waits in the sewers outside of dialogue after sabotaging the wall, he/she will be placed in the north-western corner of the dead end corridor when the clock strikes '22:00' and this node is force-initiated.
{230}{}{[Луиджи укладывается на ночлег. Едва раздается храп, как за стеной начинается тихая возня. Кирпичи медленно подаются вперед. Вдруг из дыры выскакивает вонючий свинокрыс и вцепляется Луиджи в лицо. С отчаянным криком Луиджи пытается отодрать от себя тварь. Еще три крысы протискиваются в дыру и с остервенением рвут ему живот зубами и когтями. Не проходит и минуты, как свинокрыс с хрустом перегрызает Луиджи горло. Луиджи еще пытается отползти, отгоняя крыс от вывалившихся кишок. Вы прячетесь в тени, но в последний миг ваши взгляды встречаются. Луиджи перестает отбиваться. Голодные твари делают свое дело.]}
{231}{}{[Конец]} #Give Dude screen message '103'. Kill NPC Luigi Santiago. Place three Giant Rats and one Pig Rat at his corpse. The rats stay at the corpse and won't go hostile unless Dude actually attacks them first.

#---DUMBDUDE NODES---

#NODE_005: Used upon interaction with wall. Enabled after Dude has noticed the wall with PER:>=7 OR Perk: Awareness.
{300}{}{[Здесь стенка какая-то слабенькая. Может, помочь пушистикам пробраться сюда, пока Луи-джи не видит?]}
{301}{}{[Тихонько выковырять серую штуку между кирпичами]} #Fade-out-fade-in screen. N002
{302}{}{[Оставить стену в покое]} #end

#NODE_006
{310}{}{[Серой штуки больше нет, кирпичики еле держатся. Когда Луи-джи уснет, а пушистики проснутся и побегут по своим ночным делам, они наверняка обрадуются новой дырке. Хотите дождаться ночи и посмотреть?]}
{311}{}{[Спрятаться и ждать]} #Fade-out-fade-in screen, placing DumbDude in the north-western corner of the dead end corridor. Forward game-time to '22:00'. N004.
{312}{}{[Уйти]} #end. Set greeting node to N003

#NODE_007
{320}{}{[Хотите спрятаться и подождать, пока нападут пушистики?]}
{321}{}{[Да. Спрятаться и ждать]} #Fade-out-fade-in screen, placing DumbDude in the north-western corner of the dead end corridor. Forward game-time to '22:00'. N004.
{322}{}{[Нет. Уйти]} #end

#NODE_008: Note that if DumbDude waits in the sewers outside of dialogue after sabotaging the wall, he/she will be placed in the north-western corner of the dead end corridor when the clock strikes '22:00' and this node is force-initiated.
{330}{}{[Луи-джи ложится и вскоре начинает храпеть. За стенкой тихонько скребутся пушистики. Кирпичики ползут вперед. Вдруг из дырки вылезает толстый розовый пушистик без шерсти и вцепляется Луи-джи в лицо. Луи-джи страшно кричит и пытается его отодрать. Следом лезут еще три пушистика поменьше, с шерстью. Грызут и царапают Луи-джи живот, будто ищут там конфеты. Лысый пушистик с хрустом перегрызает Луи-джи горло. Тот пытается отползти и отогнать пушистиков от своих красных, липких проводков. Все быстро кончается. А у вас внутри как-то странно щекочет.]}
{331}{}{[Конец]} #Give DumbDude screen message '103'. Kill NPC Luigi Santiago. Place three Giant Rats and one Pig Rat at his corpse. The rats stay at the corpse and won't go hostile unless DumbDude actually attacks them first.
