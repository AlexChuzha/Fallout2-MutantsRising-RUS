#TRAY ROMERO: GROOMC40
#..................... By Jinx.
#NODES 001 - 015: NORMAL NODES
#NODES 016 - 022: MIDNIGHT MEETING GUARD
#NODES 023 - 029: SEX NODES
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
{100}{}{Вы видите мрачного темнокожего здоровяка.}
{101}{}{Вы видите Трея Ромеро.}
{102}{}{Мужчине лет двадцать пять. Под темной кожей перекатываются могучие мышцы. Двигается он как-то неловко, словно привык к тесноте, где с его габаритами не развернуться.}

#SCREEN MESSAGES
{103}{}{Вас пригласили на "полуночное собрание"...} #Given if Dude is invited to Masons Midnight Meeting.

#SPECIFIC TALK-TO FLOATS
{150}{}{Не о чем мне с тобой говорить, приятель.} #Global Variable 'GLM_DENY_FAIL' is active. Dude is male.
{1000}{}{Извините, мэм, но кто не с нами, тот с ними...} #Global Variable 'GLM_DENY_FAIL' is active. Dude is female.
{151}{}{Мне с купеческими прихвостнями говорить не о чем. Вали.} #Global Variable 'GLM_BASK_QUEST' is active.
{152}{}{Я занят. Иди потрепись с алкашами в "Барракуде"...} #Local Variable: 'GLM_BUSY_COMMON' is active.
{153}{}{Вали отсюда, у меня работа.} #Local Variable: 'GLM_BUSY_COMMON' is active.
{154}{}{Эй, мы с тобой официально *не знакомы*, помнишь? Давай вали, пока на нас не обратили внимание.} #Global Variable 'GLM_BUSY_ALLY' is active.
{155}{}{Мейсон все сказал. Шевели задницей, а?} #At Mason's Home during meeting. Quest No Water For the Poor Man accepted, not completed. Ignore activated variables.
{156}{}{Ловко сработано. Как рвануло, аж сюда слышно было.} #At Mason's Home during meeting. Quest No Water For the Poor Man completed. Ignore activated variables.
{157}{}{Заходи, босс не будет всю ночь ждать.} #Global Variable 'GLM_ACCESS_6' is active.
{158}{}{Не трогай дверь.} #Used during Midnight meet. Interrupts Dude interacting with door to Mason's Home if it is still locked and Dude has not activated Global Variable 'GLM_ACCESS_6'
{159}{}{Убери оружие, если не хочешь неприятностей.} #Used during Midnight Meeting. If Dude approaches within 4 hexes with weapon equipped. Interrupts Dude movement.
{160}{}{Сказано - без оружия. У тебя что, дерьмо вместо мозгов?} #Used during Midnight Meeting. If Dude walks through door to Masons home with weapon drawn or equips weapon inside Mason's home. Initiate combat. Mason and his faction turns hostile.

#FLOATS: RANDOM TALK-TO FLOATS DURING QUEST REVOLUTION! IGNORES ACTIVATED VARIABLES
{170}{}{Давно мы ждали этого дня.}
{171}{}{"Говорить" эти суки не хотели. Интересно, теперь, когда мы взялись за дело, им больше нравится, а?}
{172}{}{Поверь, кровь пролилась не зря. Мейсон свое дело знает.}
{173}{}{Держи ухо востро, ладно?}
{174}{}{Блядь... Мейсон!} #Mason died

#FLOATS: RANDOM TALK-TO FLOATS AFTER DUDE HAS COMPLETED QUEST REVOLUTION! IGNORE ACTIVATED VARIABLES
{180}{}{*Вздыхает.* На складах мне больше нравилось...}
{181}{}{Среди тех, кого мы уложили, и нормальные ребята были. Но чего уж теперь об этом... Верно?}
{182}{}{Пахнет в этом кабинете как-то не так. Вот бы сейчас вдохнуть запах соли, грязи и пота.}
{183}{}{До того осточертело целыми днями без дела торчать, аж руки чешутся.}
{184}{}{Баск со своей шоблой все еще в осаде сидит. Вот же упертые суки.} #Not used if quest Storm the Gates! is complete.
{185}{}{Поговори с боссом, да покончим с этой херней, а?} #Not used if quest Storm the Gates! is complete.
{1001}{}{Рад тебя снова видеть, детка.} #Only used if Female Dudette has sex with NPC after quest Revolution!
{1002}{}{Что, за добавкой? Хе, я же знал, тебе все мало.} #Only used if Female Dudette has sex with NPC after quest Revolution!
{1003}{}{Сейчас мне не до забав, девочка.} #Only used if Female Dudette has sex with NPC after quest Revolution!

