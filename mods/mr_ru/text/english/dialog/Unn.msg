#Dialogue for NCR15 looters by Ardent. More info here: http://forum.mutantsrising.com/viewtopic.php?f=28&t=317&start=20
#Note that the same script/dialogue is meant for all three looters, but only one of them will bring up the dialogue screen. The rest is just floating messages.

#descriptions
{100}{}{Вы видите нескольких мужчин. Они торопливо распихивают товар по мешкам.}#this is only used in look_at_p_proc until the dialogue is initiated.
{101}{}{Вы видите мародера.}#this appears after dude has talked to the looter and they have made a deal, or are fighting.
{102}{}{Вы видите торговца.}#this appears after dude has talked to the looter and is convinced they are but merchants.
{103}{}{Обычный для пустоши любитель легкой наживы.}#this line goes to description_p_proc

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
{201}{}{На мой город тоже напали. Сочувствую вам. Хотите, помогу?}#to node2
{202}{}{Моя может помочь!}#dumb option, to node2
{203}{}{А, ну ладно. Тогда я пойду.}#this ends dialogue. The looters leave quickly leaving no loot behind.
{204}{}{Ладна, моя пошла.}#dumb option for the above
{205}{}{Да ну? А по-моему, вы тут мародерствуете.}#PE >=5 or INT>=5 -> leads to node 3
{206}{}{Дома тоже мутанты были. И дядьки плохие. Вы, дядьки, не воруете?}#PE>=5, like 205

#node2
{210}{}{Слушай, мудила, ты бы... э-э... Я к тому, что мы тут уже почти все. Ага. Спасибо за заботу. Э-э... Ну, ступай себе, а?}
{211}{}{Ладно. Удачи вам, ребята!}#end dialogue, looters leave quickly.
{212}{}{Моя пошла. Пока-пока!}#likewise, but dumb option
{213}{}{Вы точно не грабите эту лавку?} #PE >=5 or INT>=5 -> leads to node 3
{214}{}{Дерганый дядька зачем моя гонит? Дерганый дядька не ворует?}#PE>=5 -> to node3, dumb option

#node3
{220}{}{Грабим? С ч-ч-чего ты так думаешь? Э-э... Конечно нет! Мы же и есть хозяева этого... как его... магазина, вот! Просто сворачиваем торговлю...}#reply to an intelligent dude (INT>=4)
{221}{}{Воруем? Ха-ха-ха! Вот это шутка! Нет, мы это... из-за мутантов лавку закрываем. Ну иди уже, ладно? Да вали ты отсюда на хуй!}#reply to dumb dudes
{222}{}{Слушайте, ребята. Мне ничего не стоит сдать вас полиции. Будете болтаться в петле рядом с теми бедолагами у входа. А поделитесь - я и забуду, что тут было.}#Speech skill >= 75, leads to node4
{223}{}{Забудьте про мутантов. Чтобы от меня отделаться, придется расстаться с товаром!}#Strength >= 7, leads to node5
{224}{}{Моя не нравится, как дядька говорит. Дядька ворует, моя думает! А ну, плохой дядька, бросай вещи, а то как дам по морде!} #Strength >= 7, leads to node5, dumb option.
{225}{}{Думаешь, меня так легко провести?! Ничего вы отсюда не утащите!}#enter combat
{226}{}{Дядька злой! Моя не любит! Дядьки, наверно, воруют! Моя щас вас остановит!}#combat, dumb option
{227}{}{Что ж, придется пока поверить вам на слово. Пожалуй, мне пора.}#end of dialogue, looters disappear.
{228}{}{Не надо злиться! Моя уходит.}#end dialogue, dumb option, looters disappear.

#node4
#this is a charisma roll with a -15 modifier. A success leads to node6. A failure leads to node7.

#node5
#this is a strength roll with a base -2 modifier. The modifier can be offset by having companions. Every companion adds 1 to the modifier (so having 3 companions gives you a modifier of +1). Success leads to node8, failure to node9.

