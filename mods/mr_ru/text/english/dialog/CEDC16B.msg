#########################################################################################
# This is the dialogue file for a Brotherhood guard in the sewers of Cedar (ID???).	#
# This .txt is written for Fallout 2 total conversion mod, Mutants Rising by skye sken	#
#########################################################################################

# SPECIFIC SCRIPTING

# This file is used for all of the guards in the sewers, though only one of them should initiate proper dialogue.
# If Dude is not part of the brotherhood, the sentries will become hostile upon sight and shout warning floats.
# These guys should be clad in regular issue brotherhood combat armor. No one wants to take a powered armor down there.
# When the random wastelander wretch is approaching the guard hub, the sub-sergeant should wait until he's very close to the hub before he will initiate combat and shoot the guy to death, then initiate conversation calling Dude a coward.
# The sub-sergeant has no dialogue for dumb dude. He should use the same bored floats if Dude is an initiate, but has a special set of floats if Dude is a Knight or a Paladin.


# NPC DESCRIPTIONS & QUEST MESSAGES

{100}{}{Вы видите часового Братства.}
{101}{}{Скучает на посту.}

{102}{}{Вы видите женщину на посту Братства.}
{103}{}{Скучает на посту.}

{104}{}{Вы видите часового Братства.}
{105}{}{Он явно нервничает.}

{106}{}{Вы видите младшего сержанта Братства.}
{107}{}{Еще немного, и он помрет со скуки.}


# FLOATS

## when cleaning up bodies ##
{130}{}{Ох, неохота мне всю эту дрянь убирать.}
{131}{}{Ух... Сейчас меня вывернет.}
{132}{}{И как мы их по лестнице наверх потащим?}
{133}{}{Может, просто свалим их за углом?}
{134}{}{Не помню, чтобы мы так договаривались.}

## Sub-sergeant talk to floats if Dude is a Knight or a Paladin ##
{140}{}{И как таких, как ты, только повышают... Да и в Братство-то как берут?}
{141}{}{Слабоумным здесь не место.}
{142}{}{"Сэр".}
{143}{}{Погляжу на тебя, и вся вера в Братство куда-то девается.}
{144}{}{Да перестань ты в носу ковырять, а?}
{145}{}{Ты не принимай мои слова так буквально. Буквы-то хоть знаешь?}
{146}{}{Можно бы доложить обстановку, да какой тебе от этого прок?}
{147}{}{Значит, родился у мутанта и когтя смерти ребенок, и... А, проехали.}
{148}{}{Ты ведь понятия не имеешь, что делаешь, да?}
{149}{}{Мик, глянь! Этому чуду и впрямь выдали силовую броню!} #if Dumb Dude has a powered armor on

## Alert floats for all guard types if Dude is not permitted inside the city but sneaks in and is seen ##
{150}{}{Тревога! Нарушитель! Тревога!}
{151}{}{Крыса к нам пожаловала!}
{152}{}{Смотрите в оба, парни!}
{153}{}{Огонь!}
{154}{}{Стой! Бросай оружие, и мы быстро с тобой покончим!}
{155}{}{Вон еще один!}
{156}{}{Внимание! Посторонние!}
{157}{}{Очистить коридоры!}
{158}{}{Убирайся! Этот туннель принадлежит Братству!}
{159}{}{Сюда бы бригаду ассенизаторов!}

## Talk-to: Nervous bored guard: Dude is an initiate ##
{160}{}{Что это было?}
{161}{}{Что там все время так жутко завывает?}
{162}{}{Поскорей бы смена кончилась.}
{163}{}{У меня от этого места мурашки по коже.}
{164}{}{В такой темноте хрен прицелишься...}
{165}{}{Лишь бы опять ничего не засорилось.}
{166}{}{Добрый день, послушник. Или уже ночь?}
{167}{}{Поговори с младшим сержантом. Я тут недавно.}
{168}{}{Ну и древняя же здесь канализация.}
{169}{}{Принесешь мне из столовой пачку лапши?}

## Talk-to: Nervous bored guard: Dude is a knight / paladin ##
{170}{}{Э-э... Д-да, сэр?}
{171}{}{Без происшествий, сэр.}
{172}{}{Я... Э-э... У нас тут все тихо, сэр.}
{173}{}{Как поживаете, сэр? То есть... Ничего, сэр. Извините. Сэр.}
{174}{}{Да я-то что, сэр. Младший сержант вон там, сэр.}
{200}{}{Мне отсюда ничего не было видно. Прошу вас, только не надо со мной так, как с Лэндоном!} #if Landon killed by Joseph because dude ratted on him

## Talk-to: Bored guard: Dude is an initiate ##
{175}{}{Хоть бы что-нибудь стряслось для разнообразия.}
{176}{}{Мне еще стоять и стоять, приятель.}
{177}{}{Из новеньких?}
{178}{}{Ну и зелень.}
{179}{}{*Зевает* Скукотища.}
{180}{}{Когда уже опять дадут пострелять по этим оборванцам?}
{181}{}{Младший сержант - свой парень. Он там, у баррикад.}
{182}{}{Сдам смену и на боковую.}
{183}{}{Поставили бы рыцари здесь пару автоматических турелей, и нам бы мучиться не пришлось.}
{184}{}{Прикурить не найдется, дружище?}

## Talk-to: Bored guard: Dude is a knight / paladin ##
{185}{}{Что-то не так, сэр?}
{186}{}{Смир-р-но!}
{187}{}{Докладывать не о чем, сэр.}
{188}{}{Несу караульную службу, сэр.}
{189}{}{Не сплю, бдительности не теряю, сэр.}

## Pickpocket failed for all guards ##
{190}{}{Какого...} #hostile
{191}{}{Мудак хренов.} #hostile
{192}{}{И кто только таких в Братство пускает?} #hostile

## Sub-sergeant says this when a desperate wastelander is sneaking closer to the barricade and Dude is supposed to shoot him
{193}{}{Вон один. Давай, орел, покажи класс.}

## Floats for the random dude that walks towards the hub after Dude agrees to shoot the next guy ##
## moved to CEDC61
{194}{}{Прошу вас, помогите нам...}
{195}{}{Вы бы знали, как нам худо за стенами вашего города.}
{196}{}{Мне бы только поесть.}
{197}{}{Не стреляйте! Давайте договоримся!}
{198}{}{Что мне сделать, чтобы вы меня впустили?!}
{199}{}{У вас же всего полно. Пожалуйста...}


