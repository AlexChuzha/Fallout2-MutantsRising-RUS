#This text file is for LVC93, Gary's Ghoul Thug
#This text file was written by Angry (Steve Lowther) for Mutants Rising, by Nuclear Winter Studios
#floats only


#hostile with Dude if during midnight attacks
#Appearance: General ghoul, Harold ghoul


#DESCRIPTION
{100}{}{Вы видите хорошо вооруженного гуля.}
{101}{}{Вы видите гуля-головореза.}
{102}{}{Этот гуль вечно хмурится.}


#COMBAT FLOATS
{150}{}{Истеки кровью!}
{151}{}{Им ведь надо в голову стрелять, а?} #IF hit in head
{152}{}{Смерть всем гладкокожим!}
{153}{}{Ну как тебе пуля в голову?} #IF hits Dude in head
{154}{}{Сдохни, гладкокожая тварь!}
{155}{}{Буду лупить тебя, как свою собаку!}
{156}{}{Беги, если хочешь. Все равно пулю в спину получишь.}
{157}{}{Я этого ждал годами.}
{158}{}{Кто-то сейчас сдохнет, и это точно не я.}
{159}{}{Ни война, ни пустошь меня не убили. А уж тебе-то меня и подавно не убить.} #IF hit
{160}{}{Кажется, я ошибся. А ты ведь и правда можешь меня убить.} #IF near death

#NON COMBAT FLOATS
{165}{}{Отъебись, гладкокожая тварь.} #interact once
{166}{}{Отъебись, говорю.} #interact twice
{167}{}{Уходи.} #interact third: #all following
{168}{}{Жить хочешь, отъебись.}
{169}{}{До чего же ты меня достаешь.}
{170}{}{Проваливай на хер.}
{171}{}{Ты меня бесишь.}
{172}{}{Говнокожий.}

#SPECIAL FLOATS
{200}{}{Вон он! Держи его!} #used when initiating combat from ghoul town alert (map var 2), male only
{201}{}{Вон она! Держи ее!} #used when initiating combat from ghoul town alert (map var 2), female only


