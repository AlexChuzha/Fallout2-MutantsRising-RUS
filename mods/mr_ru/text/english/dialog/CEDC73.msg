#########################################################################################
# This is the dialogue file for Brotherhood Outfitter, the Cedar City Merchant (CEDC73)	#
# This file is written for Fallout 2 total conversion mod, Mutants Rising by skye sken	#
#########################################################################################

# SPECIFIC SCRIPTING

# This critter should be located in the welcoming building on the entrance level to Cedar City, in the warehouse connected to Weathers' office
# Appearance is male in combat armor (no weapon out, but can an advanced weapon in pocket for engagements, unpickpocketable?)
# Sells high tier energy weapons, big guns, unarmed, melee, tech, ammo and other gear for outrageous prices (highest prices in game)
# Will only buy back high technology items, so you can barter with him only with such items
# If possible, he will have a large amount of caps which should regenerate every month, but he doesn't take them back in trade?
# Doesn't do trade with Dude who is under level 6, responds with floats instead


# NPC DESCRIPTIONS & QUEST MESSAGES

{100}{}{Вы видите торговца Братства Стали.}
{101}{}{Судя по обветренному лицу, он повидал немало. Похоже, сейчас его вполне устраивает непыльная работа за прилавком.}


# FLOATS

# pickpicket failure
{150}{}{Стража!}

# not selling (if dude was cast out of Brotherhood)
{160}{}{Освободите помещение.}
{161}{}{Больше мы с вами дела иметь не будем.}
{162}{}{Уходите.}

# float responses if player is under level 6
{170}{}{Похоже, нам с вами торговать нечем.}
{171}{}{Вот найдешь что-нибудь ценное, тогда и приходи, малыш.}
{172}{}{Обслуживаем только серьезных клиентов.}
{173}{}{Ничего не трогать.}
{174}{}{Пообтешитесь малость и возвращайтесь.}


# DIALOGUE

#node001
{200}{}{Добро пожаловать в Хранилище Братства, чужак. Если у вас есть с собой какая-нибудь техника, мы ее купим.} #if Dude is not part of the BoS
{201}{}{Рад вас видеть, послушник. Есть что сдать в Хранилище? Принимаем любую технику.} #if Dude is an initiate
{202}{}{Добрый день, рыцарь. Если хотите, мы выкупим у вас технику.} #if Dude is a knight
{203}{}{Добрый день, сэр. Есть какая-нибудь техника для нашего Хранилища?} #if Dude is a paladin
{204}{}{Сейчас посмотрим. [Торговать]} #start trade, then go to node002
{205}{}{Неважно.} #end
{206}{}{Лана. [Торговать]} #dumb: start trade, then go to node002
{207}{}{Угу.} #dumb: end

#node002
{210}{}{Всю технику, что найдете, несите к нам. Больше вам нигде не дадут.} #if Dude is not part of the BoS
{211}{}{Братство победит.} #if Dude is part of the BoS
{212}{}{Давайте еще поторгуем.} #start trade again, then return to this node after
{213}{}{Моя торговать, пажалста.} #dumb: start trade again, then return to this node after
{214}{}{[Уйти]} #end