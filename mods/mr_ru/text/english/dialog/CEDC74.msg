#########################################################################################
# This is the dialogue file for the Mysterious Merchant in Cedar City entrance (CEDC74)	#
# This file is written for Fallout 2 total conversion mod, Mutants Rising by skye sken	#
#########################################################################################

# SPECIFIC SCRIPTING

# This critter should be located near the caravans on the entrace map town square
# Appearance is male in leather jacket, and is wearing a power fist.
# Is accompanied by three armed guards in red combat armor.
# Attacking him makes all of Brotherhood hostile.
# Sells specialized tech, books, meds, drugs, tools, and sometimes very rare weapons & armor (like Tesla Armor) for very high prices.
# He should only be present every other week.


# NPC DESCRIPTIONS & QUEST MESSAGES

{100}{}{Вы видите торговца. С виду нездешний.}
{101}{}{Вы видите торговца Мирмидона.}
{102}{}{Обаятельный красавец с легкой улыбкой на губах.}

{105}{}{Вы продали Мирмидону чертежи винтокрыла.}


# FLOATS

# pickpicket failure
{150}{}{Смирно!} #hostile



# DIALOGUE

#node001
{200}{}{Добрый день. Желаете поторговать?}
{201}{}{Конечно. Что у вас есть?} #open shop, then go to node003
{202}{}{У меня тут, э-э... те самые чертежи для вас.} #if Dude has the vertibird blueprints and the quest to return them: 
{203}{}{Вы кто?} #node002 -> Disable this option after it has been asked once
{204}{}{Ой, извините.} #end
{205}{}{Ды-ы!} #if dumb: trade, then go to node003
{206}{}{А-ы.} #if dumb: end

#node002
{210}{}{Зовут меня Мирмидон. Вожу караваны.}
{211}{}{А сами вы откуда?} #node004
{212}{}{А что это у вашей охраны за красная броня?} # node007 ?
{213}{}{Можно взглянуть на товар?} #open shop, then go to node003

#node003
{220}{}{Приятно иметь с вами дело.}
{221}{}{Покажите-ка товар еще раз.} #open shop, then return to this node again
{222}{}{Ищо.} #if dumb: open shop, then return to this node again
{223}{}{[Уйти]} #end

#node004
{230}{}{Мой дом - Солт-Лейк-Сити.}
{231}{}{Где это?} #node005
{232}{}{Что это за город?} #node007
{233}{}{Интересно. Давайте торговать.} #open shop, then go to node003
{234}{}{Приятно было поболтать, но мне пора бежать.} #end

#node005
{240}{}{Далеко на севере, за горами. Мне очень жаль, но у нас не слишком жалуют чужаков. По правде говоря, на наши земли вообще никого не пускают.}
{241}{}{А кто это "мы"?} #node007
{242}{}{Почему?} #node006
{243}{}{Ну, спасибо. Зря ноги бить не придется. До свидания.} #node008 --> If Dude is clad in Power Armor end dialogue instead

#node006
{250}{}{Такой у нас порядок. Еще раз прошу простить. Зато торгуем мы с превеликим удовольствием.}
{251}{}{И кто же вы такие?} #node007
{252}{}{А вот поторговать можно.} #open shop, then go to node003
{253}{}{Как загадочно. Ну, не буду вас задерживать.} #node008 --> If Dude is clad in Power Armor end dialogue instead

#node007
{260}{}{Скажем так, я представляю интересы купцов своего города. На этом и остановимся. Большего мне говорить не положено.}
{261}{}{Ладно. Поторгуем?} #open shop, then go to node003
{262}{}{Вот досада. Ну, до встречи.} #node008 --> If Dude is clad in Power Armor end dialogue instead

#node008
{270}{}{Послушайте, вы вроде бы не из местных. Вы как-то связаны с Братством?}
{271}{}{Да, мы с Братством в хороших отношениях. А что?} #node009
{272}{}{Нет, я здесь недавно. А что?} #node010

#node009
{280}{}{Да ничего. Просто так, чтобы поддержать разговор. Что ж, до встречи.}
{281}{}{[Готово]} #end

#node010
{290}{}{Вам уже доводилось бывать в самом городе?}
{291}{}{Пока нет, но я туда попаду.} #node011
{292}{}{Нет, ни разу.} #node011
{293}{}{Э-э... Конечно.} #node011

#node011
{300}{}{А эти штуковины, винтокрылы, вы ведь видели, как они тут летают? Великолепные машины!}
{301}{}{И правда. К чему вы клоните?} #node012
{302}{}{Впервые о таких слышу. А почему вы спрашиваете?} #node009

#node012
{310}{}{У меня на родине есть один приятель. Увлекается механикой, авиацией, аэродинамикой и всем таким. Я, конечно, ни на что не намекаю, но был бы очень признателен, если бы кто-нибудь обронил копию чертежей такого вот винтокрыла.}
{311}{}{Этих чертежей? С удовольствием продам.} #if Dude has the blueprints somehow already: node015
{312}{}{Насколько признательны?} #node013
{313}{}{Посмотрю, вдруг попадутся.} #node014
{314}{}{Какое странное дежавю... Простите, я теперь ни о чем другом думать не могу. До свидания.} #end

#node013
{320}{}{Скажем, на $2000. Без торга.}
{321}{}{Да вот же они. Забирайте.} #if Dude has the blueprints somehow already: node015
{322}{}{Посмотрю, что можно сделать.} #node014
{323}{}{Я подумаю.} #node014

#node014 --> Allow player to return the vertibird plans
{330}{}{Спасибо. И помните, мы просто по-дружески поболтали. Никаких предложений, никаких уговоров. Делиться надо, но язык лучше держать за зубами.}
{331}{}{Само собой.} #end

#node015 --> Remove Vertibird blueprints from player inventory and add $2000 instead, add also 1500 XP and play line 105 in ticker box
{340}{}{О, я смотрю, вы обронили чертежи. А у меня, кажется, мешочек с крышками из кармана выпал. [Ловко передает вам $2000.]}
{341}{}{Спасибо!} #end