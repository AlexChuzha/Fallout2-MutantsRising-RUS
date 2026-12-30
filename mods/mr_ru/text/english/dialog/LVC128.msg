#########################################################################################
# This is the dialogue file for Deuter, the treasure trove guardian of Radfolk (LVC128)	#
# This file is written for Fallout 2 total conversion mod, Mutants Rising by skye sken	#
#########################################################################################

# SPECIFIC SCRIPTING

# Deuter falls asleep randomly every 10-30 seconds for 20-30 seconds. When he is sleeping, he floats characteristic snoring floats and his vigilance is lowered significantly, making it easier for Dude to sneak past him.


# NPC DESCRIPTIONS & QUEST MESSAGES

{100}{}{Вы видите долговязого гуля.}
{101}{}{Вы видите Дейтера.}
{102}{}{С него словно живьем содрали кожу!}


# FLOATS

# Dude uses lockpick skill on the treasure trove door AND Deuter is awake
{150}{}{Прекрати.}
{151}{}{Кому сказано?} #hostile

# Deuter is asleep while Dude tries to initiate conversation
{152}{}{Хр-р-р-р...}
{153}{}{Хр-р... ХР-Р-Р...}
{154}{}{*Ворчит* Хр-р-Р-р... *Бормочет*}

# Dude is seen pilfering the lock or picks up an item after being let into the vault
{155}{}{Вор!} #hostile

# Dialogue-ending floats
{156}{}{Ха-ха. Катись отсюда, пока я тебе нос не расквасил.}
{157}{}{Как только Гейб назовет кого-то из гладкокожих своим другом, я начну сниматься в нижнем белье для "Кошачьей лапки".}


# DIALOGUE 

#node001 --> introduction + return; open this node immidiately if Dude tampers with the door and Deuter sees that
{200}{}{Я Дейтер. Стерегу нашу сокровищницу. Гладкокожим вход закрыт. Вздумаешь ломать дверь - ТЕБЯ поломаю.}
{201}{}{Сокровищницу?} #node003  remove this option after it has been asked once: 
{202}{}{Можешь со мной поторговать?} #if Gabriel has allowed it or Dude has won the game, go to shop and then node002, if not go to node004
{203}{}{У меня все по твоему списку.} #node008  if Dude has 4 x fruit, 1 x inflatable doll and 2 x Ghoul's Gold: remove them: 
{204}{}{Напомни, что там у тебя в списке?} #node012  if Dude has 4 x fruit, 1 x inflatable doll and 2 x Ghoul's Gold: remove them: 
{205}{}{Неважно.} #end

#node002
{210}{}{Хм.}
{211}{}{Покажи-ка еще раз свои сокровища.} #open shop and return to this node afterwards
{212}{}{До свидания.} #end

#node003
{220}{}{Да так, куча хлама. Гладкокожим тут ничего интересного не найти. Мы ж тут бедны как церковные мыши. Все, что у нас есть, кто-то когда-то выбросил.}
{221}{}{А я все же хочу посмотреть.} #if Gabriel has allowed it or Dude has won the game, go to shop and then node002, if not go to node004
{222}{}{Тогда не буду тебя беспокоить.} #end

#node004
{230}{}{Мы с гладкокожими не торгуем. Пока Гейб не даст добро.}
{231}{}{Гейб? Ты про Габриэля? Да мы с ним старые друзья. Он наверняка не против.} #speech 45%: end: spawn float 157
{233}{}{С гладкокожими не торгуете? А если я тоже изуродую себе рожу и превращусь в ходячую колбасу, тогда сторгуемся?} #INT 6+: end: spawn float 156
{234}{}{Любишь азартные игры? Давай сыграем, скоротаем время.} #node005  disable if Dude has lost a challenge to Deuter already: 
{235}{}{А давай ты меня впустишь и никому не придется умирать?} #end: spawn float 156
{236}{}{Жаль. Ну что ж, увидимся.} #end

