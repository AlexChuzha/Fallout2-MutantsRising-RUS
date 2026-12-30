#Dialogue for NCR15 looters by Ardent. More info here: http://forum.mutantsrising.com/viewtopic.php?f=28&t=317&start=20
#Note that the same script/dialogue is meant for all three looters, but only one of them will bring up the dialogue screen. The rest is just floating messages.

#descriptions
{100}{}{Вы видите нескольких мужчин. Они торопливо распихивают товар по мешкам.}#this is only used in look_at_p_proc until the dialogue is initiated.
{101}{}{Вы видите мародера.}#this appears after dude has talked to the looter and they have made a deal, or are fighting.
{102}{}{Вы видите торговца.}#this appears after dude has talked to the looter and is convinced they are but merchants.
{103}{}{Обычный для пустоши любитель легкой наживы.}#this line goes to description_p_proc
{104}{}{Вы стрясли с мародеров долю добычи, да еще и спровадили их. Ловко!}
{105}{}{Мародеров больше не осталось.}

#random floats by the non-dialogue looters, triggered in talk_p_proc.
{150}{}{Чего смотришь?}
{151}{}{Вали на хуй отсюда.}
{152}{}{А мы ниче не делаем!}
{153}{}{Э-э... А вы что у нас в лавке делаете?}
{154}{}{Вещи пакуем. От мутантов удирать будем.}
{155}{}{Э, это наше добро.}
{156}{}{Тебе что, идти больше некуда?}
{157}{}{Эй, закрыто! На выход!}
{158}{}{Кыш! А ну брысь!}
{159}{}{Не видишь, занят я?}

#floats cast by the talking looter, after the dialogue has been finished
{160}{}{Мы же договорились? Вот и отстань!}
{161}{}{Доля твоя при тебе, теперь проваливай!}
{162}{}{Нас тут не было, ясно?}
{163}{}{Хватит разговоров.}
{164}{}{Беги давай!}

#dialogue

#node1
#starting node, dialogue starts automatically when Dude is in a few hexes' range from the prospector, or when dude clicks to talk on the "talking" looter.
{200}{}{Эй, приятель! Дорога шкура - уноси ноги! На нас напали, мы вот сворачиваем торговлю. Кто знает, когда эти мутанты вернутся!}
{201}{}{На мой город тоже напали. Сочувствую. Помощь нужна?}#to node2
{202}{}{Моя тебе поможит.}#dumb option, to node2
{203}{}{А, ну ладно. Тогда я пойду.}#this ends dialogue. The looters leave quickly leaving no loot behind.
{204}{}{Ладна, моя пошла.}#dumb option for the above
{205}{}{Да ну? А по-моему, вы тут мародерствуете.}#PE >=5 or INT>=5 -> leads to node 3
{206}{}{Дома тоже мутанты были. И дядьки плохие. Вы, дядьки, не воруете?}#PE>=5, like 205

#node2
{210}{}{Слушай, да ты просто... э-э... Я к тому, что мы тут уже почти все. Ступай себе, а?}
{211}{}{Ладно, удачи вам.}#end dialogue, looters leave quickly.
{212}{}{Моя пошла.}#likewise, but dumb option
{213}{}{Вы что, лавку грабите?} #PE >=5 or INT>=5 -> leads to node 3
{214}{}{Ты чево пугаисся?}#PE>=5 -> to node3, dumb option

#node3
{220}{}{С ч-ч-чего ты так думаешь? Э-э... Конечно нет! Мы же и есть хозяева этого... как его... магазина, вот! Просто сворачиваем торговлю...}#reply to an intelligent dude (INT>=4)
{221}{}{Нет, мы это... из-за мутантов лавку закрываем. Ну иди уже, ладно? Да вали ты отсюда на хуй!}#reply to dumb dudes
{222}{}{Слушайте, ребята. Мне ничего не стоит сдать вас полиции. Будете болтаться в петле рядом с теми бедолагами у входа. А поделитесь - я и забуду, что тут было.}#Speech skill >= 75, leads to node4
{223}{}{Забудьте про мутантов. Чтобы от меня отделаться, придется расстаться с товаром!}#Strength >= 7, leads to node5
{224}{}{Моя сильная. Как дам!} #Strength >= 7, leads to node5, dumb option.
{225}{}{Думаешь, меня так легко провести?! Ничего вы отсюда не утащите!}#enter combat
{226}{}{Злюка. Моя тебе яйки в кашу распинает.}#combat, dumb option
{227}{}{Что ж, придется пока поверить вам на слово. Пожалуй, мне пора.}#end of dialogue, looters disappear.
{228}{}{Бу-у. Моя уходит.}#end dialogue, dumb option, looters disappear.

