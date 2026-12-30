#HAM RADIO
#..................... By Jinx.

#DESCRIPTION
{100}{}{Вы видите старую любительскую радиостанцию. Похоже, она работает на передачу.} #Examine desc. if bullhorn is still active and ham radio has not been inactivated.
{101}{}{Вы видите старую любительскую радиостанцию. Она выключена.} #Examine desc. if bullhorn has been disabled or ham radio has been inactivated.

#SCREEN MESSAGES
{110}{}{Слава тебе, Господи! Безумные проповеди наконец-то смолкли.} #Given if ham radio is turned off and inactivated.

#FLOATS: IF DUDE TRIES TO INTERACT AFTER INACTIVATING HAM RADIO OR DISABLING BULLHORN
{120}{}{Радиостанция уже выключена.}

#---DUDE NODES---

#NODE_001: Ham radio is 'active' and can be interacted with.
{200}{}{[Радиостанция тихонько гудит. Похоже, это она крутит запись, которую слышно из громкоговорителя на площади.]}
{201}{}{[Выключить радиостанцию]} #Dude receives screen message '110' and +15xp. Set ham radio to inactive. end.
{202}{}{[Оставить в покое]} #end.

#---DUMBDUDE NODES---

#NODE_002: Ham radio is 'active' and can be interacted with.
{300}{}{[Радиостанция тихонько гудит. Похоже, это она крутит запись, которую слышно из громкоговорителя на площади.]}
{301}{}{[Щелкнуть выключателем "Заткнись"]} #Repair:>=25/Science:=>25. DumbDude receives screen message '110' and +15xp. Set ham radio to inactive. end.
{302}{}{[Колотить кулаком, пока не заткнется]} #DumbDude receives screen message '110'. Set ham radio to inactive. end.
{303}{}{[Оставить в покое]} #end.