#FLOATS: RANDOM TALK-TO FLOATS IF DUDE HAS REPUTATION TITLE: PROLETARIAN VANGUARD. IGNOREA ACTIVATED VARIABLES
{190}{}{[Уважительно кивает.]}
{191}{}{Прикрою тебя, товарищ.}
{192}{}{Хорошо, конечно, что Джеймса и его придурков больше нет. Только без этих гадов тут тоска.}
{193}{}{Мейсон сказал, скоро можно будет вернуться на солончаки. Кто бы мог подумать, что я по этой дыре соскучусь! Хе-хе.}
{194}{}{Черт, не по мне тут стоять да баклуши бить.}
{195}{}{Спасибо тебе за помощь. Надеюсь, у тебя все сложится.}
{196}{}{Без тебя и Мейсона у нас бы ни фига не вышло. Ты же знаешь?}
{197}{}{Хе, до сих пор не верится.}
{1005}{}{Рад тебя снова видеть, детка.} #Only used if Female Dudette has sex with NPC after quest Revolution!
{1006}{}{Что, за добавкой? Хе, я же знал, тебе все мало.} #Only used if Female Dudette has sex with NPC after quest Revolution!
{1007}{}{Сейчас мне не до забав, девочка.} #Only used if Female Dudette has sex with NPC after quest Revolution!

# Replaced node016+ with a float, so that only Kate handles the access
{200}{}{Поговори с Кейт.}
{201}{}{Слушай, нечего мне тебе сказать.}

#---------------------------------------

#node001: Greeting node. Activate Local Variable 'GLM_BUSY_COMMON'
{300}{}{Зовут меня Трей... Чего надо?}
{301}{}{Привет. Меня зовут } #dude_name + 302
{302}{}{ - я в городе недавно. Есть минутка рассказать, что тут у вас да как?} #node002  
{303}{}{А тебе-то что?} #node013  
{304}{}{Э-э... Ничего?} #node013  
{1010}{}{Смотря что предложишь.} #node014  
{305}{}{Ничего. Складывай дальше свои ящики или чем ты там занят. [Уйти]} #end

#node002
{310}{}{Похоже, у меня есть время тут стоять и на вопросы отвечать? Иди приставай к старому хрену Стефану Каравелли. Это он у нас "встречающий". А отсюда давай вали. Тут люди *работают*, а ты явно не из наших.}
{311}{}{Ну брось, кто ж не знает, что у рабочих всегда самые свежие сплетни. Всего пару секунд.} #node005  CHA=>6. 
{312}{}{Ну брось, кто ж не знает, что у рабочих всегда самые свежие сплетни. Всего пару секунд.} #node004  CHA=<5. 
{313}{}{А где мне найти этого Стефана Каравелли?} #node003  
{314}{}{Ладно, извини, что мешаю тебе заниматься таким важным делом, как перестановка ящиков. [Уйти]} #end

#node003
{320}{}{В старой конторе, где караваны встречали. На востоке. А теперь вали, а?}
{321}{}{Спасибо. [Уйти]} #end
{322}{}{Да ухожу я, не кипятись. [Уйти]} #end

#node004
{330}{}{Вот как? Что ж, значит, я исключение. Иди морочь голову кому-нибудь другому.}
{331}{}{Ну и на том спасибо. [Уйти]} #end

#node005
{340}{}{*Фыркает.* Ладно, ладно. Только побыстрее, у меня времени в обрез.}
{341}{}{Знаешь, где тут можно подработать?} #node010  
{342}{}{Что в городе поговаривают?} #node007  
{343}{}{Что это за место?} #node008  

#node006
{350}{}{Только быстро.}
{1011}{}{Поживее, женщина.}
{351}{}{Знаешь, где тут можно подработать?} #node010  
{352}{}{Что в городе поговаривают?} #node007  
{353}{}{Что это за место?} #node008  
{354}{}{Больше мне ничего и не надо. Спасибо. [Уйти]} #end

#node007
{360}{}{Да так. Рабочие с торгашами собачатся, как всегда. Только тебя это не касается. За "подробностями" ступай к старому хрычу Стефану Каравелли. Мне за это не платят.}
{361}{}{Э-э... Очень познавательно, спасибо. Можно еще кое-что спросить напоследок?} #node006  
{362}{}{А где мне найти этого Стефана Каравелли?} #node003  
{363}{}{Ну, спасибо, что ли. [Уйти]} #end