#node6
{230}{}{[Мужчина нервно облизывает потрескавшиеся губы.] Ладно. Четверть того, что нашли, оставим тебе. А тебя тут и не было. По рукам?}
{231}{}{Ты меня недооцениваешь. Мы оба знаем, что без моего доброго слова вам полный пиздец. А доброе слово у меня стоит половину добычи.}#Barter >= 50, leads to node10
{232}{}{По рукам. А теперь валите отсюда к чертовой матери.}#leads to node13

#node7
{240}{}{Нет больше в этом городе полиции, кретин. Кого, блядь, перебили, кто сам попрятался. И что для тебя еще хуже, мы не любим, когда нам угрожают...}
{241}{}{[В бой]}#attack

#node8
{250}{}{Эй! Полегче, приятель! Давай ты возьмешь четверть добычи и оставишь нас в покое? Хе-хе-хе, тут на всех хватит! Хе-хе.}
{251}{}{Что-то я не вижу повода для смеха. Вы нарушили закон, и расплата уже здесь.}#fight
{252}{}{Плохой дядька не смешной. Моя накажет плохих дядек за воровство!}#fight
{253}{}{Звучит разумно. Но половина добычи звучит еще разумнее.}#barter >= 50, leads to node10
{254}{}{Моя хочет больше. Писят на писят.}#barter >= 50, leads to node10
{255}{}{Вот теперь с тобой можно разговаривать. Оставляйте мою долю и проваливайте, пока я не передумаю.}#go to node13
{256}{}{Во, теперя дядька хорошо говорит.}#go to node13

#node9
{260}{}{Не запугаешь меня, придурок! Нас трое, а ты без подмоги.}#no companions
{261}{}{Не запугаешь меня, придурок! Уж втроем-то мы со всей вашей шайкой управимся!}#at least one companion
{262}{}{Ну, понеслась!}#fight

#node10
#This is a barter roll with a 0 modifier. Success leads to node11, failure to node12.

#node11
{270}{}{Ни стыда у тебя, ни совести! Ладно, кровопийца! Вот твоя доля! А теперь с дороги. И уговор помни, а не то...}
{271}{}{Ага, болтайте дальше, неудачники.}#end dialogue, looters leave the shop running.
{272}{}{Мне просто причитается доля за труды. Теперь можете идти.}#likewise
{273}{}{Моя спасиба! Пока-пока!}#dumb option, end dialogue

#node12
{280}{}{Глядеть на тебя жалко. Получишь либо 25 процентов, либо пулю в череп. Выбирай, что больше по душе.}
{281}{}{Ладно, пусть будет 25%. Я парень сговорчивый.}#only male dudes, to node14
{282}{}{Ладно, пусть будет 25%. Я девушка сговорчивая.}#only females, to node14
{283}{}{Моя лучше 25 процентов.}#node14
{284}{}{Забудь. Я лучше с ваших трупов все заберу!}#fight
{285}{}{Моя говорит писят на писят, а может и все забрать!}#fight

#node13
{290}{}{Так, вот твоя доля. А теперь с дороги и смотри, помалкивай.}
{291}{}{Конечно, не беспокойся.}#end dialogue
{292}{}{Моя никому ничо не скажет!} #end dialogue, dumb option

#node14
{300}{}{Вот так-то лучше. Держи свою долю. А теперь с дороги и смотри, помалкивай.}
{301}{}{Конечно, не беспокойся.}#end dialogue
{302}{}{Моя никому ничо не скажет!} #end dialogue, dumb option

#Notes on scripting:
#When dude makes a deal with the looters, or if he/she lets them run free, they start running towards the edge of the map. They then disappear.
#The talking looter is carrying a bag item labelled 'loot'. The item should have a script on itself -
#if dude uses it, the bag disappears, and loot is added to dude's inventory
#(you decide on the loot, but I think it should be some cash, a few rounds of ammo, maybe a stimpak, a rope and some flares)
#Alternatively, dude can carry the loot item to the sheriff, or whoever keeps order in NCR15,
#and trade it for some positive karma.
#Note that all options involving making a deal with the looters, or grabbing the loot for oneself means bad karma.

