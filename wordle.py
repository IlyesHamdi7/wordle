import random

# Word list - you can expand this!
WORD_LIST = [
    "apple", "brave", "chain", "dwarf", "eagle", "faint", "gloom", "happy",
    "igloo", "joker", "kneel", "lemon", "magic", "night", "olive", "piano",
    "queen", "river", "stone", "tiger", "ultra", "vivid", "witch", "xenon",
    "yacht", "zebra", "about", "above", "abuse", "actor", "acute", "admit",
    "adopt", "adult", "after", "again", "agent", "agree", "ahead", "alarm",
    "album", "alert", "alike", "align", "alike", "alive", "alley", "allow",
    "alone", "along", "aloud", "alter", "angel", "anger", "angle", "angry",
    "anime", "ankle", "annex", "antic", "anvil", "apart", "aptly", "argue",
    "arise", "armor", "aroma", "arose", "array", "arrow", "asset", "atlas",
    "attic", "audio", "audit", "avoid", "awake", "award", "awful", "badly",
    "baker", "basic", "basis", "batch", "beach", "beard", "beast", "begin",
    "being", "below", "bench", "bible", "birth", "black", "blade", "blame",
    "bland", "blank", "blast", "blaze", "bleed", "bless", "blind", "block",
    "blood", "bloom", "blown", "board", "bound", "brain", "brand", "bread",
    "break", "breed", "bride", "brief", "bring", "broad", "broke", "brook",
    "brown", "brush", "buddy", "build", "built", "burst", "buyer", "cabin",
    "cache", "camel", "candy", "carry", "catch", "cause", "cease", "chart",
    "chase", "check", "cheek", "chess", "chest", "chief", "child", "chime",
    "chomp", "chose", "civic", "civil", "clamp", "clank", "clash", "class",
    "clean", "clear", "clerk", "click", "cliff", "climb", "cling", "clock",
    "clone", "close", "cloth", "cloud", "clout", "coast", "cobra", "codes",
    "comet", "comic", "comma", "coral", "could", "count", "court", "cover",
    "crack", "craft", "crane", "crash", "crazy", "cream", "creek", "crime",
    "crisp", "cross", "crowd", "crown", "cruel", "crush", "crust", "curve",
    "cycle", "daily", "dairy", "dance", "dandy", "datum", "deals", "death",
    "debut", "delta", "dense", "depth", "derby", "devil", "digit", "dirty",
    "disco", "dodge", "doing", "dolly", "donor", "doubt", "dough", "draft",
    "drain", "drama", "drank", "drawn", "dream", "dress", "drink", "drive",
    "drone", "drove", "truck", "trunk", "truth", "tulip", "tuner", "tunic",
    "turns", "tweak", "twice", "twist", "tying", "under", "unify", "unite",
    "unity", "until", "upper", "upset", "urban", "usage", "usual", "usurp",
    "valid", "value", "valve", "video", "vigor", "viral", "virus", "visit",
    "visor", "vista", "vital", "vocal", "voice", "voter", "vying", "wagon",
    "waist", "waste", "watch", "water", "weary", "weave", "wedge", "weigh",
    "weird", "whale", "wheat", "wheel", "where", "which", "while", "white",
    "whole", "whose", "wield", "windy", "woman", "women", "world", "worry",
    "worse", "worst", "would", "wound", "wrath", "wrist", "write", "wrote",
    "yield", "young", "yours", "youth", "zonal", "cigar","rebut","sissy","humph","awake","blush","focal","evade","naval","serve",
    "heath","dwarf","model","karma","stink","grade","quiet","bench","abate","feign",
    "major","death","fresh","crust","stool","colon","abase","marry","react","batty",
    "pride","floss","helix","croak","staff","paper","unfed","whelp","trawl","outdo",
    "adobe","crazy","sower","repay","digit","crate","cluck","spike","mimic","pound",
    "maxim","linen","unmet","flesh","booby","forth","first","stand","belly","ivory",
    "seedy","print","yearn","drain","bribe","stout","panel","crass","flume","offal",
    "agree","error","swirl","argue","bleed","delta","flick","totem","wooer","front",
    "shrub","parry","biome","lapel","start","greet","goner","golem","lusty","loopy",
    "round","audit","lying","gamma","labor","islet","civic","forge","corny","moult",
    "basic","salad","agate","spicy","spray","essay","fjord","spend","kebab","guild",
    "aback","motor","alone","hatch","hyper","thumb","dowry","ought","belch","dutch",
    "pilot","tweed","comet","jaunt","enema","steed","abyss","growl","fling","dozen",
    "boozy","erode","world","gouge","click","briar","great","altar","pulpy","blurt",
    "coast","duchy","groin","fixer","group","rogue","badly","smart","pithy","gaudy",
    "chill","heron","vodka","finer","surer","radio","rouge","perch","retch","wrote",
    "clock","tilde","store","prove","bring","solve","cheat","grime","exult","usher",
    "epoch","triad","break","rhino","viral","conic","masse","sonic","vital","trace",
    "using","peach","champ","baton","brake","pluck","craze","gripe","weary","picky",
    "acute","ferry","aside","tapir","troll","unify","rebus","boost","truss","siege",
    "tiger","banal","slump","crank","gorge","query","drink","favor","abbey","tangy",
    "panic","solar","shire","proxy","point","robot","prick","wince","crimp","knoll",
    "sugar","whack","mount","perky","could","wrung","light","those","moist","shard",
    "pleat","aloft","skill","elder","frame","humor","pause","ulcer","ultra","robin",
    "cynic","aroma","caulk","shake","dodge","swill","tacit","other","thorn","trove",
    "bloke","vivid","spill","chant","choke","rupee","nasty","mourn","ahead","brine",
    "cloth","hoard","sweet","month","lapse","watch","today","focus","smelt","tease",
    "cater","movie","lynch","saute","allow","renew","their","slosh","purge","chest",
    "depot","epoxy","nymph","found","shall","harry","stove","lowly","snout","trope",
    "fewer","shawl","natal","comma","foray","scare","stair","black","squad","royal",
    "chunk","mince","slave","shame","cheek","ample","flair","foyer","cargo","oxide",
    "plant","olive","inert","askew","heist","shown","zesty","trash","fella","larva",
    "forgo","story","hairy","train","homer","badge","midst","canny","fetus","butch",
    "farce","slung","tipsy","metal","yield","delve","being","scour","glass","gamer",
    "scrap","money","hinge","album","vouch","asset","tiara","crept","bayou","atoll",
    "manor","creak","showy","phase","froth","depth","gloom","flood","trait","girth",
    "piety","payer","goose","float","donor","atone","primo","apron","blown","cacao",
    "loser","input","gloat","awful","brink","smite","beady","rusty","retro","droll",
    "gawky","hutch","pinto","gaily","egret","lilac","sever","field","fluff","hydro",
    "flack","agape","wench","voice","stead","stalk","berth","madam","night","bland",
    "liver","wedge","augur","roomy","wacky","flock","angry","bobby","trite","aphid",
    "tryst","midge","power","elope","cinch","motto","stomp","upset","bluff","cramp",
    "quart","coyly","youth","rhyme","buggy","alien","smear","unfit","patty","cling",
    "glean","label","hunky","khaki","poker","gruel","twice","twang","shrug","treat",
    "waste","merit","woven","needy","clown","widow","irony","ruder","gauze","chief",
    "onset","prize","fungi","charm","gully","inter","whoop","taunt","leery","class",
    "theme","lofty","tibia","booze","alpha","thyme","eclat","doubt","parer","chute",
    "stick","trice","alike","sooth","recap","saint","liege","glory","grate","admit",
    "brisk","soggy","usurp","scald","scorn","leave","twine","sting","bough","marsh",
    "sloth","dandy","vigor","howdy","enjoy","valid","ionic","equal","floor","catch",
    "spade","stein","exist","quirk","denim","grove","spiel","mummy","fault","foggy",
    "flout","carry","sneak","libel","waltz","aptly","piney","inept","aloud","photo",
    "dream","stale","vomit","ombre","fanny","unite","snarl","baker","there","glyph",
    "pooch","hippy","spell","folly","louse","gulch","vault","godly","threw","fleet",
    "grave","inane","shock","crave","spite","valve","skimp","claim","rainy","musty",
    "pique","daddy","quasi","arise","aging","valet","opium","avert","stuck","recut",
    "mulch","genre","plume","rifle","count","incur","total","wrest","mocha","deter",
    "study","lover","safer","rivet","funny","smoke","mound","undue","sedan","pagan",
    "swine","guile","gusty","equip","tough","canoe","chaos","covet","human","udder",
    "lunch","blast","stray","manga","melee","lefty","quick","paste","given","octet",
    "risen","groan","leaky","grind","carve","loose","sadly","spilt","apple","slack",
    "honey","final","sheen","eerie","minty","slick","derby","wharf","spelt","coach",
    "erupt","singe","price","spawn","fairy","jiffy","filmy","stack","chose","sleep",
    "ardor","nanny","niece","woozy","handy","grace","ditto","stank","cream","usual",
    "diode","valor","angle","ninja","muddy","chase","reply","prone","spoil","heart",
    "shade","diner","arson","onion","sleet","dowel","couch","palsy","bowel","smile",
    "evoke","creek","lance","eagle","idiot","siren","built","embed","award","dross",
    "annul","goody","frown","patio","laden","humid","elite","lymph","edify","might",
    "reset","visit","gusto","purse","vapor","crock","write","sunny","loath","chaff",
    "slide","queer","venom","stamp","sorry","still","acorn","aping","pushy","tamer",
    "hater","mania","awoke","brawn","swift","exile","birch","lucky","freer","risky",
    "ghost","plier","lunar","winch","snare","nurse","house","borax","nicer","lurch",
    "exalt","about","savvy","toxin","tunic","pried","inlay","chump","lanky","cress",
    "eater","elude","cycle","kitty","boule","moron","tenet","place","lobby","plush",
    "vigil","index","blink","clung","qualm","croup","clink","juicy","stage","decay",
    "nerve","flier","shaft","crook","clean","china","ridge","vowel","gnome","snuck",
    "icing","spiny","rigor","snail","flown","rabid","prose","thank","poppy","budge",
    "fiber","moldy","dowdy","kneel","track","caddy","quell","dumpy","paler","swore",
    "rebar","scuba","splat","flyer","horny","mason","doing","ozone","amply","molar",
    "ovary","beset","queue","cliff","magic","truce","sport","fritz","edict","twirl",
    "verse","llama","eaten","range","whisk","hovel","rehab","macaw","sigma","spout",
    "verve","sushi","dying","fetid","brain","buddy","thump","scion","candy","chord",
    "basin","march","crowd","arbor","gayly","musky","stain","dally","bless","bravo",
    "stung","title","ruler","kiosk","blond","ennui","layer","fluid","tatty","score",
    "cutie","zebra","barge","matey","bluer","aider","shook","river","privy","betel",
    "frisk","bongo","begun","azure","weave","genie","sound","glove","braid","scope",
    "wryly","rover","assay","ocean","bloom","irate","later","woken","silky","wreck",
    "dwelt","slate","smack","solid","amaze","hazel","wrist","jolly","globe","flint",
    "rouse","civil","vista","relax","cover","alive","beech","jetty","bliss","vocal",
    "often","dolly","eight","joker","since","event","ensue","shunt","diver","poser",
    "worst","sweep","alley","creed","anime","leafy","bosom","dunce","stare","pudgy",
    "waive","choir","stood","spoke","outgo","delay","bilge","ideal","clasp","seize",
    "hotly","laugh","sieve","block","meant","grape","noose","hardy","shied","drawl",
    "daisy","putty","strut","burnt","tulip","crick","idyll","vixen","furor","geeky",
    "cough","naive","shoal","stork","bathe","aunty","check","prime","brass","outer",
    "furry","razor","elect","evict","imply","demur","quota","haven","cavil","swear",
    "crump","dough","gavel","wagon","salon","nudge","harem","pitch","sworn","pupil",
    "excel","stony","cabin","unzip","queen","trout","polyp","earth","storm","until",
    "taper","enter","child","adopt","minor","fatty","husky","brave","filet","slime",
    "glint","tread","steal","regal","guest","every","murky","share","spore","hoist",
    "buxom","inner","otter","dimly","level","sumac","donut","stilt","arena","sheet",
    "scrub","fancy","slimy","pearl","silly","porch","dingo","sepia","amble","shady",
    "bread","friar","reign","dairy","quill","cross","brood","tuber","shear","posit",
    "blank","villa","shank","piggy","freak","which","among","fecal","shell","would",
    "algae","large","rabbi","agony","amuse","bushy","copse","swoon","knife","pouch",
    "ascot","plane","crown","urban","snide","relay","abide","viola","rajah","straw",
    "dilly","crash","amass","third","trick","tutor","woody","blurb","grief","disco",
    "where","sassy","beach","sauna","comic","clued","creep","caste","graze","snuff",
    "frock","gonad","drunk","prong","lurid","steel","halve","buyer","vinyl","utile",
    "smell","adage","worry","tasty","local","trade","finch","ashen","modal","gaunt",
    "clove","enact","adorn","roast","speck","sheik","missy","grunt","snoop","party",
    "touch","mafia","emcee","array","south","vapid","jelly","skulk","angst","tubal",
    "lower","crest","sweat","cyber","adore","tardy","swami","notch","groom","roach",
    "hitch","young","align","ready","frond","strap","puree","realm","venue","swarm",
    "offer","seven","dryer","diary","dryly","drank","acrid","heady","theta","junto",
    "pixie","quoth","bonus","shalt","penne","amend","datum","build","piano","shelf",
    "lodge","suing","reuse","coral","ramen","worth","psalm","infer","overt","mayor",
    "ovoid","glide","usage","poise","randy","chuck","prank","fishy","tooth","ether",
    "drove","idler","swath","stint","while","begat","apply","slang","tarot","radar",
    "credo","aware","canon","shift","timer","bylaw","serum","three","steak","iliac",
    "shirk","blunt","puppy","penal","joist","bunny","shape","beget","wheel","adept",
    "stunt","stole","topaz","chore","fluke","afoot","bloat","bully","dense","caper",
    "sneer","boxer","jumbo","lunge","space","avail","short","slurp","loyal","flirt",
    "pizza","conch","tempo","droop","plate","bible","plunk","afoul","savoy","steep",
    "agile","stake","dwell","knave","beard","arose","motif","smash","broil","glare",
    "shove","baggy","mammy","swamp","along","rugby","wager","quack","squat","snaky",
    "debit","mange","skate","ninth","joust","tramp","spurn","medal","micro","rebel",
    "flank","learn","nadir","maple","comfy","remit","gruff","ester","least","mogul",
    "fetch","cause","oaken","aglow","meaty","gaffe","shyly","racer","prowl","thief",
    "stern","poesy","rocky","tweet","waist","spire","grope","havoc","patsy","truly",
    "forty","deity","uncle","swish","giver","preen","bevel","lemur","draft","slope",
    "annoy","lingo","bleak","ditty","curly","cedar","dirge","grown","horde","drool",
    "shuck","crypt","cumin","stock","gravy","locus","wider","breed","quite","chafe",
    "cache","blimp","deign","fiend","logic","cheap","elide","rigid","false","renal",
    "pence","rowdy","shoot","blaze","envoy","posse","brief","never","abort","mouse",
    "mucky","sulky","fiery","media","alike","quick","fixer","cubic","torus","stove",
    "spray","essay","fjord","spend","guild","aback","motor","alone","hatch","hyper"
]

