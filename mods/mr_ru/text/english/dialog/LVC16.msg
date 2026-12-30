# LVC16_Vicky
# Originally by Exile, and Dude101 before him.
# Shortened by Skye

# NPC DESCRIPTIONS
{100}{}{Вы видите фигуристую барменшу.}
{101}{}{Вы видите Вики, барменшу из "Звездного бара".}
{102}{}{Свои прелести она и не думает скрывать. Ух ты!}

#node001 --> Open dialogue here if no affiliation
{199}{}{Привет, я Вики. Тебе чего налить?}
{200}{}{Чего налить?} #regular
{201}{}{Еще чего-нибудь?} #after shopping
{202}{}{Выпить.} #open shop, then return to this node with response 201
{203}{}{Что это за место?} #remove once asked: node002
{204}{}{Ничего.} #end
{205}{}{Пи-ить!} #barter, go back here.
{206}{}{Ым-мы!} #dumb: end

#node002
{210}{}{У нас наливают всем и лишних вопросов не задают. Ясно?}
{211}{}{Так точно, мэм.} #node001, respond with 201
{212}{}{Как скажешь.} #end

#node003 --> Open once here if Dude is a Brotherhood member, or has a -15 reputation in Vegas, or has killed Dirty Dirk, AND has not completed the Find the Mutant Spy for Duke; allow player to talk to Reynald
{220}{}{Наслышаны о тебе. Поднимись наверх, поговори с Рейнальдом.}
{221}{}{Кто такой Рейнальд?} #node004
{222}{}{Ладно, послушаю, что он скажет.} #end
{223}{}{У меня другие дела.} #end

#node004
{230}{}{Он тут за главного. Ждет тебя.}
{231}{}{Ладно, пойду познакомлюсь.}
{232}{}{Мне это неинтересно.} #end
