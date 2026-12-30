#KATE FIGGERTY: GROOMC41
#..................... By Jinx.
#NODES 001 - 011: NORMAL NODES
#NODES 012 - 018: MIDNIGHT MEETING GUARD
#NODES 019 - 025: SEX NODES
#1000+ Lines are for Female Dudette Only.
#NOTE ON VARIABLES
#GLM_DENY_FAIL: Global Variable. Activated if Dude/Dudette has denied Mason's offer to join the Vanguard or failed one of Mason's quests. Disables Variables 'BUSY_COMMON' and/or 'BUSY_ALLY'.
#GLM_BASK_QUEST: Global Variable. Activated if Dude/Dudette completed any quest given by NPC Captain Nolan Bask. Disables Variables 'BUSY_COMMON' and/or 'BUSY_ALLY'.
#GLM_ACCESS_X: Global Variable. Activated after Dude has received the midnight meeting invitation from an NPC.
#           0: No invitation received.
#           1: Invited by Tray Romero.
#           2: Invited by Kate Figgerty.
#           3: Invited by Jen Calhoun.
#           4: Invited by Seamus Hodgkin.
#           5: Invited by Lester Dermott.
#           6: Access has been granted and door unlocked.
#GLM_BUSY_ALLY: Global Variable. Activated after Dude has initiated quest 'Obtaining the Cure'.
#GLM_BUSY_COMMON: Local Variable. Activated after Dude has initiated NODE_001 once.

#DESCRIPTION
{100}{}{Вы видите молодую женщину. Судя по шраму на щеке, жизнь ее не баловала.}
{101}{}{Вы видите Кейт Фиггерти.}
{102}{}{У молодой брюнетки загорелые мускулистые руки. Видно, что она привычна к тяжелой работе. А судя по длинному шраму на симпатичном лице, и к дракам.}

#SCREEN MESSAGES
{103}{}{Вас пригласили на "полуночное собрание"...} #Given if Dude is invited to Masons Midnight Meeting.
{104}{}{На душе у вас... *мерзко*.} #Given via N025.

#SPECIFIC TALK-TO FLOATS
{150}{}{*Не обращает на вас внимания.*} #Global Variable 'GLM_DENY_FAIL' is active.
{151}{}{*Сплевывает и злобно смотрит на вас.*} #Global Variable 'GLM_DENY_FAIL' is active.
{152}{}{Поди у Баска отсоси, что ли.} #Global Variable 'GLM_BASK_QUEST' is active.
{153}{}{Все, наговорились. У меня дела поважнее.} #Local Variable: 'GLM_BUSY_COMMON' is active.
{154}{}{Не сейчас. Свет на тебе клином не сошелся.} #Local Variable: 'GLM_BUSY_COMMON' is active.
{155}{}{Скрытность - это не про тебя, да? Вали, пока псы Баска не пронюхали.} #Global Variable 'GLM_BUSY_ALLY' is active.
{156}{}{Некогда тебе тут языком чесать. Шевели задницей!} #At Mason's Home during meeting. Quest No Water For the Poor Man accepted, not completed. Ignore activated variables.
{157}{}{Слыхала, у тебя все вышло.} #At Mason's Home during meeting. Quest No Water For the Poor Man completed. Ignore activated variables.
{158}{}{Заходи, только оружие не доставай, ладно?} #Global Variable 'GLM_ACCESS_6' is active.
{159}{}{Отойди от двери. Не зря же ее заперли.} #Used during Midnight meet. Interrupts Dude interacting with door to Mason's Home if it is still locked and Dude has not activated Global Variable 'GLM_ACCESS_6'
{160}{}{Лучше убери эту хрень.} #Used during Midnight Meeting. If Dude approaches within 4 hexes with weapon equipped. Interrupts Dude movement.
{161}{}{Вот же тупая, упертая, бешеная скотина...} #Used during Midnight Meeting. If Dude walks through door to Masons home with weapon drawn or equips weapon inside Mason's home. Initiate combat. Mason and his faction turns hostile.