# ANSI color codes
GREEN  = "\033[92m"
YELLOW = "\033[93m"
GRAY   = "\033[90m"
RESET  = "\033[0m"
BOLD   = "\033[1m"
CYAN   = "\033[96m"
RED    = "\033[91m"

MAX_GUESSES = 6
WORD_LENGTH = 5


def clear_line():
    print()


def print_banner():
    print(BOLD + CYAN)
    print("  ██╗    ██╗ ██████╗ ██████╗ ██████╗ ██╗     ███████╗")
    print("  ██║    ██║██╔═══██╗██╔══██╗██╔══██╗██║     ██╔════╝")
    print("  ██║ █╗ ██║██║   ██║██████╔╝██║  ██║██║     █████╗  ")
    print("  ██║███╗██║██║   ██║██╔══██╗██║  ██║██║     ██╔══╝  ")
    print("  ╚███╔███╔╝╚██████╔╝██║  ██║██████╔╝███████╗███████╗")
    print("   ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝ ╚══════╝╚══════╝")
    print(RESET)
    print(f"  Guess the {WORD_LENGTH}-letter word in {MAX_GUESSES} tries!\n")


def print_rules():
    print("  " + BOLD + "How colors work:" + RESET)
    print(f"  {GREEN}█ GREEN {RESET}= Correct letter, correct position")
    print(f"  {YELLOW}█ YELLOW{RESET} = Correct letter, wrong position")
    print(f"  {GRAY}█ GRAY  {RESET} = Letter not in the word")
    print()