#node008
{370}{}{Склад, мать его! Что, по ящикам и погрузчикам не видно? [Глубоко вздыхает и смахивает со лба пот.] ...Извини, мужик, тут как в чертовой бане. Вот я и злюсь. У тебя еще что-нибудь *важное* есть или я уже могу вернуться к работе?}
{1012}{}{Склад, мать его! Что, по ящикам и погрузчикам не видно? [Глубоко вздыхает и смахивает со лба пот.] ...Извини, девчонка, тут как в чертовой бане. Вот я и злюсь. У тебя еще что-нибудь важное есть или я уже могу вернуться к работе?}
{371}{}{Да, есть один важный вопрос.} #node006  
{372}{}{Склад-то склад. А *чего*?} #node009  
{373}{}{Возвращайся к работе, найду кого-нибудь другого. [Уйти]} #end

#node009
{380}{}{Всякой хрени для работы на солончаках. Инструменты, машины, одежда, да чего только нет. А теперь вали, я тебе не справочное бюро.}
{381}{}{Спасибо. [Уйти]} #end
{382}{}{Да ухожу я, не кипятись. [Уйти]} #end

#node010
{390}{}{Работу? Ну, к нам в рабочие ты явно не метишь. Небось наемничать хочешь. Слыхал, Пикетт, охотник наш, повадился в вылазки ходить. Может, ему помощь нужна. Да и у Мюррея в лавке для приезжих наверняка найдется какое-нибудь дельце.}
{391}{}{И все?} #node012  CHA=>6 OR STR=>6. 
{392}{}{И все?} #node011  CHA=<5 and STR=<5. 
{393}{}{Может, загляну. Есть время еще на один вопрос, прежде чем я уйду?} #node006  
{394}{}{Спасибо, что ввел в курс дела, Трей. Пока. [Уйти]} #end

#node011
{400}{}{Ага, "и все". Чем там на западе Джеймс Кристинос и его ублюдки промышляют, мне до лампочки. Спроси у них. Хотя по мне, лучше б тебе к ним и близко не подходить.}
{401}{}{Есть время еще на один вопрос, прежде чем я уйду?} #node006  
{402}{}{Спасибо, что ввел в курс дела, Трей. Пока. [Уйти]} #end

#node012: Give screen message '103'. Activate Global Variable ''GLM_ACCESS' and set to '1'
{410}{}{[Окидывает вас взглядом.] Ну ладно, может, ты кое в чем и пригодишься. У моего бригадира есть одно профсоюзное дельце. Хорошо бы им занялся кто-то со стороны. Если интересно, приходи к нам в полночь на собрание. Вон в ту лачугу прямо у склада. Я у двери стоять буду, не ошибешься. Только держи язык за зубами, слышишь?}
{411}{}{Звучит интересно, может, и загляну. Спасибо, Трей. [Уйти]} #end

#node013
{420}{}{Слышь, мудила, мне некогда твои глупости слушать. Вали отсюда. Здесь люди работают, это тебе не кабак. Иди приставай к алкашам в "Барракуде".}
{1013}{}{Слышь, сучка, меня твои шуточки не забавляют. Хочешь языком чесать - тащи задницу в "Барракуду".}
{421}{}{В кабак, говоришь? А что, там, пожалуй, толку больше будет. [Уйти]} #end

#node014
{1020}{}{Хе, а ты девка боевая, этого не отнять. Ну а если серьезно, чего хочешь?}
{1021}{}{Я в городе недавно, ищу работу. Есть что на примете?} #node012  
{1022}{}{Просто интересно, что это за место.} #node015  

#node015
{1030}{}{Э-э, склад. Ну, где всякое барахло держат, понимаешь? Еще что-то или я могу вернуться к работе?}
{1031}{}{Да, я ищу работу. Ничего стоящего не попадалось?} #node010  
{1032}{}{Нет, все в порядке. Спасибо, что уделил время. [Уйти]} #end

#------MIDNIGHT MEETING GUARD NODES------

#node016: Greeting node used if Dude talks to NPC outside of Mason's Home during midnight meeting before entering. Global Variable 'GLM_ACCESS' is active but not set to '1' or '2'.
{430}{}{Ты на собрание?}
{431}{}{Да.} #node018  
{432}{}{Какое собрание?} #node017  
{433}{}{Нет, это я не туда... [Уйти]} #end

#node017
{440}{}{Ага, мы тебя тут явно не ждали. Иди в другом месте поглазей, а?}
{441}{}{[Уйти]} #end

#node018
{450}{}{Тогда кто тебя пригласил?}
{451}{}{Лестер Дермотт.} #node019  Global Variable 'GLM_ACCESS_5' is active. 
{452}{}{Шеймус Ходжкин.} #node019  Global Variable 'GLM_ACCESS_4' is active. 
{453}{}{Джен Кэлхун.} #node020  #Global Variable 'GLM_ACCESS_3' is active. 
{454}{}{Капитан Баск.} #node021  
{455}{}{Мистер Кристинос.} #node021  
{456}{}{Твоя мамаша.} #node021  
{457}{}{Э-э... Имя мне расслышать не удалось.} #node021  

