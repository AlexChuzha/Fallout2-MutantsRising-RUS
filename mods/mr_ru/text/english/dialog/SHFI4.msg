#SANTIAGO SAFE
#..................... By Jinx.
#NOTE: The safe can be unlocked with Electronic Lockpicks and Skill:Lockpick:=>80. Awards +50xp.

#DESCRIPTION
{100}{}{Вы видите массивный стенной сейф.}
{101}{}{На дверце сейфа есть панель с прорезью для карты доступа.}

#SCREEN MESSAGES
{103}{}{Сейф открыт. Вы так удачно заложили взрывчатку, что содержимое, похоже, ничуть не пострадало.} #Given if Dude uses explosives to crack the safe open. All loot inside is available. Give Dude +25xp.
{104}{}{Сейф открыт. Вот только вместе с вашим зарядом, похоже, рвануло еще что-то внутри...} #Given if Dude uses explosives to crack the safe open but fails the skill check. The x4 Flare Shells are not obtainable. Dude gets no xp.

{105}{}{Сейф уже открыт.}
{106}{}{На сейфе электронный замок. Обычные отмычки тут не помогут.}
{107}{}{Без электронной отмычки этот сейф не вскрыть.}
{108}{}{Вам не удалось открыть сейф.}
{109}{}{Вы открыли сейф.}
{110}{}{Вы отпираете сейф картой доступа.}
{111}{}{В бою этого делать нельзя.}

#---NORMAL DUDE NODES---

#NODE_001: Used when Dude interacts with the safe before restoring power at the generator.
{200}{}{[В дверцу массивного стенного сейфа встроен электронный замок с прорезью для карты. Питания нет. Похоже, замок не открыть.]}
{201}{}{[Прикрепить к сейфу связку динамита и поставить таймер на 30 секунд]} #Dude has item 'Dynamite' and Skill:Traps:=>40. N005
{202}{}{[Прикрепить к сейфу заряд пластиковой взрывчатки и поставить таймер на 30 секунд]} #Dude has item 'Plastic Explosives' and Skill:Traps:=>40. N005
{203}{}{[Прикрепить к сейфу связку динамита и поставить таймер на 30 секунд]} #Dude has item 'Dynamite' and Skill:Traps:=<39. N004
{204}{}{[Прикрепить к сейфу заряд пластиковой взрывчатки и поставить таймер на 30 секунд]} #Dude has item 'Plastic Explosives' and Skill:Traps:=<39. N004
{205}{}{[Оставить сейф в покое]} #end

#NODE_002: Used when Dude interacts with the safe after restoring power at the generator.
{210}{}{[В дверцу массивного стенного сейфа встроен электронный замок с прорезью для карты. Теперь, когда питание восстановлено, на панели мигает желтая лампочка.]}
{211}{}{[Вставить карту доступа]} #Dude has item 'Santiago_Safe_Keycard'. N003
{212}{}{[Прикрепить к сейфу связку динамита и поставить таймер на 30 секунд]} #Dude has item 'Dynamite' and Skill:Traps:=>40. N005
{213}{}{[Прикрепить к сейфу заряд пластиковой взрывчатки и поставить таймер на 30 секунд]} #Dude has item 'Plastic Explosives' and Skill:Traps:=>40. N005
{214}{}{[Прикрепить к сейфу связку динамита и поставить таймер на 30 секунд]} #Dude has item 'Dynamite' and Skill:Traps:=<39. N004
{215}{}{[Прикрепить к сейфу заряд пластиковой взрывчатки и поставить таймер на 30 секунд]} #Dude has item 'Plastic Explosives' and Skill:Traps:=<39. N004
{216}{}{[Оставить сейф в покое]} #end

#NODE_003
{220}{}{[Вы проводите картой доступа через прорезь. Желтая лампочка рядом с ней начинает мигать красным. Раздается пронзительный писк, и лампочка загорается зеленым.]}
{221}{}{[Конец]} #Safe is now unlocked and can be looted for x4 Flare Shells and 122$. Disable dialogue interaction with safe. end.

