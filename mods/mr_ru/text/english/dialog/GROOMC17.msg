#J: GROOMC17
#..................... By Jinx.
#NODES 001 - 004: NODES USED IF DUDE HAS BEEN KICKED OUT OF BAR.
#LINE_1000+: Dudette Only.

#DESCRIPTION
{100}{}{Вы видите высокую рыжеволосую женщину. На нагрудной табличке всего одна буква - J.}
{101}{}{Вы видите вышибалу с буквой J на груди.}
{102}{}{Рыжей лет тридцать пять. Резкие черты лица, крепкие мускулы.}

#SCREEN MESSAGES
{103}{}{Вас вышвырнули из бара "Барракуда".} #Given if Dude is thrown out of bar.

#WARNING FLOAT IF DUDE HAS WEAPON EQUIPPED
{150}{}{Сэр, уберите оружие. Живо.} #First warning. Only Dude.
{151}{}{Мэм, уберите оружие. Живо.} #First warning. Only Dudette.
{152}{}{Убери оружие, а то придется вышвырнуть тебя на улицу.} #Final warning.
{153}{}{Все, я тебя предупреждала. А теперь вали на хрен!} #fade-to-black and place Dude outside of Barracuda Bar. Give screen message '103'. NPC J and Casey will force node001 or node003 for the next 12 ingame hours before Dude can freely enter again.

#FLOATS: STEAL FAIL
{160}{}{Хорош уже, а то мы с тобой не поладим.}
{161}{}{Таких засранцев ничем не проймешь. На выход, живо!} #fade-to-black and place Dude outside of Barracuda Bar. Give screen message '103'. NPC J and Casey will force node001 or node003 for the next 12 ingame hours before Dude can freely enter again.

#FLOATS: DENY INTERACTION WITH OBJECT
{170}{}{Не трогай, черт возьми. Второй раз не скажу.}
{171}{}{Я тебе что сказала, дубина? На выход!} #fade-to-black and place Dude outside of Barracuda Bar. Give screen message '103'. NPC J and Casey will force node001 or node003 for the next 12 ingame hours before Dude can freely enter again.

#FLOATS: RANDOM TALK-TO FLOATS
{180}{}{Я тут вышибала. За выпивкой к бармену.}
{181}{}{Да, J - первая буква моего имени. И нет, зовут меня не Джей.}
{182}{}{С Бешеной лучше не ссориться. Она бывает, как бы это сказать... крута на расправу. И наверняка уже подшофе. *Подмигивает*}
{183}{}{Только без фокусов, ясно?}
{184}{}{Вонь? А, да к ней привыкаешь.}
{185}{}{Да иди уже, выпей чего-нибудь. Я же не *настолько* интересная.}
{186}{}{Извини, мне за порядком следить надо. Народ у нас порой буйный.}
{187}{}{Хочешь кому-нибудь все уши прожужжать? Попробуй с Фредом-Фантазером. Спорим, не осилишь? *Подмигивает*} #Disable if NPC Far-Fetch-Fred is dead.
{188}{}{Люси милашка, только ты ширинку-то застегни. За такую девчонку и сесть можно.} #Male Dude only. Disable if NPC Lucy is dead OR Quest: Lucy, You're Not Home? is active.
{189}{}{Никак не пойму, чего Люси с Джеймсом таскается. Он же такой... мудак.} #Disable if NPC Lucy is dead OR Quest: Lucy, You're Not Home? is active.
{190}{}{Скучаю по Люси. С ней тут всегда веселей было...} #Only used if NPC Lucy is dead.
{191}{}{Бойцам "Авангарда" в "Барракуде" всегда рады.} #Reputation Title: Proletarian Vanguard
{192}{}{Сколько крови пролилось... Хорошо хоть теперь вся эта хренотень понемногу утихает.} #Reputation Title: Proletarian Vanguard
{193}{}{Столько хороших людей погибло... Дороговато нам этот мир обошелся.} #Reputation Title: Proletarian Vanguard
{194}{}{Ты у нас теперь вроде как герой. Только у Бешеной на дармовщинку не рассчитывай. *Подмигивает*} #Reputation Title: Proletarian Vanguard
{195}{}{Привет, помощник.} #Reputation Title: Honorary Deputy
{196}{}{Можешь передать Баску, что у нас все тихо. Никаких происшествий.} #Reputation Title: Honorary Deputy
{197}{}{Только без вольностей. Правила для всех одни.} #Reputation Title: Honorary Deputy
{198}{}{Народ тут до сих пор ходит как в воду опущенный. Ты не переживай. Все правильно.} #Reputation Title: Honorary Deputy
{199}{}{Ну что, гордость распирает? А гордиться-то и нечем...} #Reputation Title: Flunky. Disable all other talk-to floats.
{200}{}{Мне с прихвостнями Джеймса говорить не о чем.} #Reputation Title: Flunky. Disable all other talk-to floats.
{201}{}{[Не обращает на вас внимания.]} #Reputation Title: Flunky. Disable all other talk-to floats.
{202}{}{Я за тобой слежу...} #Reputation Title: Flunky. Disable all other talk-to floats.

#FRENZY PISSED RANDOM TALK-TO FLOATS
{210}{}{Ох и зла же на тебя Бешеная. Считай, ты и мне уже не нравишься.}
{211}{}{Влипнешь в неприятности, на меня не рассчитывай.}
{212}{}{Чуешь, как всем не по себе? Это все из-за *тебя*.}

#------NODES USED IF DUDE HAS BEEN KICKED OUT OF BAR------

#node001: Greeting node force initiated if Dude tries to approach/walk past NPC. Disable after 12 in-game hours.
{300}{}{Так просто я тебя обратно не пущу. Погуляй пока, зайди попозже. *Пожалуйста*.}
{301}{}{Да что за бред! Пусти меня обратно!} #node002
{302}{}{Ладно. [Уйти]} #end. Force Dude back two hexes.

#node002
{310}{}{Думаешь, если погромче поорешь и позлишься, это поможет? А? Пойди поучись хорошим манерам, а там посмотрим.}
{311}{}{Да плевать. [Уйти]} #end. Force Dude back two hexes.

#node003: Greeting node force initiated if Dude tries to approach/walk past NPC. Dude has reputation title 'Flunky'. Disable after 12 in-game hours.
{320}{}{Отвали, сопляк. Тебе еще в углу стоять и стоять.}
{321}{}{Ты точно хочешь связываться с друзьями Джеймса?} #node004
{322}{}{Да пошла ты. [Уйти]} #end. Force Dude back two hexes.

#node004
{330}{}{*Гнусавит* "Ты точно хочешь связываться с друзьями Джеймса?" Ой, не смеши. Вали отсюда к чертовой матери, сопляк.}
{331}{}{Да пошла ты. [Уйти]} #end. Force Dude back two hexes.

----------------------------------
