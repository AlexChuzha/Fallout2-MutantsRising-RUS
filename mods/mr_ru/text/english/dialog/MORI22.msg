#########################################################################################
# This is the dialogue file for the Radiocity computer which disables turrets (MORI28).	#
# This .txt is written for Fallout 2 total conversion mod, Mutants Rising by skye sken	#
#########################################################################################

# Using explosives on this terminal and destroying it: could be cool if that at least shut down the force fields, or made them fluctuate randomly? This would also prompt some closeby super mutant soldiers to investigate what blew up the power terminal? It could also spawn some additional mutants. I wouldn't let this method disable the plasma turrets, as it's too easy.


{100}{}{Вы видите компьютерный терминал.}
{101}{}{К нему подведено множество силовых кабелей.}

{102}{}{В доступе отказано.} #if terminal is locked down


### DIALOGUE ###

#node001
{200}{}{Резервная электростанция в режиме ожидания.}
{201}{}{Сводка о работе систем.} #node002
{202}{}{Отключить силовые поля.} #allow only if Dude has been to node002: node003
{203}{}{Выключить свет.} #allow only if Dude has been to node002: node006
{204}{}{Перепрограммировать автоматическую защиту.} #allow only if Dude has been to node002: node007
{205}{}{Включить силовые поля.} #if force fields are shut: node009
{206}{}{Включить автоматическую защиту.} #if automated defenses are shut: node010
{207}{}{Выход.} #end

#node002
{210}{}{Силовые поля ВКЛЮЧЕНЫ. Свет ВКЛЮЧЕН. Автоматическая защита ТОЛЬКО НА УРОВНЕ 3.} #all on
{211}{}{Силовые поля ОТКЛЮЧЕНЫ. Свет ВКЛЮЧЕН. Автоматическая защита ТОЛЬКО НА УРОВНЕ 3.} #only ff disabled
{212}{}{Силовые поля ВКЛЮЧЕНЫ. Свет ВКЛЮЧЕН. Автоматическая защита ПЕРЕПРОГРАММИРОВАНА.} #only defenses disabled
{213}{}{Силовые поля ОТКЛЮЧЕНЫ. Свет ВКЛЮЧЕН. Автоматическая защита ПЕРЕПРОГРАММИРОВАНА.} #both disabled
# allow here all the same choices as in node001 except 201

#node003
{220}{}{Для управления силовыми полями введите код доступа.}
{221}{}{[Взломать систему]} #if Science 100+ go to node004, otherwise go to node005
{222}{}{[Попробовать угадать пароль]} #if LUCK 10 go to node004, otherwise go to node005
{223}{}{Выход.} #end

#node004 --> Shut down all force fields in the base: if possible, make some super mutant soldiers walk toward this terminal to investigate why they shut down
{230}{}{Силовые поля ОТКЛЮЧЕНЫ.}
{231}{}{В главное меню.} #node001
{232}{}{Выход.} #end

#node005
{240}{}{Ошибка. Неверный код.}
{241}{}{Внимание! Отключение основной электростанции...} #on 4th failed attempt will lock down the computer; if possible make some closeby mutants walk toward the computer to investigate
{242}{}{В главное меню.} #node001
{243}{}{Выход.} #end

#node006
{250}{}{Ошибка. Изменить настройки освещения невозможно.}
{251}{}{В главное меню.} #node001
{252}{}{Выход.} #end

#node007
{260}{}{Для управления автоматической защитой введите код доступа.}
{261}{}{[Взломать систему]} #if Science 90+ go to node008, otherwise go to node005
{262}{}{[Попробовать угадать пароль]} #if LUCK 10 go to node008, otherwise go to node005
{263}{}{Выход.} #end

#node008 --> Shut down the plasma turrets in Level 3
# depending on skill level:
# 120+: attack Morrow
# 110-119: disable
# 90-109: attack randomly
{270}{}{Автоматическая защита ПЕРЕПРОГРАММИРОВАНА.}
{271}{}{В главное меню.} #node001
{272}{}{Выход.} #end

#node009 --> Enable all force fields
{280}{}{Силовые поля ВКЛЮЧЕНЫ.}
{281}{}{В главное меню.} #node001
{282}{}{Выход.} #end

#node010 --> Enable plasma turrets in level 3
{290}{}{Автоматическая защита ВКЛЮЧЕНА.}
{291}{}{В главное меню.} #node001
{292}{}{Выход.} #end