#node005
{240}{}{Хм. Во что сыграем?}
{241}{}{В кости. Если я выиграю, покажешь свой товар.} #node009  allow if Dude has a pair of dice or loaded dice: 
{242}{}{В покер. Если я выиграю, покажешь свой товар.} #node009  allow if Dude has a deck of cards or a deck of marked cards; 
{243}{}{Кто кого перепьет! Свалишься под стол раньше меня, будешь со мной торговать.} #node010  if Dude has five alcohol items: 
{244}{}{Давай на руках поборемся. Проиграешь, будешь со мной торговать.} #node006
{245}{}{А давай я буду бить тебя, пока не сдохнешь? Веселая игра.} #end: spawn float 156
{246}{}{А впрочем, не стоит.} #end

#node006
{250}{}{*Фыркает* С тобой? Брось. Я тебе руку как веточку сломаю.} #if STR less than 7
{251}{}{Еще бы! Да я тебя сейчас в лепешку, сопля! [Напрягает жилистые руки.]} #if STR 7-8 not Bruiser
{252}{}{Хе, а это может быть забавно. Ладно, давай.} #if STR 9+ or 7+ and Bruiser trait
{253}{}{[Побороться с ним на руках]} #node007
{254}{}{Забудь.} #end

#node007 --> Fade to Black and Back
{260}{}{[В пылу титанической схватки вы нечаянно отрываете ему руку. Кровь брызжет во все стороны. Дейтер в ужасе визжит.] А-а-А-А-А-р-р-гх!!!} #if STR 10, Bruiser and Heavy Handed
{261}{}{У-у-ух... *Бряк* Уф... Фух... Черт. Не могу поверить, что продул какой-то гладкокожей мелюзге.} #if STR 7+
{262}{}{Н-н-н-н... *Тук* Ха-ха, моя взяла! Размазня, размазня, дважды размазня!} #if STR less
{263}{}{Ура.} #node008  if won: 
{264}{}{[Потереть запястье] Черт.} #node011  if lost: 
{265}{}{Ой.} #if you ripped his arm off: end: the ghoul town goes hostile and cripple Deuter's right hand

#node008 --> Allow trading with Deuter in the future
{270}{}{[Ворчит.] Ладно. Я человек слова. Можем поторговать, если хочешь.}
{271}{}{Отлично. Показывай, что у тебя есть.} #node002  open shop, then go to 
{272}{}{Не сейчас.} #end

#node009 --> FTBAB; do a LUCK + Gambling check
{280}{}{[Партия длится недолго. Удача в итоге на вашей стороне. Дейтер разочарованно ворчит.] Тьфу...} #if win
{281}{}{[Партия длится недолго. Удача отворачивается от вас.] Да! Вот это я понимаю!} #if loss
{282}{}{Ура!} #node008  if win: 
{283}{}{Вот досада.} #node011  if loss: 

#node010 --> FTBAB --> remove five alcohol items from Dude's inventory --> Do and END check vs Deuter's --> heavily intoxicate Dude
{290}{}{[Вы пьете как в последний раз. Вскоре вы с грязным гулем хохочете невесть над чем. Еще несколько бутылок, и Дейтер начинает клевать носом, а затем крепко засыпает.]} #won
{291}{}{[Вы пьете как в последний раз. Вскоре вы с грязным гулем хохочете невесть над чем. Еще несколько бутылок, и вас клонит в сон. Вы отключаетесь прямо на полу.]} #lost
{292}{}{Сладких снов.} #won: end: put Deuter to sleep for a few hours
{293}{}{Хр-р-р...} #lost: end, advance time 3h

#node011
{300}{}{Я выиграл. Теперь загадываю желание. Принеси-ка мне вкусных фруктов. Штуки четыре. Еще хочу резиновую бабу и пару бутылок пива "Золото гуля". Принесешь - тогда, может, я и покажу тебе наше добро. Слышишь? *Может*.}
{301}{}{[Конец]} #end

#node012
{310}{}{Принеси четыре вкусных фрукта. Еще хочу резиновую бабу и пару бутылок пива "Золото гуля". Принесешь - тогда, может, я и покажу тебе наше добро. Слышишь? *Может*.}
{311}{}{[Конец]} #end