# dude float
{170}{}{Ну ни хрена себе...}

#FLOATS: RANDOM TALK-TO FLOATS DURING QUEST REVOLUTION! IGNORE ACTIVATED VARIABLES
{200}{}{Тут командует Мейсон.}
{201}{}{Тебе что, делать нечего?}
{202}{}{А по мне, ворваться да отметелить их до полусмерти.}
{203}{}{Я тут Мейсону спину прикрываю, а не тебе.}

#FLOATS: RANDOM TALK-TO FLOATS AFTER DUDE HAS COMPLETED QUEST REVOLUTION! IGNORE ACTIVATED VARIABLES
{210}{}{Больше мы от этих шишек ни хрена терпеть не будем.}
{211}{}{Как же мне было в кайф отправить на тот свет эту мразь, Джеймса Кристиноса!}
{212}{}{Хе, я их столько положила, закачаешься. А ты?}
{213}{}{Может, теперь хоть караваны опять пойдут.}
{214}{}{Мейсону еще нужны твои "таланты". Только попробуй нас сейчас кинуть.} #Not used if quest Storm the Gates! is complete.
{215}{}{Чертов Баск. Упрямство старого хрена до добра не доведет. *Сплевывает.*} #Not used if quest Storm the Gates! is complete.
{216}{}{[Плотоядно ухмыляется вам.]} #Only used if Dude/Dudette has sex with NPC after quest Revolution!
{217}{}{Скальпель оставь себе, золотце. Ты его сполна заслуживаешь. *Подмигивает.*} #Only used if Dude/Dudette has sex with NPC after quest Revolution!
{218}{}{Надо бы еще как-нибудь связать друг друга.} #Only used if Dude/Dudette has sex with NPC after quest Revolution!

#FLOATS: RANDOM TALK-TO FLOATS IF DUDE HAS REPUTATION TITLE: PROLETARIAN VANGUARD. IGNORE ACTIVATED VARIABLES
{220}{}{Жаль, батя не дожил. Как бы он гордился, что я в таком деле участвую...}
{221}{}{Прикрою твой зад. Ну как такой не прикрыть?}
{222}{}{Тут куда лучше, чем в той чертовой печке, где я работала.}
{223}{}{Пожалуй, хватит мне на пол плевать. Мейсон уже косо поглядывает.}
{224}{}{Интересно, правду про мутантов болтали? Может, еще повоюем, а?}
{225}{}{Теперь купеческие женушки при виде меня от *страха* дрожат. А все хихикали над моим шрамом, сучки. Охренеть как приятно!}
{226}{}{Ты ведь не просто так тут у меня время отнимаешь? Я этого не люблю, помнишь?}
{227}{}{Вот уж по чему не скучаю, так это по соли в глазах.}
{228}{}{[Плотоядно ухмыляется вам.]} #Only used if Dude/Dudette has sex with NPC after quest Revolution!
{229}{}{Скальпель оставь себе, золотце. Ты его сполна заслуживаешь. *Подмигивает.*} #Only used if Dude/Dudette has sex with NPC after quest Revolution!
{230}{}{Надо бы еще как-нибудь связать друг друга.} #Only used if Dude/Dudette has sex with NPC after quest Revolution!

#---------------------------------------

#node001 Greeting node. Activate Local Variable 'GLM_BUSY_COMMON'
{300}{}{Надеюсь, меня от работы по делу отрывают?}
{1000}{}{Да?}
{301}{}{Меня зовут } #dude_name + 302
{302}{}{ - хочу кое-что разузнать.} #node002  
{303}{}{Ого! Что это вы такая злая, барышня?} #node003  Male Dude Only. 
{304}{}{Ошибочка вышла. Не буду мешать. [Уйти]} #end