#NODE_004
{230}{}{[Заряд установлен. Пожалуй, пора отойти подальше...]}
{231}{}{[Конец]} #Remove item used and set the wall safe to blow in 1 minute. After explosion at wall safe the dialogue interaction is disabled and Dude can open it and loot the x4 Flare Shells and 122$. Give Screen message '103' upon explosion. end.

#NODE_005
{240}{}{[Заряд установлен, но вас гложет скверное предчувствие. Кажется, вы что-то напутали. Исправлять уже поздно. Пора искать укрытие...]}
{241}{}{[Конец]} #Remove item used and set the wall safe to blow in 20 seconds. After explosion at wall safe the dialogue interaction is disabled and Dude can open it and loot the 122$. Give Screen message '104' upon explosion. end.

#---DUMBDUDE NODES---

#NODE_006: Used when DumbDude interacts with the safe before restoring power at the generator.
{300}{}{[Дверца сейфа в стене заела намертво. А рядом с ней одна из тех штуковин, куда суют карточки.]}
{301}{}{[Прикрепить к сейфу связку динамита и поставить таймер на 30 секунд]} #DumbDude has item 'Dynamite' and Skill:Traps:=>40. N009
{302}{}{[Прикрепить к сейфу заряд пластиковой взрывчатки и поставить таймер на 30 секунд]} #DumbDude has item 'Plastic Explosives' and Skill:Traps:=>40. N009
{303}{}{[Прикрепить к сейфу связку динамита и поставить таймер на 30 секунд]} #DumbDude has item 'Dynamite' and Skill:Traps:=<39. N010
{304}{}{[Прикрепить к сейфу заряд пластиковой взрывчатки и поставить таймер на 30 секунд]} #DumbDude has item 'Plastic Explosives' and Skill:Traps:=<39. N010
{305}{}{[Оставить сейф в покое]} #end

#NODE_007: Used when DumbDude interacts with the safe after restoring power at the generator.
{310}{}{[Дверца сейфа в стене заела намертво. Рядом с ней одна из тех штуковин, куда суют карточки. А возле щелки мигает желтый огонек.]}
{311}{}{Ага! У моя карточка есть! [Вставить карту доступа]} #DumbDude has item 'Santiago_Safe_Keycard'. N008
{312}{}{[Прикрепить к сейфу связку динамита и поставить таймер на 30 секунд]} #DumbDude has item 'Dynamite' and Skill:Traps:=>40. N009
{313}{}{[Прикрепить к сейфу заряд пластиковой взрывчатки и поставить таймер на 30 секунд]} #DumbDude has item 'Plastic Explosives' and Skill:Traps:=>40. N009
{314}{}{[Прикрепить к сейфу связку динамита и поставить таймер на 30 секунд]} #DumbDude has item 'Dynamite' and Skill:Traps:=<39. N010
{315}{}{[Прикрепить к сейфу заряд пластиковой взрывчатки и поставить таймер на 30 секунд]} #DumbDude has item 'Plastic Explosives' and Skill:Traps:=<39. N010
{316}{}{[Оставить сейф в покое]} #end

#NODE_008
{320}{}{[Вы проводите карточкой через щелку. Желтый огонек рядом с ней начинает мигать красным. Вдруг что-то громко пищит, и огонек становится зеленым.]}
{321}{}{Пасиба, мистер Карточка! [Конец]} #Safe is now unlocked and can be looted for x4 Flare Shells and 122$. Disable dialogue interaction with safe. end.

#NODE_009
{330}{}{[Заряд установлен. Пожалуй, пора отойти подальше...]}
{331}{}{Щас как бабахнет! [Конец]} #Remove item used and set the wall safe to blow in 1 minute. After explosion at wall safe the dialogue interaction is disabled and DumbDude can open it and loot the x4 Flare Shells and 122$. Give Screen message '103' upon explosion. end.

#NODE_010
{340}{}{[Заряд установлен. Только что-то вам подсказывает, что где-то вы напутали. Исправлять уже поздно...]}
{341}{}{Щас бабахнет? [Конец]} #Remove item used and set the wall safe to blow in 20 seconds. After explosion at wall safe the dialogue interaction is disabled and DumbDude can open it and loot the 122$. Give Screen message '104' upon explosion. end.
