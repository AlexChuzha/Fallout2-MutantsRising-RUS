#########################################################################################
# This is the dialogue file for Paladin Edwards, the man who knew too much (CEDC7).	#
# This .txt is written for Fallout 2 total conversion mod, Mutants Rising by skye sken	#
#########################################################################################

### SPECIFIC SCRIPTING ###

# Edwards or his briefcase shouldn't be present in the hideout until Dude has either one of the two quests ('These Papers are all Wrong, Andy' or 'Tying up Loose Ends')
# If Dude brings Edwards to the Entrance map while he is a temporary follower, the whole Brotherhood should become hostile towards Dude & Edwards (the quest obviously fails)


### NPC DESCRIPTIONS & QUEST MESSAGES ###

{100}{}{Вы видите паладина.}
{101}{}{Вы видите паладина Эдвардса.}
{102}{}{Он напряжен, замкнут и все время настороже.}


### FLOATS ###

# If Dude decides to kill Edwards
{150}{}{Так просто я вам не дамся!}

# If Dude tries to sweet talk Edwards
{151}{}{Твоя ложь тебя не спасет, прихвостень!}

# Edwards notices Dumb Dude and goes hostile (no dialogue)
{152}{}{Еще громилы Уэзерса?! К оружию!}

# If Dude brings Edwards (as a temporary companion) into the Entrance map, the gate guards should spawn this line and the whole Brotherhood becomes hostile
{153}{}{А вот и предатель, которого искал Уэзерс! Взять их!}

# If Edwards somehow survives the battle at the entrance map, he should spawn this line at some point after the combat and become hostile toward Dude (and no longer be a companion ofc)
{154}{}{Вы все испортили! Нас заметила охрана. Теперь из-за вас Братство обречено... Вы мне за это заплатите.}

# Spatial floats
{155}{}{Нельзя, чтобы нас заметила охрана у входа. Сразу пристрелят. Пойдем через канализацию.}
{156}{}{Осторожно, впереди подручные Уэзерса!}
{157}{}{Лучше оставить ваших спутников здесь. На базу их не пустят.}

# Talk-to Floats while Edwards is a temporary companion
{160}{}{Поспешим.}
{161}{}{Нам здесь нельзя задерживаться.}
{162}{}{Это важнее, чем наши с вами жизни.}
{163}{}{Идите вперед, я за вами.}
{164}{}{Если встретим сопротивление, не останавливайтесь.}

# Talk-to Floats after Coup d'Etat when Edwards has relocated to the correction center
{170}{}{Спасибо, } #insert player name + 171
{171}{}{.}
{172}{}{Братство перед вами в неоплатном долгу.}
{173}{}{Рад снова видеть вас, друг мой.}
{174}{}{Вы выручили нас в самый тяжелый час.}


# Float sequence while Weathers' cronies are walking away
{180}{}{Вот это да. Я знал, что Андерсон умен, но чтобы так все предусмотреть...} # Edwards
{181}{}{Вы шутите? Да это же чистой воды выдумка! Еще чуть-чуть, и подручные Уэзерса сделали бы из нас решето!} # Dude
{182}{}{А... Вот как... Что ж, спасибо, что вытащили нас из такой передряги!} # Edwards
{183}{}{Идем дальше!} # Dude


### DIALOGUE ###

#node001
{200}{}{Стойте! Что вы тут делаете?}
{201}{}{Паладин Эдвардс, если не ошибаюсь? Мне велели найти вас. Нужны доказательства вины Уэзерса.} #if 'These Papers are all Wrong, Andy': node002
{202}{}{У вас есть улики против моего начальника, Уэзерса. Я хочу их получить.} #if 'Tying up Loose Ends': node005
{203}{}{Я здесь, чтобы вас убить.} #end: float line 150: hostile
{204}{}{Ничего. Я уже ухожу.} #node007

#node002
{210}{}{Наконец-то Андерсон прозрел! Но... Не знаю, можно ли вам доверять. Как вы меня нашли?}
{211}{}{Дарси подсказала, где вас искать.} #if Dude has talked to Darcy about Edwards: node004
{212}{}{По моим прикидкам, вы должны были быть где-то недалеко от города.} #node003
{213}{}{Просто счастливое совпадение.} #node003

