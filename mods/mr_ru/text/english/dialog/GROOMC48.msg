#BONE: GROOMC48
#NODES 001 - 002: NORMAL AND DUMBDUDE NODES.
#..................... By Jinx.

#DESCRIPTION
{100}{}{Вы видите очень старую и злую собаку.}
{101}{}{Вы видите Косточку.}
{102}{}{Старая, облезлая, полуслепая... А горло вам по-прежнему может перегрызть в два счета.}

#FLOATS: DENY INTERACTION WITH OBJECT (NOT USED IF WEARING GOPHERS ROBES)
{120}{}{Р-р-р...}

#IDLE FLOATS WHEN CLOSE WHILE WEARING GOPHERS ROBES
{130}{}{*Зевает*}
{131}{}{*Принюхивается*}

#TALK-TO FLOATS IF WEARING GOPHERS ROBES
{140}{}{[Лениво виляет хвостом.]}
{141}{}{*Часто дышит, высунув язык*}
{142}{}{*Принюхивается* Рав?}

#------NORMAL AND DUMBDUDE NODES------

#NODE_001: Forced greeting node if Dude comes within 2 hexes. Not used if Dude is wearing Gophers Robes.
{210}{}{[При вашем приближении старая собака глухо рычит и скалит зубы.]}
{211}{}{Хочешь вкусненького, девочка? Вот, вяленое мяско, сочное.} #Dude has meat jerky. N002
{212}{}{Э-э... Хорошая собачка. [Отступить]} #end. Force Dude back 2 hexes.
{213}{}{Собачка хочет мяска? Вкусно, ням-ням! [Погладить себя по животу]} #DumbDude only. has meat jerky. N002
{214}{}{Э... Собачка не хочет? Ладно. [Отступить]} #DumbDude only. end. Force back 2 hexes.

#NODE_002
{220}{}{[Вяленое мясо ее совсем не интересует. Ей *куда интереснее* прикинуть, какой кусок можно отхватить от вас.] Р-р-р-р...}
{221}{}{Все, все, ухожу. [Отступить]} #end. Force Dude back 2 hexes.
{222}{}{Э... Собачка не хочет? Ладно. [Отступить]} #DumbDude only. end. Force back 2 hexes.