#node4
#this is a charisma roll with a -15 modifier. A success leads to node6. A failure leads to node7.

#node5
#this is a strength roll with a base -2 modifier. The modifier can be offset by having companions. Every companion adds 1 to the modifier (so having 3 companions gives you a modifier of +1). Success leads to node8, failure to node9.

#node6
{230}{}{[Мужчина нервно облизывает потрескавшиеся губы.] Ладно. Четверть того, что нашли, оставим тебе. А тебя тут и не было. По рукам?}
{231}{}{Теперь-то я вас всех в лицо знаю. А память на лица у меня отменная, если ты понимаешь, о чем я. Вот только тащить на себе половину добычи тяжело. Тут и позабыть вас недолго.}#Barter >= 50, leads to node10
{232}{}{По рукам.}#leads to node13

#node7
{240}{}{Нет больше в этом городе полиции. И что для тебя еще хуже, мы не любим, когда нам угрожают...}
{241}{}{[В бой]}#attack

#node8
{250}{}{Эй! Полегче, приятель! Давай ты возьмешь четверть добычи и оставишь нас в покое? Хе-хе-хе, тут на всех хватит! Хе-хе.}
{251}{}{Что-то я не вижу повода для смеха. Вы нарушили закон, и расплата уже здесь.}#fight
{252}{}{Моя тебя убьет.}#fight
{253}{}{Звучит разумно. Но половина добычи звучит еще разумнее.}#barter >= 40, leads to node10
{254}{}{Моя хочет ИСЧО. Писят на шешдесят, так думаю.}#barter >= 20, leads to node10
{255}{}{Вот теперь с тобой можно разговаривать. Оставляйте мою долю и проваливайте, пока я не передумаю.}#go to node13
{256}{}{Лады.}#go to node13

#node9
{260}{}{Не запугаешь меня, придурок! Уж втроем-то мы с тобой в два счета управимся!}#no companions
{261}{}{Ну, понеслась!}#fight

#node10
#This is a barter roll with a 0 modifier. Success leads to node11, failure to node12.

#node11
{270}{}{Ладно, кровопийца. Вот твоя доля. [Протягивает вам мешок.] А теперь с дороги. И уговор помни, а не то...}
{271}{}{С удовольствием, мудак.}#end dialogue, looters leave the shop running.
{272}{}{Мне просто причитается доля за труды. Теперь можете идти.}#likewise
{273}{}{Моя спасиба! Пока-пока!}#dumb option, end dialogue

#node12
{280}{}{Тьфу ты. Получишь четверть и скажешь спасибо. Не то мы тебе задницу надерем.}
{281}{}{Ладно, пусть будет 25%. Я парень сговорчивый.}#only male dudes, to node14
{282}{}{Ладно, пусть будет 25%. Я девушка сговорчивая.}#only females, to node14
{283}{}{Лады...}#node14
{284}{}{Забудь. Я лучше с ваших трупов все заберу!}#fight
{285}{}{Моя может все забрать!}#fight

#node13
{290}{}{Так, вот твоя доля. А теперь с дороги и смотри, помалкивай.}
{291}{}{Конечно.}#end dialogue
{292}{}{Ага.} #end dialogue, dumb option

#node14
{300}{}{Вот так-то лучше. Держи свою долю. А теперь с дороги и смотри, помалкивай.}
{301}{}{Конечно.}#end dialogue
{302}{}{Ага!} #end dialogue, dumb option