#node003
{220}{}{Кто вас послал?}
{221}{}{Андерсон.} #node004
{222}{}{Уэзерс.} #end: float line 150: hostile
{223}{}{Не ваше дело.} #end: float line 150: hostile

#node004
{230}{}{Придется поверить вам на слово. Надо как можно скорее доставить этот портфель Андерсону. От этого зависит судьба всего Братства.}
{231}{}{Тогда не будем терять времени. За мной.} #end: Edwards becomes temporary companion
{232}{}{Занятно. Дайте-ка я вырву портфель из ваших остывших рук.} #end: float line 150: hostile

#node005
{240}{}{Нет! Где же ваша честь, ваше чувство долга?! Неужели вы не видите, что Уэзерс нас погубит?!}
{241}{}{У меня ни того, ни другого. Улики давайте.} #node006
{242}{}{Не нам с вами судить Уэзерса. Второй раз я вежливо просить не буду.} #node006
{243}{}{Послушайте, я не хочу кровопролития. На каких условиях вы отдадите мне улики?} #node006
{244}{}{Я как раз на это и надеюсь. Жаль, вы уже не увидите, как обратится в прах все, что вы строили.} #end: hostile

#node006
{250}{}{Вы их не получите. Лучше умру.}
{251}{}{Подумайте хоть секунду. Стоит ли отдавать жизнь за орден, который и так дышит на ладан? Отдайте мне улики - и уйдете живым.} #if speech 90%+: node012
{252}{}{Все меняется, Эдвардс. При новых порядках Уэзерса таким, как вы, места не будет. Но умирать незачем. Просто уйдите, и весь этот кошмар закончится.} #if INT 7+ OR Smooth Talker OR Negotiator: node012
{253}{}{Вы дурак. Дайте мне улики, и я сохраню вам жизнь.} #if speech under 90%: end: hostile: float line 150
{254}{}{Тогда умрите.} #end: hostile: float line 150

#node007
{260}{}{Боюсь, вы слишком много видели, чтобы я вас вот так отпустил. Так что спрошу еще раз. Что вы здесь делаете?}
# insert here the same options as in node001 except 204

#node008
{270}{}{[Он угрюмо смотрит на вас, потом вздыхает.] Безнадежно, да? Улики против Уэзерса здесь, в этом портфеле. Он заминирован, но я его обезврежу, если вы дадите мне уйти.}
{271}{}{Даю слово. Обезвредьте портфель.} #node009
{272}{}{Тьфу. От вашей трусости меня тошнит. Пожалуй, я все-таки от вас избавлюсь.} #end: hostile: float line 150

#node009 --> FTBAB: Advance time 5min: Move Disarmed Edwards' briefcase to Dude's inventory
{280}{}{Готово. Теперь я пойду. [Выжидающе смотрит на вас.]}
{281}{}{Ступайте.} #end: FTBAB; Remove Edwards critter from the game
{282}{}{Планы изменились. Теперь, когда портфель обезврежен, пора выполнить одно обещание. [Напасть]} #end: hostile: float line 150; -25 Karma

#node010 --> After Rotten Apples, after Weathers is dead; do this talk only once. After Dude exits this dialogue in any way, do a FTBAB and have Edwards teleport into the corrections center, near Senior Paladin Joseph (Edwards is his ward)
{290}{}{Без вас мы бы, пожалуй, не справились. Спасибо.}
{291}{}{Всегда к вашим услугам.} #node011
{292}{}{Куда ни сунусь, всюду чудом остаюсь в живых.} #node011

#node011
{300}{}{Пожалуй, загляну к Джозефу. Он обрадуется, когда узнает, что я все-таки не предатель.}
{301}{}{[Готово]} #end

#node012
{310}{}{Ошибаетесь. Я сегодня умирать не собираюсь. А вот вы умрете.}
{311}{}{Может, меня вы и убьете, но Уэзерс знает об этом месте и уже окружил его. Не договоритесь со мной - вам отсюда не выбраться. Отдайте улики, и я ручаюсь, что вас выпустят. Начнете новую жизнь где-нибудь еще.} #if Barter 85%: node008
{312}{}{Пожалуйста, не надо, Эдвардс. Я не хочу вас убивать, но убью, если вы не оставите мне выбора.} #end: hostile: float line 151
{313}{}{Посмотрим.} #end: hostile: float line 150