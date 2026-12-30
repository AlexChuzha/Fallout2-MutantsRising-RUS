#CASEY: GROOMC16
#..................... By Jinx.
#NODES 001 - 004: NODES USED IF DUDE HAS BEEN KICKED OUT OF BAR.
#LINE_1000+: Dudette Only.

#DESCRIPTION
{100}{}{Вы видите здоровенного темнокожего мужчину. На нагрудной табличке написано "Кейси".}
{101}{}{Вы видите Кейси, вышибалу.}
{102}{}{Сразу видно, что этот здоровяк работает вышибалой. Взгляд у него серьезный, а улыбка приветливая.}

#SCREEN MESSAGES
{103}{}{Вас вышвырнули из бара "Барракуда".} #Given if Dude is thrown out of bar.

#WARNING FLOAT IF DUDE HAS WEAPON EQUIPPED
{150}{}{Сэр, уберите оружие. Живо.} #First warning. Only Dude.
{151}{}{Мэм, уберите оружие. Живо.} #First warning. Only Dudette.
{152}{}{Повторять не буду. Убери. Свое. Оружие.} #Final warning.
{153}{}{Все, я тебя предупреждал. Проваливай, сопляк.} #fade-to-black and place Dude outside of Barracuda Bar. Give screen message '103'. NPC J and Casey will force node001 or node003 for the next 12 ingame hours before Dude can freely enter again.

#FLOATS: STEAL FAIL
{160}{}{У меня такие штуки не пройдут.}
{161}{}{Руки прочь! А теперь проваливай!} #fade-to-black and place Dude outside of Barracuda Bar. Give screen message '103'. NPC J and Casey will force node001 or node003 for the next 12 ingame hours before Dude can freely enter again.

#FLOATS: DENY INTERACTION WITH OBJECT
{170}{}{Не трогай. Дважды говорить не буду.}
{171}{}{Все, с меня хватит. Лучше тебе здесь пока не показываться.} #fade-to-black and place Dude outside of Barracuda Bar. Give screen message '103'. NPC J and Casey will force node001 or node003 for the next 12 ingame hours before Dude can freely enter again.

#FLOATS: RANDOM TALK-TO FLOATS
{180}{}{Добро пожаловать в бар "Барракуда".}
{181}{}{Ну да. А сам бар, он там, внутри.}
{182}{}{Заходи, выпей, потрави байки. Отдохни, в общем.}
{183}{}{Вышибала, швейцар, встречающий... Выбирай, что больше нравится. У меня все неплохо выходит.}
{184}{}{Будешь прилично вести себя в "Барракуде" - станем лучшими друзьями. Идет?}
{185}{}{А что, стоять тут целый день не так уж плохо. Пока тень есть, по крайней мере.}
{186}{}{Не бойся, за вход не берем. Проходи.}
{187}{}{Если встретишь там мистера Монзола, поболтай с ним. Вот уж кого послушать одно удовольствие.} #Disable if NPC Far-Fetch-Fred is dead.
{188}{}{И насчет нашей хорошенькой официанточки чтоб ни-ни, понятно?} #Male Dude only. Disable if NPC Lucy is dead OR Quest: Lucy, You're Not Home? is active.
{189}{}{Люси милая девчонка, только в голове у нее ветер.} #Disable if NPC Lucy is dead OR Quest: Lucy, You're Not Home? is active.
{190}{}{Люси больше нет... Будь прокляты ублюдки, которые ее у нас отняли.} #Only used if NPC Lucy is dead.
{191}{}{Всегда рад вам, сэр.} #Reputation Title: Proletarian Vanguard. Dude only.
{192}{}{Всегда рад вам, мэм.} #Reputation Title: Proletarian Vanguard. Dudette only.
{193}{}{Круто Мейсон за дело взялся... Ну, хоть закончилось все.} #Reputation Title: Proletarian Vanguard
{194}{}{*Принюхивается* Черт, а на улицах до сих пор кровью несет.} #Reputation Title: Proletarian Vanguard
{195}{}{Добро пожаловать в "Барракуду", помощник.} #Reputation Title: Honorary Deputy
{196}{}{Передай капитану Баску, пусть заглянет как-нибудь на пиво. Ему бы почаще с простым народом общаться.} #Reputation Title: Honorary Deputy
{197}{}{Только без вольностей там. Правила для всех одни.} #Reputation Title: Honorary Deputy
{198}{}{Многим тебе город обязан. Чертовски многим.} #Reputation Title: Honorary Deputy
{199}{}{Только попробуй там что-нибудь выкинуть - пожалеешь.} #Reputation Title: Flunky. Disable all other talk-to floats.
{200}{}{Я тебе не дружок, сопляк.} #Reputation Title: Flunky. Disable all other talk-to floats.
{201}{}{Выпить хочется? Ну так иди внутрь и не трать мое время, черт возьми.} #Reputation Title: Flunky. Disable all other talk-to floats.
{202}{}{Крышки, они и в дерьме крышки. *Сплевывает*} #Reputation Title: Flunky. Disable all other talk-to floats.

#FLOATS: FRENZY PISSED RANDOM TALK-TO FLOATS
{210}{}{Не знаю, что тут у тебя стряслось, но на теплый прием можешь не рассчитывать.}
{211}{}{Есть дело в баре? Веди себя прилично, и я *постараюсь* тебя не заметить.}
{212}{}{Извини, но раз вы с Бешеной не поладили, то все... Кранты тебе.}

#------NODES USED IF DUDE HAS BEEN KICKED OUT OF BAR------

#node001: Greeting node force initiated if Dude tries to approach/walk past NPC. Disable after 12 in-game hours.
{300}{}{Сэр, обратно я вас пока не пущу. Прогуляйтесь, подумайте над своим поведением, потом попробуйте еще раз. Идет?}
{1000}{}{Мэм, обратно я вас пока не пущу. Прогуляйтесь, подумайте над своим поведением, потом попробуйте еще раз. Идет?}
{301}{}{Да что за чушь! Пусти меня обратно.} #node002
{302}{}{Ладно. [Уйти]} #end. Force Dude back two hexes.

#node002
{310}{}{Ты со мной таким тоном не разговаривай, ясно? Чем скорее уйдешь и проспишься, тем скорее мы с тобой опять станем друзьями.}
{311}{}{Да плевать. [Уйти]} #end. Force Dude back two hexes.

#node003: Greeting node force initiated if Dude tries to approach/walk past NPC. Dude has reputation title 'Flunky'. Disable after 12 in-game hours.
{320}{}{Вали отсюда, говнюк. Что-то мне пока не хочется пускать тебя обратно.}
{321}{}{Ты точно хочешь связываться с друзьями Джеймса?} #node004
{322}{}{Да пошел ты. [Уйти]} #end. Force Dude back two hexes.

#node004
{330}{}{Ха! Да я таких говнюков, как ты, не боюсь. Иди постращай кого-нибудь другого.}
{331}{}{Да пошел ты. [Уйти]} #end. Force Dude back two hexes.

----------------------------------