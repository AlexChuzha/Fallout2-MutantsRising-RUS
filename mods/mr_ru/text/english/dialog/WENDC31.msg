#########################################################################################
# This is the dialogue file for Stinger guard at the gate and other members (WENDC31).	#
# This .txt is written for Fallout 2 total conversion mod, Mutants Rising by skye sken. #
#########################################################################################

# NPC DESCRIPTIONS AND QUEST MESSAGES

#This is for the fellow at the gate and the few stinger guards.
{100}{}{Вы видите вооруженного охранника.}
{101}{}{Вы видите часового Стингеров.}
{102}{}{Похоже, все вокруг вызывает у него подозрения.}

#This is for a general male stinger
{103}{}{Вы видите решительного мужчину.}
{104}{}{Вы видите одного из Стингеров.}
{105}{}{Похоже, он очень занят.}

#This is for a general female stinger
{106}{}{Вы видите решительную женщину.}
{107}{}{Вы видите одну из Стингеров.}
{108}{}{Похоже, она очень занята.}


# FLOATS

#Talk to: general stinger members
{150}{}{Не мешай.}
{151}{}{У меня сейчас важная работа.}
{152}{}{Что ты здесь делаешь?}
{153}{}{Со Скоттом уже удалось поговорить?}
{154}{}{Ответ - "нет".}
{155}{}{С чужаками торгует Гэри.}
{156}{}{Будь начеку.}
{157}{}{Это не ко мне.}
{158}{}{У меня нет времени.}
{159}{}{Не сейчас.}

#Talk to: general stinger guard
{160}{}{Занимайся своим делом.}
{161}{}{Нам нечего обсуждать.}
{162}{}{Можешь идти.}
{163}{}{Я за тобой слежу.}
{164}{}{Смотри, не наделай глупостей. Потом жалеть будешь.}
{165}{}{Мы за себя постоим.}
{166}{}{Сначала думай, потом делай.}
{167}{}{Заканчивай свои дела и уходи.}
{168}{}{Доверие - роскошь, которую мы не можем себе позволить.}
{169}{}{За тобой наблюдают.}

#Talk to: any stinger after Dude has completed Murdoch's quest
{170}{}{Спасибо за помощь.}
{171}{}{Скотт говорит, тебе можно доверять.}
{172}{}{Мы тебе благодарны.}
{173}{}{*Кивает*}
{174}{}{Я с самого начала тебе доверяю.}
{175}{}{В городе оглядывайся почаще.}
{176}{}{Тебе здесь рады.}
{177}{}{Приятно тебя видеть.}
{178}{}{Здорово.}
{179}{}{Мердок тебя хвалил.}

#Pick pocket failed
{180}{}{Ты что это затеваешь? А ну прекрати.}
{181}{}{Держи вора!}

#Dude is wearing Norman clothes or is Norman
{182}{}{Проваливай! С такими, как ты, у нас дел нет!}


# GENERAL TALK WITH THE GUARD AT THE GATE

#On daytime hours 0700-2059
#node000
{200}{}{В чем дело?}
{201}{}{Что это за место?} #exhaust: node001
{202}{}{Можно войти?} #node002
{203}{}{Я по поручению Вал. Пропустишь?} #exhaust: node002
{204}{}{Мне нужно передать Скотту письмо.}#node002, dude has candice's letter
{205}{}{Дело печальное. Ты сейчас умрешь.} #stingers go hostile
{206}{}{Мне нужно выйти.} #end: transport player outside the fence
{207}{}{Да так, ничего. Извини.} #end

#node001
{210}{}{Если до сих пор не знаешь, значит, тебе и не положено. Отойди от ворот, пожалуйста.}
{211}{}{[Конец]} #end