#node019: Set Global Variable 'GLM_ACCESS' to '6'. Unlock door to Masons home.
{460}{}{Ага, он говорил, что кое-кто из приезжих заглянет. [Отпирает дверь.] Заходи.}
{461}{}{Спасибо. [Конец]} #end

#node020: Set Global Variable 'GLM_ACCESS' to '6'. Unlock door to Masons home.
{470}{}{Ага, она говорила, что кое-кто из приезжих заглянет. [Отпирает дверь.] Заходи.}
{471}{}{Спасибо. [Конец]} #end

#node021
{480}{}{Очень смешно. А теперь отвали.}
{481}{}{Спокойно, я ухожу. [Уйти]} #end

#node022: Forced Greeting node used if Dude comes within 8 hexes from NPC at midnight meeting and Global Variable 'GLM_ACCESS_1' is active. Set said variable to '6' and unlock door to Masons Home.
{490}{}{[Трей машет вам рукой, подзывая ближе.] Рад, что удалось выбраться. Заходи, все ждут.}
{491}{}{[Трей машет вам рукой, подзывая ближе.] Рад, что удалось выбраться. Заходи, только оружие убери, ладно?} #Used instead of line 490 if Dude has weapon equipped.
{492}{}{Спасибо. [Конец]} #end

#------REVOLUTION! SEX NODES------
#Female Dude Only

#node023: Forced greeting node when Dudette enters Mason's Home after quest Revolution! if all perquisites has been met for Tray being the NPC placed there.
{1040}{}{[Трей кивает вам. От него разит спиртным.] Привет. Хотел сказать, ты сегодня ночью была на высоте. В жизни не видел, чтоб кто-то так дрался. Вот и подумал, может, отметим победу? Ну, знаешь... в горизонтальном положении.}
{1041}{}{Э-э, нет, пожалуй... Ты что, пьян?} #node024  
{1042}{}{Смотря какой ты в постели.} #node025  

#node024
{1050}{}{Ну, пропустил парочку... Хе, мало какая девчонка откажет такому здоровяку, как я. Хотя ты у нас девчонка непростая, а? Ладно, детка, тебе же хуже. Утром увидимся. Мейсон будет ждать в участке.}
{1051}{}{Само собой. [Конец]} #end. Tray Romero leaves, walking off the screen via the east side
{1052}{}{Ага. А теперь иди проспись. [Конец]} #end. Tray Romero leaves, walking off the screen via the east side

#node025
{1060}{}{Детка, я в постели как чертов ночной экспресс! Ну, за дело.}
{1061}{}{Посмотрим, так ли ты хорош на деле, как на словах. [Дальше]} #node027  Fade-out-fade-in event and fast forward four hours. NPC is standing next to bed. Dude is lying down on bed with armor unequipped. NPC will now use sex sensitive floats in the future as well as regular floats. 
{1062}{}{Нет, это уже *слишком* пошло даже для тебя. Убирайся, мне надо поспать.} #node026  

#node026
{1070}{}{*Фыркает.* Знала б ты, девочка, от чего отказываешься. Ну, дело твое... Только не забудь завтра заглянуть к Мейсону в участок. Дел еще по горло.}
{1071}{}{Само собой. [Конец]} #end. Tray Romero leaves, walking off the screen via the east side
{1072}{}{Ага. А теперь иди проспись. [Конец]} #end. Tray Romero leaves, walking off the screen via the east side

#node027
{1080}{}{[Четыре часа спустя Трей, повернувшись к вам спиной, лениво натягивает одежду.]}
{1081}{}{[Перевернуться на другой бок и дать ему уйти]} #end. Tray Romero leaves, walking off the screen via the east side
{1082}{}{Слушай, Трей, а что ты вообще думаешь о Мейсоне?} #node028  

#node028
{1090}{}{[Продолжает одеваться.] Чего? О боссе? Да ничего вроде мужик.}
{1091}{}{И все? "Ничего вроде"?} #node029

#node029
{1100}{}{Ну, заносит его маленько порой. Да я за этого психа хоть сейчас под пулю полезу, даже не спрошу за что. Как и любой из "Авангарда". До Мейсона у нас ни хрена не было... Теперь все иначе. [Застегнув броню, смотрит на вас.] Ты девка крутая, но с боссом и не думай что-нибудь затевать. Наплачешься. Увидимся в участке, ладно?}
{1101}{}{Само собой. [Конец]} #end. Tray Romero leaves, walking off the screen via the east side