#node002
{310}{}{*Сплевывает.* Нечего мне тебе рассказывать. Вали отсюда, дай поработать. Мне и без приезжих зевак тут несладко.}
{1010}{}{[Женщина со шрамом на щеке окидывает вас взглядом.] Кейт меня зовут. Только давай поживее, ладно? У меня тут работы по горло.}
{1011}{}{Спасибо. Я быстро.} #node004  Female Dudette Only. 
{311}{}{Ох и норов у тебя! Да ладно тебе, один вопрос, и я уйду.} #node003  Male Dude Only. 
{312}{}{Спокойно, я ухожу. [Уйти]} #Male Dude Only. end

#node003
{320}{}{Знаешь что? Мне тут и так, блин, жарко и тесно. Или сейчас же вали отсюда, или я тебя вышвырну.}
{321}{}{Ты? Такая пигалица? Ой, сомневаюсь.} #fade-out-fade-in event, placing Dude outside of warehouse. Dude uses a float saying 'Well I'll be damned...'. end
{322}{}{Ладно! Господи, женщина, уймись! [Уйти]} #end

#node004
{1020}{}{Ну, чего тебе?}
{1021}{}{Что тут у вас в Грум-Лейк творится?} #node005  
{1022}{}{Работа здесь найдется?} #node009  
{1023}{}{Что это за место?} #node011  
{1024}{}{Ты тут говорила, что мне же лучше будет... Расскажи поподробнее.} #node008. Dude has activated N007 OR N010 earlier.
{1025}{}{Ничего. Спасибо, что уделила время. [Уйти]} #end

#node005
{1030}{}{А что на этой помойке может твориться? Кучка жадных торгашей на богатствах сидит, а мы, рабочие, на них как рабы вкалываем.}
{1031}{}{Вы рабы?!} #node006  
{1032}{}{А если поподробнее?} #node006  

#node006
{1040}{}{Ну, "рабы" - это я, может, загнула. Хотя до того недалеко. В Грум-Лейк многие из Реддинга да Модока, к работе в поле или в шахте привычные. А здесь и самый выносливый загнется. Инструмента путного не хватает, пашем в самую жару... Да это ж издевательство, мать его! Кому эта соль сдалась, пока караваны не ходят? Но скоро все переменится, лапочка, уж поверь.}
{1041}{}{Это как же?} #node007  

#node007
{1050}{}{[Оглядывается по сторонам.] Есть тут люди, которые все это переменят. Уж лет десять готовятся. А то дерьмо, в котором мы сейчас по уши, стало последней каплей. Теперь и у остальных рабочих глаза открылись... Хочешь с нами? Когда этой дыре придет крышка, тебе же лучше будет оказаться на стороне победителей, а?}
{1051}{}{Меня это интересует. Рассказывай.} #node008  
{1052}{}{Откровенно говоря, не стоит мне в это ввязываться. Но у меня есть и другие вопросы.} #node004  
{1053}{}{Пожалуй, я останусь в стороне. [Уйти]} #end

#node008: Give screen message '103'. Activate Global Variable ''GLM_ACCESS' and set to '2'
{1060}{}{Ладно. Раз интересно, приходи в полночь домой к бригадиру Мейсону. У нас собрание, будем решать, что делать дальше. Я буду стоять у двери, так что подходи, я впущу. Только без пакостей, лапочка, а то у нас с тобой будут проблемы. А теперь, с твоего позволения, мне и правда пора за работу.}
{1061}{}{Тогда до полуночи. [Уйти]} #end

#node009
{1070}{}{Работу ищешь? Ну, спины гнуть тут и без тебя есть кому. *Усмехается.* А так в городе всякого дерьма хватает. Вон местный охотник, Дэмиен Пикетт, повадился в вылазки ходить. Может, и влип во что. Обычно он у себя возле дома собак натаскивает, это на въезде в город. Еще есть профсоюз...}
{1071}{}{Профсоюз?} #node010  
{1072}{}{Охотник. Живет на въезде в город. Ясно. Раз уж мы разговорились, у меня есть еще вопросы.} #node004  
{1073}{}{Спасибо, может, и загляну к охотнику. [Уйти]} #end

