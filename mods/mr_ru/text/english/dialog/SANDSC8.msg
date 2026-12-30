#Isaac, Taylor and Zac, the dumb cannibalistic Supermutants
#Red Sands, level 1
#By Ardent

{100}{}{Вы видите супермутанта.}
{101}{}{Вы видите Айзека.}
{102}{}{Чудище обезумело от голода. Но, судя по бугрящимся мышцам, сил у него не убавилось.}

# dude entering the floor
{150}{}{Ой-ой. Держаться бы мне от них подальше.}

# display_msg
{160}{}{Вы слышите тиканье бомбы.}

#These are floats for the scripted cutscene. Actors who utter a given float are assigned above each line/series of lines.
#Leave a couple of seconds between each float.
#ISAAC - stands in front of Orrell's doors.
{200}{}{ОТКРЫВАЙ!}#play punch animation
{201}{}{ОТКРОЙ! ДВЕРЬ!}#play punch animation
{202}{}{ЩАС ЖЕ! ОТКРОЙ!}#play punch animation, then longer pause
#TAYLOR - stands next to Isaac
{203}{}{Можа, люди боятся?}
#ISAAC
{204}{}{А?}
#TAYLOR
{205}{}{Дай я.}
#ISAAC
{206}{}{Нгр-р-р!}
#TAYLOR
{207}{}{Дай!}
#ISAAC
{208}{}{Хр-рм!}#steps away from the door. Taylor moves in to the door.
#TAYLOR
{209}{}{Мы людей не трогать... если пустишь!}
{210}{}{Открывай, друг. Мы друзья.}
{211}{}{Чего человек дверь не открыть? Другу?}
{212}{}{ОТКРОЙТЕ ДВЕРЬ, ЖАЛКИЕ ЛЮДИШКИ!}#play punch animation
#ISAAC
{213}{}{Дурость какая! Чего мы собачью жратву не едим, как все?!}
#TAYLOR
{214}{}{Они не делятся! Ты больно тупой!}
#ISAAC
{215}{}{А ты умный?!}
#TAYLOR
{216}{}{Ага. Я умный. А они *думают*, я тупой, как ты.}
{217}{}{Потому что мы братья!}
#ZAC
{218}{}{*Скулит*}
#TAYLOR
{219}{}{Знаю, жрать хочешь! Знаю!}
#ISAAC
{220}{}{Чего делать будем?}
#TAYLOR
{221}{}{Мы дверь бабахнем! ЗАК!}
#ZAC
{222}{}{?}
#TAYLOR (stepping away from the door)
{223}{}{Дверь бабахни, Зак!}
#ZAC (moves in to the door)
{224}{}{БАБАХ!}
#ZAC -> when standing next to the door, play punch animation. Set a timer to 10 seconds and make Zac step back from the door.
#After 10 seconds, there is an explosion and the doors vanish. Lt. Orrell is immediatelly killed. The Vermillion League soldiers attack the mutants.

#Float when Isaac sees Dude (no human companions)
{250}{}{Чего?! ЧЕЛОВЕК!}#hostile
#Float when Isaac sees Dude (at least one human companion is present)
{251}{}{Чего?! ЛЮДИ!}

#TAYLOR
{500}{}{Вы видите супермутанта.}
{501}{}{Вы видите Тейлора.}
{502}{}{Бледный супермутант с туповатым выражением лица.}

#Float when Taylor sees Dude (no human companions)
{505}{}{Гляди! ЕДА!}#hostile
#Float when Taylor sees Dude (at least one human companion is present)
{506}{}{Уа-а-ар-р! Жрать людей!}

#ZAC
{1000}{}{Вы видите супермутанта.}
{1001}{}{Вы видите Зака.}
{1002}{}{Этот супермутант заметно мельче двух своих приятелей и с виду еще глупее. Пожалуй, перед вами самый тупой супермутант на свете.}

#Float when Zac sees Dude (no human companions)
{1005}{}{Мн-у-у-ух!}#hostile
#Float when Zac sees Dude (at least one human companion is present)
{1006}{}{Ам-м... Ар-р-р... Нгр-р!}