#node002
{220}{}{Думаю, нет. Уходи.} #if Dude hasn't got Val's module or is reputed as normal or lower in Wendover.
{221}{}{[Он коротко переговаривается с кем-то по рации.] Ладно. Я провожу тебя к Скотту.} #if Dude has the module or has a good reputation in Wendover, or if Dude has visited the Stingers before.
{222}{}{[Он коротко переговаривается с кем-то по рации.] Ладно. Я могу проводить тебя к Скотту, но твоим друзьям придется подождать здесь.}#dude has companions
{223}{}{[Он коротко переговаривается с кем-то по рации.] Ладно. Я могу проводить тебя к Скотту, но пса придется оставить здесь.}#dude only has the dog companion
{224}{}{[Он коротко переговаривается с кем-то по рации.] Ладно. Я могу проводить тебя к Скотту, но твоим друзьям придется подождать здесь. Псу тоже.}#dude has companions + dog
{225}{}{У меня особый приказ - тебя *не* впускать. Уходи, пока еще можешь.} #if Scott's respect for Dude is 0.
{226}{}{Проводи, пожалуйста.} #if allowed: end, then transport Dude near Scott and initiate conversation with him.
{227}{}{[Вздохнуть] Ладно, пусть подождут здесь.}#take to scott, make all party members wait
{2271}{}{[Вздохнуть] Ладно, пусть подождет здесь.}#take to scott, make all party members wait
{228}{}{Хотя нет, лучше не надо.} #if allowed: end
{229}{}{[Конец]} #if doesn't get permission: end


#On night-time hours 2100-0659
#node003
{230}{}{Ночью никого не пускаем.}
{231}{}{Но Скотт сам меня пригласил.} #if invited: node004
{232}{}{Ясно. Тогда до свидания.} #end

#node004
{240}{}{[Он коротко переговаривается с кем-то по рации.] Да, он тебя ждет. Провожу.}
{241}{}{Спасибо.} #if allowed: end, then transport Dude near Scott and initiate conversation with him.


# GENERAL TALK WITH THE GUARD AT THE GATE FOR DUMB DUDES

#On daytime hours 0700-2059
#node005
{250}{}{В чем дело?}
{251}{}{Чего тут такое?} #exhaust: node006
{252}{}{Моя хочет туда.} #node007
{253}{}{У моя волшебная штучка. Вал дала.} #node007
{254}{}{Не-а, балаболка! Моя пошла! Хи-хи!} #end
{255}{}{Моя надо выйти.} #end: transport player outside the fence

#node006
{260}{}{Не думаю, что тебе это нужно знать. До свидания.}
{261}{}{Э, пока. Погоди.} #end

#node007
{270}{}{Думаю, нет. Уходи.} #if Dude hasn't got Val's module or is reputed as normal or lower in Wendover.
{271}{}{[Он коротко переговаривается с кем-то по рации.] Ладно. Я провожу тебя к Скотту.} #if Dude has the module or has a good reputation in Wendover, or has visited the Stingers before.
{272}{}{Здорово!} #if allowed: end, then transport Dude near Scott and initiate conversation with him.
{273}{}{Стой! Моя не хочет!} #if allowed: end
{274}{}{А моя очень-очень-очень хо-о-очет!} #if doesn't get permission: end

#At night
#node008
{280}{}{Ночью никого не пускаем.}
{281}{}{А моя спатки хочет...} #end


# FORCE THIS TALK IF ANY STINGER GUARD NOTICES DUDE SNEAKING INSIDE THEIR BASE AT NIGHT

#node009
{290}{}{Тебе пора уходить.}
{291}{}{Ладно.} #end, transport player outside the fence
{292}{}{А нельзя мне остаться на ночь?} #node010
{293}{}{А ты меня заставь.} #end, stingers go hostile
{294}{}{А моя спать хочет!} #if dumb: end, transport player outside the fence

#node010
{300}{}{Нет.}
{301}{}{Хорошо.} #end, transport player outside the fence
{302}{}{Облом. Тогда уж придется забрать твою голову.} #end, stingers go hostile