def color_guess(guess, target):
    """Returns a colored string showing the result of a guess."""
    result = []
    target_chars = list(target)
    guess_chars = list(guess)
    colors = [''] * WORD_LENGTH

    # First pass: mark greens
    for i in range(WORD_LENGTH):
        if guess_chars[i] == target_chars[i]:
            colors[i] = 'green'
            target_chars[i] = None  # Mark as used

    # Second pass: mark yellows
    for i in range(WORD_LENGTH):
        if colors[i] == 'green':
            continue
        if guess_chars[i] in target_chars:
            colors[i] = 'yellow'
            target_chars[target_chars.index(guess_chars[i])] = None

    # Build colored output
    for i in range(WORD_LENGTH):
        letter = guess_chars[i].upper()
        if colors[i] == 'green':
            result.append(f"{GREEN}{BOLD}[{letter}]{RESET}")
        elif colors[i] == 'yellow':
            result.append(f"{YELLOW}{BOLD}[{letter}]{RESET}")
        else:
            result.append(f"{GRAY}[{letter}]{RESET}")

    return '  ' + ' '.join(result)


def update_keyboard(keyboard, guess, target):
    """Track which letters have been used and their status."""
    target_chars = list(target)
    temp_target = list(target)

    # First pass: greens
    for i in range(WORD_LENGTH):
        if guess[i] == temp_target[i]:
            keyboard[guess[i]] = 'green'
            temp_target[i] = None

    # Second pass: yellows
    for i in range(WORD_LENGTH):
        if guess[i] == target[i]:
            continue
        if guess[i] in temp_target:
            if keyboard.get(guess[i]) != 'green':
                keyboard[guess[i]] = 'yellow'
            temp_target[temp_target.index(guess[i])] = None
        else:
            if keyboard.get(guess[i]) not in ('green', 'yellow'):
                keyboard[guess[i]] = 'gray'