#node010
{1080}{}{Ну, у нас, рабочих, есть профсоюз. Он вроде как должен защищать наши права. Только толку что-то не видать. Уже несколько месяцев ни одного каравана ни туда ни сюда, а мы все добываем соль. А торгаши сидят на толстых задницах и смотрят, как растут кучи... Есть тут люди, которые хотят это изменить. И поскорее. Тебя в городе еще не знают, так что ты можешь нам "пригодиться"... Интересно, лапочка?}
{1081}{}{Меня это интересует. Рассказывай.} #node008  
{1082}{}{Откровенно говоря, не стоит мне в это ввязываться. Но у меня есть и другие вопросы.} #node004  
{1083}{}{Пожалуй, я останусь в стороне. [Уйти]} #end

#node011
{1090}{}{Это-то? Ты что, туго соображаешь, лапочка? Это *склад*. Тут у нас все, что нужно для добычи соли. Какой-то мудак додумался сделать стальные стены и жестяную крышу. В полдень тут как в чертовой печке. *Сплевывает.* Еще что?}
{1091}{}{Да, есть еще вопрос.} #node004  
{1092}{}{Так вот почему тут такая жара. С меня хватит, спасибо. [Уйти]} #end

#------MIDNIGHT MEETING GUARD NODES------

#node012: Greeting node used if Dude talks to NPC outside of Mason's Home during midnight meeting before entering. Global Variable 'GLM_ACCESS' is active but not set to '1' or '2'.
{330}{}{Ты на собрание?}
{331}{}{Да.} #node014  
{332}{}{Какое собрание?} #node013  
{333}{}{Нет, это я не туда... [Уйти]} #end

#node013
{340}{}{Нет у меня времени на всяких тупиц. Вали.}
{341}{}{[Уйти]} #end

#node014
{350}{}{Тогда кто тебя пригласил?}
{351}{}{Лестер Дермотт.} #node015  Global Variable 'GLM_ACCESS_5' is active. 
{352}{}{Шеймус Ходжкин.} #node015  Global Variable 'GLM_ACCESS_4' is active. 
{353}{}{Джен Кэлхун.} #node016  #Global Variable 'GLM_ACCESS_3' is active. 
{354}{}{Капитан Баск.} #node013  
{355}{}{Мистер Кристинос.} #node013  
{356}{}{Твоя мамаша.} #node017  
{357}{}{Мистер Крышка. [Показать ей несколько крышек]} #node013  

#node015: Set Global Variable 'GLM_ACCESS' to '6'. Unlock door to Masons home.
{360}{}{Ага, он говорил, что кое-кто из приезжих заглянет. [Отпирает дверь.] Заходи.}
{361}{}{Спасибо. [Конец]} #end

#node016: Set Global Variable 'GLM_ACCESS' to '6'. Unlock door to Masons home.
{370}{}{Ага, она говорила, что кое-кто из приезжих заглянет. [Отпирает дверь.] Заходи.}
{371}{}{Спасибо. [Конец]} #end

#node017
{380}{}{Интересно, без языка тебе так же весело будет? А ну вали отсюда!}
{381}{}{Спокойно, я ухожу. [Уйти]} #end

#node018: Forced Greeting node used if Dudette comes within 8 hexes from NPC at midnight meeting and Global Variable 'GLM_ACCESS_2' is active. Set said variable to '6' and unlock door to Masons Home.
{1100}{}{[Когда вы подходите, Кейт кивает вам.] Хе, а я уж думала, струхнешь. *Сплевывает.* Заходи.}
{1101}{}{[Когда вы подходите, Кейт кивает вам.] Хе, а я уж думала, струхнешь. Убери оружие и заходи, золотце.} #Used instead of line 1100 if Dudette has weapon equipped.
{1102}{}{Спасибо. [Конец]} #end

#------REVOLUTION! SEX NODES------

