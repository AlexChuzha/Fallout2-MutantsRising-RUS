#SHUFFLESTOP GENERATOR
#..................... By Jinx.
#NOTE: Dude can use Repair on the generator directly rather than interacting with it. Skill:Repair:>=50 needed. Disable dialogue interaction with generator. Activate lights in Shufflestop. Set 'SantiagoSafe' to use greeting node 'N002' if not unlocked yet. Give Dude screen message '101'.

#DESCRIPTION
{100}{}{Вы видите генератор Шаффлстопа.}

#SCREEN MESSAGES
{101}{}{Вы вернули свет в мертвый город.} #Given if Dude re-activates the generator with Repair. +25xp.
{102}{}{Вы долго возитесь с генератором. Толку никакого, только нервы себе потрепали да пару раз получили удар током.}
{103}{}{Генератор и так работает на полную мощность.}
{104}{}{Одними инструментами тут не обойтись. Примените навык "Ремонт" к самому генератору.}

#---NORMAL DUDE NODES---

#NODE_001
{200}{}{[Генератор едва слышно гудит. Он явно работает вполсилы.]}
{201}{}{[Попробовать запустить генератор на полную мощность и снова подать ток в город]} #Skill:Repair:<=49. Fade-out-fade-in screen. Forward time 10 minutes. N002
{202}{}{[Попробовать запустить генератор на полную мощность и снова подать ток в город]} #Skill:Repair:>=50. Fade-out-fade-in screen. Forward time 10 minutes. N003
{203}{}{[Оставить генератор в покое]} #end

#NODE_002
{210}{}{[Вы долго возитесь с генератором. Толку никакого, только нервы себе потрепали да пару раз получили удар током.]}
{211}{}{[Оставить генератор в покое]} #end

#NODE_003
{220}{}{[Вам удается переключить питание и вывести генератор на полную мощность. Он громко и ровно гудит. Слышится потрескивание. По старым проводам снова идет ток.]}
{221}{}{[Конец]} #Disable dialogue interaction with generator. Activate lights in Shufflestop. Set 'SantiagoSafe' to use greeting node 'N002' if not unlocked yet. Give Dude screen message '101'. end.

#---DUMBDUDE NODES---

#NODE_004
{230}{}{[Большая железяка что-то бормочет. Дома такие железяки громко рычали. Может, эта заболела?]}
{231}{}{[Поковыряться внутри, посмотреть, все ли на месте]} #Skill:Repair:<=49. Fade-out-fade-in screen. Forward time 10 minutes. N006
{232}{}{[Поковыряться внутри, посмотреть, все ли на месте]} #Skill:Repair:>=50. Fade-out-fade-in screen. Forward time 30 minutes. N007
{233}{}{[Стукнуть кулаком, как дядя Майк дома делал]} #Disable option after one use. N005
{234}{}{[Оставить в покое]} #end

#NODE_005
{240}{}{[На железяке маленькая вмятина, на костяшках пальцев синяки. Вот и весь толк.]}
{241}{}{[Поковыряться внутри, посмотреть, все ли на месте]} #Skill:Repair:<=49. Fade-out-fade-in screen. Forward time 10 minutes. N006
{242}{}{[Поковыряться внутри, посмотреть, все ли на месте]} #Skill:Repair:>=50. Fade-out-fade-in screen. Forward time 30 minutes. N007
{243}{}{[Оставить в покое]} #end

#NODE_006
{250}{}{[Вы долго ковыряетесь у железяки внутри. Только зря разозлились, да еще пару раз током дернуло.]}
{251}{}{У-ух! Глупая железяка! [Уйти]} #end

#NODE_007
{260}{}{[Вы долго перекладываете толстые и тонкие провода внутри железяки, пока все не становится как дома. Сначала она кашляет, потом принимается гудеть, рычать и потрескивать. Кажется, выздоравливает!]}
{261}{}{[Конец]} #Disable dialogue interaction with generator. Activate lights in Shufflestop. Set 'SantiagoSafe' to use greeting node 'N006' if not unlocked yet. Give DumbDude screen message '101'. end.