def print_keyboard(keyboard):
    rows = ['qwertyuiop', 'asdfghjkl', 'zxcvbnm']
    print()
    for row in rows:
        print('  ', end='')
        for letter in row:
            status = keyboard.get(letter)
            if status == 'green':
                print(f"{GREEN}{BOLD}{letter.upper()}{RESET}", end=' ')
            elif status == 'yellow':
                print(f"{YELLOW}{BOLD}{letter.upper()}{RESET}", end=' ')
            elif status == 'gray':
                print(f"{GRAY}{letter.upper()}{RESET}", end=' ')
            else:
                print(letter.upper(), end=' ')
        print()
    print()


def get_guess(attempt, valid_words):
    while True:
        try:
            guess = input(f"  Guess {attempt}/{MAX_GUESSES}: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n\n  Thanks for playing! Goodbye!")
            exit()

        if len(guess) != WORD_LENGTH:
            print(f"  {RED}Please enter a {WORD_LENGTH}-letter word.{RESET}")
        elif not guess.isalpha():
            print(f"  {RED}Only letters allowed.{RESET}")
        elif guess not in valid_words:
            print(f"  {RED}Not in word list. Try again.{RESET}")
        else:
            return guess


def play_game():
    target = random.choice(WORD_LIST)
    keyboard = {}
    guesses = []

    print_banner()
    print_rules()

    for attempt in range(1, MAX_GUESSES + 1):
        # Print previous guesses
        for g in guesses:
            print(color_guess(g, target))

        # Empty rows for remaining guesses
        empty_rows = MAX_GUESSES - len(guesses)
        for _ in range(empty_rows):
            print(f"  {GRAY}[ ] [ ] [ ] [ ] [ ]{RESET}")

        print_keyboard(keyboard)

        guess = get_guess(attempt, WORD_LIST)
        guesses.append(guess)
        update_keyboard(keyboard, guess, target)

        # Clear screen (reprint everything)
        print("\n" * 2)

        if guess == target:
            for g in guesses:
                print(color_guess(g, target))
            print_keyboard(keyboard)
            messages = [
                "Genius! 🎉", "Magnificent! 🌟", "Impressive! 💪",
                "Splendid! 😄", "Great! 👏", "Phew! 😅"
            ]
            print(f"\n  {GREEN}{BOLD}{messages[attempt - 1]}{RESET}")
            print(f"  You got it in {attempt} {'guess' if attempt == 1 else 'guesses'}!\n")
            return True

    # Game over
    for g in guesses:
        print(color_guess(g, target))
    print_keyboard(keyboard)
    print(f"\n  {RED}{BOLD}Game over!{RESET}")
    print(f"  The word was: {BOLD}{target.upper()}{RESET}\n")
    return False


def main():
    while True:
        play_game()
        try:
            again = input("  Play again? (y/n): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n  Thanks for playing!")
            break
        if again != 'y':
            print(f"\n  {CYAN}Thanks for playing Wordle! Goodbye!{RESET}\n")
            break
        print("\n" * 3)


if __name__ == "__main__":
    main()