#node019: Forced greeting node when Dude/Dudette enters Mason's Home after quest Revolution! if all perquisites has been met for Kate being the NPC placed there.
{390}{}{[Кейт ухмыляется.] Долго же мне пришлось тебя ждать. Ну что, как будешь заглаживать вину?}
{391}{}{Э-э, не понимаю. Ты о чем?} #node020  

#node020
{400}{}{[Подходит ближе, на ходу раздеваясь.] Ну, брось. Не прикидывайся. Я твои глаза в бою видела. Как горели, как тебе хотелось еще и еще раз испытать этот *кайф*. Я тебя хочу. *Сейчас же*.}
{401}{}{Нет, спасибо. Я лучше посплю.} #node021  
{1110}{}{Извини, я по другой части. Может, уйдешь? Я с ног валюсь.} #node021  
{402}{}{Ну ты и чокнутая сука, знаешь?} #node022  
{403}{}{[Ответить на ее заигрывания.] Ну давай.} #node025  Fade-out-fade-in event and fast forward four hours. NPC is standing next to bed. Dude is lying down on bed with armor unequipped. NPC will now use sex sensitive floats in the future as well as regular floats. 

#node021
{410}{}{[Толкает вас к кровати. Она *гораздо* сильнее, чем кажется.] А я и не спрашиваю, сука. Больно не будет... почти.}
{1120}{}{[Толкает вас к кровати. Она *гораздо* сильнее, чем кажется.] А я и не спрашиваю, лапочка. И не дергайся, а то будет больно. *Подмигивает.*}
{411}{}{[Подчиниться]} #node025  Fade-out-fade-in event and fast forward four hours. NPC is standing next to bed. Dude is lying down on bed with armor unequipped. NPC will now use sex sensitive floats in the future as well as regular floats. 
{412}{}{[Оттолкнуть ее]} #node023  STR=>8. 
{413}{}{[Оттолкнуть ее]} #node024  STR=<7. 

#node022
{420}{}{О, ты даже *не представляешь*. А теперь попробуй расслабиться, может, тебе даже понравится.}
{421}{}{[Ответить на ее заигрывания.] Ну давай.} #node025  Fade-out-fade-in event and fast forward four hours. NPC is standing next to bed. Dude is lying down on bed with armor unequipped. NPC will now use sex sensitive floats in the future as well as regular floats. 
{422}{}{[Оттолкнуть ее]} #node023  STR=>8. 
{423}{}{[Оттолкнуть ее]} #node024  STR=<7. 

#node023
{430}{}{[После короткой борьбы она наконец отступает.] *Вздыхает.* Ну и скука с тобой... Ладно, будь по-твоему. Еще представится случай... [Многозначительно ухмыляется и уходит.]}
{431}{}{[Перевести дух и успокоиться]} #end. Kate Figgerty leaves, walking off the screen via the east side

#node024
{440}{}{[Вы тщетно сопротивляетесь. С виду она такая стройная, но за годы каторжного труда у нее развилась невероятная сила. Вскоре Кейт удается вас скрутить...]}
{441}{}{[Дальше]} #node025  Fade-out-fade-in event and fast forward four hours. NPC is standing next to bed. Dude is lying down on bed with armor unequipped. NPC will now use sex sensitive floats in the future as well as regular floats. 

#node025: Give screen message '104'. Add 'rope' and 'scalpel' to inventory.
{450}{}{[Прошло четыре часа. О том, что за это время успела проделать с вами Кейт с помощью скальпеля и нескольких веревок, лучше умолчать. Наконец она решает, что с вас хватит.] А-а-ах... Что может быть лучше, чем как следует потрахаться, а? До встречи, золотце. *Подмигивает.*}
{451}{}{Э-э... Ты веревку забыла... и скальпель. *Вздрогнуть.*} #end. Kate Figgerty leaves, walking off the screen via the east side
{452}{}{[Молчать и надеяться, что она не передумает]} #end. Kate Figgerty leaves, walking off the screen via the east side
