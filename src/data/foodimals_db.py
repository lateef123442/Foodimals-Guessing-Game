from src.models.foodimal import Foodimal, Difficulty, Rarity


def get_all_foodimals() -> list[Foodimal]:
    return [
        Foodimal(
            id=1, name="Tacodile", food_part="Taco", animal_part="Crocodile",
            description="A crunchy croc with a shell made of corn tortilla!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["It's a Mexican food item", "Think of a reptile with a hard shell", "Snappy and spicy!"],
            fun_fact="Tacodiles can eat 50 tacos in one sitting!",
            image_file="tacodile.gif"
        ),
        Foodimal(
            id=2, name="Flamango", food_part="Mango", animal_part="Flamingo",
            description="A tropical bird bursting with fruity flavor!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["It's a tropical fruit", "A pink bird that stands on one leg", "Sweet and pink!"],
            fun_fact="Flamangos get their color from eating too many mangos!",
            image_file="flamango.gif"
        ),
        Foodimal(
            id=3, name="Shrimpanzee", food_part="Shrimp", animal_part="Chimpanzee",
            description="A seafood-loving primate that swings through coral reefs!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A popular seafood", "An intelligent primate", "Goes great with cocktail sauce!"],
            fun_fact="Shrimpanzees are the only primates that can breathe underwater!",
            image_file="shrimpanzee.gif"
        ),
        Foodimal(
            id=4, name="Susheep", food_part="Sushi", animal_part="Sheep",
            description="A fluffy farm animal wrapped in seaweed wool!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["Japanese rice and fish dish", "A woolly farm animal", "Baa-autiful and delicious!"],
            fun_fact="Susheep produce wasabi instead of regular milk!",
            image_file="susheep.gif"
        ),
        Foodimal(
            id=5, name="Cucumbird", food_part="Cucumber", animal_part="Bird",
            description="A cool vegetable that tweets and flies!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A green crunchy vegetable", "A creature with feathers", "Cool as a... this veggie!"],
            fun_fact="Cucumbirds build their nests from pickle jars!",
            image_file="cucumbird.gif"
        ),
        Foodimal(
            id=6, name="Mosquitoast", food_part="Toast", animal_part="Mosquito",
            description="A buzzing breakfast that's always butter than expected!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["Breakfast bread item", "A tiny buzzing insect", "It might bite... into your jam!"],
            fun_fact="Mosquitoasts only drink maple syrup instead of blood!",
            image_file="mosquitotoast.gif"
        ),
        Foodimal(
            id=7, name="Cheesespider", food_part="Cheese", animal_part="Spider",
            description="An eight-legged dairy creature spinning webs of fondue!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["A dairy product from milk", "Eight-legged arachnid", "Its web is stretchy and melty!"],
            fun_fact="Cheesespiders spin webs that taste like mozzarella!",
            image_file="cheesespider.gif"
        ),
        Foodimal(
            id=8, name="Banana Ostrich", food_part="Banana", animal_part="Ostrich",
            description="A tall yellow bird that can't fly but peels really fast!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A yellow curved fruit", "The world's largest bird", "This bird is a-peeling!"],
            fun_fact="Banana Ostriches bury their peels in the sand!",
            image_file="banana_ostrich.gif"
        ),
        Foodimal(
            id=9, name="Apple Python", food_part="Apple", animal_part="Python",
            description="A slithering serpent with a core of sweetness!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A red fruit, keeps doctors away", "A large constrictor snake", "Also a programming language!"],
            fun_fact="Apple Pythons shed their skin into apple peels!",
            image_file="apple_python.gif"
        ),
        Foodimal(
            id=10, name="Pizzafly", food_part="Pizza", animal_part="Butterfly",
            description="A beautiful winged creature with cheese-covered wings!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["Italian flat bread with toppings", "A colorful insect with wings", "Delivers itself!"],
            fun_fact="Pizzaflies come in 8 different slice patterns!"
        ),
        Foodimal(
            id=11, name="Burritoad", food_part="Burrito", animal_part="Toad",
            description="A hopping Mexican wrap that ribbits with flavor!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A wrapped Mexican dish", "A warty amphibian", "Hops into your mouth!"],
            fun_fact="Burritoads can hold 10x their body weight in beans!"
        ),
        Foodimal(
            id=12, name="Steakosaurus", food_part="Steak", animal_part="Stegosaurus",
            description="A prehistoric meat monster with plates of deliciousness!",
            difficulty=Difficulty.HARD, rarity=Rarity.EPIC,
            hints=["A juicy cut of beef", "A dinosaur with back plates", "Medium rare and medium scary!"],
            fun_fact="Steakosaurus bones are actually rib bones!"
        ),
        Foodimal(
            id=13, name="Lobsterlion", food_part="Lobster", animal_part="Lion",
            description="The king of the seafood jungle with mighty claws!",
            difficulty=Difficulty.LEGENDARY, rarity=Rarity.LEGENDARY,
            hints=["An expensive red shellfish", "King of the jungle", "Roars and pinches!"],
            fun_fact="Lobsterlions rule the underwater savanna!",
            unlock_cost=500
        ),
        Foodimal(
            id=14, name="Wafflebee", food_part="Waffle", animal_part="Bee",
            description="A buzzing breakfast that produces syrup instead of honey!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A grid-patterned breakfast item", "A yellow and black insect", "Sweet and buzzy!"],
            fun_fact="Wafflebees live in hives shaped like waffle irons!"
        ),
        Foodimal(
            id=15, name="Carrotbou", food_part="Carrot", animal_part="Caribou",
            description="A majestic orange deer that migrates to vegetable gardens!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["An orange root vegetable", "A large Arctic deer", "Rudolph's veggie cousin!"],
            fun_fact="Carrotbous have antlers made of carrot tops!"
        ),
        Foodimal(
            id=16, name="Hamsterham", food_part="Ham", animal_part="Hamster",
            description="A tiny rodent made entirely of spiral-cut meat!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A pork product often glazed", "A small rodent pet", "Runs on a honey wheel!"],
            fun_fact="Hamsterhams store honey glaze in their cheeks!"
        ),
        Foodimal(
            id=17, name="Pandapaya", food_part="Papaya", animal_part="Panda",
            description="A tropical bear that only eats bamboo-flavored fruit!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A tropical orange fruit", "A black and white bear", "Endangered and delicious!"],
            fun_fact="Pandapayas are bright orange with black spots!"
        ),
        Foodimal(
            id=18, name="Donutphin", food_part="Donut", animal_part="Dolphin",
            description="A playful marine mammal with a hole in its middle!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A round pastry with a hole", "A smart ocean mammal", "Does tricks for sprinkles!"],
            fun_fact="Donutphins communicate through sugar whistles!"
        ),
        Foodimal(
            id=19, name="Octopasta", food_part="Pasta", animal_part="Octopus",
            description="An eight-armed Italian sea creature made of noodles!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["Italian noodle dish", "Eight-armed sea creature", "Al dente tentacles!"],
            fun_fact="Octopastas squirt marinara sauce when scared!"
        ),
        Foodimal(
            id=20, name="Pigeloaf", food_part="Meatloaf", animal_part="Pig",
            description="A baked pork creation that oinks with savory goodness!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A baked meat dish", "A farm animal that oinks", "Pre-cooked bacon!"],
            fun_fact="Pigeloaves are born fully seasoned!"
        ),
        Foodimal(
            id=21, name="Porcupineapple", food_part="Pineapple", animal_part="Porcupine",
            description="A spiky tropical creature with sweet defensive quills!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A spiky tropical fruit", "A quilled rodent", "Tastes better than it looks!"],
            fun_fact="Porcupineapples shoot juice when threatened!"
        ),
        Foodimal(
            id=22, name="Jellyfishwich", food_part="Sandwich", animal_part="Jellyfish",
            description="A floating lunch that stings with flavor!",
            difficulty=Difficulty.LEGENDARY, rarity=Rarity.EPIC,
            hints=["Bread with fillings", "A translucent ocean creature", "PB&J of the sea!"],
            fun_fact="Jellyfishwiches are 95% peanut butter!",
            unlock_cost=300
        ),
        Foodimal(
            id=23, name="Rhinoroll", food_part="Cinnamon Roll", animal_part="Rhinoceros",
            description="A thick-skinned pastry with a horn of icing!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["A spiral sweet pastry", "A horned African mammal", "Charges at breakfast!"],
            fun_fact="Rhinorolls use their horns to spread extra frosting!"
        ),
        Foodimal(
            id=24, name="Frogurt", food_part="Yogurt", animal_part="Frog",
            description="A leaping dairy amphibian that's cultured and smooth!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A creamy dairy product", "A hopping amphibian", "Jumps into your spoon!"],
            fun_fact="Frogurts come in 50 different flavors!"
        ),
        Foodimal(
            id=25, name="Cocodrillo", food_part="Coconut", animal_part="Armadillo",
            description="A hard-shelled tropical roller filled with sweet water!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["A hard tropical nut", "An armored mammal", "Rolls on the beach!"],
            fun_fact="Cocodrillos curl into perfect coconut balls!"
        ),
        Foodimal(
            id=26, name="Salmonkey", food_part="Salmon", animal_part="Monkey",
            description="A river-swimming primate that catches itself!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A pink swimming fish", "A tree-swinging primate", "Goes bananas for waterfalls!"],
            fun_fact="Salmonkeys migrate upstream to breed!"
        ),
        Foodimal(
            id=27, name="Chickenpea", food_part="Chickpea", animal_part="Chicken",
            description="A farm bird that lays hummus instead of eggs!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A legume used in hummus", "A common farm bird", "Bawks and rolls!"],
            fun_fact="Chickenpeas were first domesticated in the Middle East!"
        ),
        Foodimal(
            id=28, name="Hippotatomus", food_part="Potato", animal_part="Hippopotamus",
            description="A massive starchy river beast that loves mud and butter!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["A starchy root vegetable", "A large river mammal", "Heavy and brown!"],
            fun_fact="Hippotatomuses can hold their breath for 30 minutes while boiling!"
        ),
        Foodimal(
            id=29, name="Kangaroni", food_part="Macaroni", animal_part="Kangaroo",
            description="A hopping pasta pouch that carries cheese in its pocket!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A curved pasta shape", "An Australian hopping mammal", "Has a cheesy pouch!"],
            fun_fact="Baby Kangaronis are called joeys and are made of cheese!"
        ),
        Foodimal(
            id=30, name="Bearger", food_part="Burger", animal_part="Bear",
            description="A massive carnivore sandwich that hibernates with pickles!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A classic American sandwich", "A large forest mammal", "Five Guys' mascot!"],
            fun_fact="Beargers gain 400 pounds before winter!"
        ),
        Foodimal(
            id=31, name="Turkeyducken", food_part="Turducken", animal_part="Turkey",
            description="A triple-stuffed bird phenomenon of culinary madness!",
            difficulty=Difficulty.LEGENDARY, rarity=Rarity.LEGENDARY,
            hints=["A stuffed bird inside a bird inside a bird", "A Thanksgiving main dish", "Inception of poultry!"],
            fun_fact="Turkeyducken contains infinite layers if you look close enough!",
            unlock_cost=750
        ),
        Foodimal(
            id=32, name="Catfish", food_part="Catfish", animal_part="Cat",
            description="A whisker-faced feline that swims and purrs underwater!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["Already sounds like a real animal!", "Has whiskers and swims", "Meows and bubbles!"],
            fun_fact="Catfish is so obvious it's actually rare to guess!"
        ),
        Foodimal(
            id=33, name="Lemoncello", food_part="Lemon", animal_part="Armadillo",
            description="A citrus-armored creature that rolls into a sour ball!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["A sour yellow citrus", "An armored mammal from Americas", "Italian liqueur inspiration!"],
            fun_fact="Lemoncello juice is used to make traditional limoncello!"
        ),
        Foodimal(
            id=34, name="Pretzelope", food_part="Pretzel", animal_part="Antelope",
            description="A twisted salty runner that gallops across salt flats!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A twisted salty snack", "A fast African mammal", "German + Safari!"],
            fun_fact="Pretzelope horns are perfectly twisted like their body!"
        ),
        Foodimal(
            id=35, name="Eelephant", food_part="Eel", animal_part="Elephant",
            description="A shocking giant with a trunk that produces electricity!",
            difficulty=Difficulty.HARD, rarity=Rarity.EPIC,
            hints=["A slippery electric fish", "The largest land mammal", "Never forgets to shock!"],
            fun_fact="Eelephants can power a small village!",
            unlock_cost=400
        ),
        Foodimal(
            id=36, name="Porkcupine", food_part="Pork", animal_part="Porcupine",
            description="A meaty spiky creature perfect for BBQ enthusiasts!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["Meat from a pig", "A quilled rodent", "Pre-skewered meat!"],
            fun_fact="Porkcupine quills are actually toothpicks!"
        ),
        Foodimal(
            id=37, name="Moosestache", food_part="Mustache Pasta", animal_part="Moose",
            description="A majestic antlered pasta with an impressive facial feature!",
            difficulty=Difficulty.LEGENDARY, rarity=Rarity.LEGENDARY,
            hints=["Italian facial hair shaped noodle", "A large antlered deer", "Fancy and tasty!"],
            fun_fact="Moosestaches grow new antler pasta every season!",
            unlock_cost=600
        ),
        Foodimal(
            id=38, name="Crableberry", food_part="Cranberry", animal_part="Crab",
            description="A sideways-walking berry that pinches and pops!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A red Thanksgiving berry", "A sideways-walking crustacean", "Tart and snippy!"],
            fun_fact="Crableberries live in bog-beach hybrid environments!"
        ),
        Foodimal(
            id=39, name="Pelicandy", food_part="Candy", animal_part="Pelican",
            description="A big-beaked bird that stores sweets in its pouch!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["Sweet treats in general", "A bird with a large beak pouch", "A flying candy store!"],
            fun_fact="Pelicandy pouches can hold 100 pieces of candy!"
        ),
        Foodimal(
            id=40, name="Beavernut", food_part="Peanut", animal_part="Beaver",
            description="A dam-building rodent made of legumes!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A popular legume snack", "A dam-building rodent", "Allergies beware!"],
            fun_fact="Beavernuts build their dams from peanut brittle!"
        ),
        Foodimal(
            id=41, name="Grapephant", food_part="Grape", animal_part="Elephant",
            description="A massive purple pachyderm that never forgets to ferment!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A small purple fruit", "The largest land mammal", "Makes wine when it walks!"],
            fun_fact="Grapephants stomp their feet to make grape juice!"
        ),
        Foodimal(
            id=42, name="Scorpion Pepper", food_part="Ghost Pepper", animal_part="Scorpion",
            description="The most dangerous foodimal - burns and stings!",
            difficulty=Difficulty.LEGENDARY, rarity=Rarity.LEGENDARY,
            hints=["The world's hottest pepper", "A stinging arachnid", "Handle with extreme caution!"],
            fun_fact="Scorpion Peppers are banned in 12 countries!",
            unlock_cost=1000
        ),
        Foodimal(
            id=43, name="Turtlecake", food_part="Turtle Cake", animal_part="Turtle",
            description="A slow-moving chocolate caramel reptile dessert!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A chocolate pecan dessert", "A shelled reptile", "Slow and sweet!"],
            fun_fact="Turtlecakes live for 150 delicious years!"
        ),
        Foodimal(
            id=44, name="Llamargarita", food_part="Margarita", animal_part="Llama",
            description="A spitting South American cocktail creature!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["A lime cocktail drink", "A Peruvian pack animal", "Party animal!"],
            fun_fact="Llamargaritas spit tequila when annoyed!"
        ),
        Foodimal(
            id=45, name="Owlive", food_part="Olive", animal_part="Owl",
            description="A wise nocturnal bird stuffed with pimento!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A Mediterranean fruit", "A wise nocturnal bird", "Who? Who? Oil!"],
            fun_fact="Owlives can rotate their heads 360 degrees to look at olives!"
        ),
        Foodimal(
            id=46, name="Snailad", food_part="Salad", animal_part="Snail",
            description="A slow-moving healthy meal that eats itself!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A healthy vegetable dish", "A slow shell creature", "Self-consuming!"],
            fun_fact="Snailads take 3 hours to finish eating themselves!"
        ),
        Foodimal(
            id=47, name="Crocoffee", food_part="Coffee", animal_part="Crocodile",
            description="A caffeinated reptile that never sleeps!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["A morning caffeine drink", "A large reptile", "Dangerously awake!"],
            fun_fact="Crocoffees haven't slept since the Jurassic period!"
        ),
        Foodimal(
            id=48, name="Butterflycake", food_part="Butterfly Cake", animal_part="Butterfly",
            description="A beautiful winged dessert that floats on frosting!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A winged dessert type", "A colorful winged insect", "Light and sweet!"],
            fun_fact="Butterflycakes undergo metamorphosis from muffins!"
        ),
        Foodimal(
            id=49, name="Gorillard", food_part="Mustard", animal_part="Gorilla",
            description="A powerful primate covered in yellow condiment!",
            difficulty=Difficulty.HARD, rarity=Rarity.EPIC,
            hints=["A yellow hot dog condiment", "The largest primate", "Strong and tangy!"],
            fun_fact="Gorillards beat their chests to distribute mustard!",
            unlock_cost=350
        ),
        Foodimal(
            id=50, name="Zebraberry", food_part="Blackberry", animal_part="Zebra",
            description="A striped African berry that runs in delicious herds!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A dark purple berry", "A striped African horse", "Berry fast!"],
            fun_fact="Zebraberries travel in groups called jams!"
        ),
        Foodimal(
            id=51, name="Penguini", food_part="Panini", animal_part="Penguin",
            description="A tuxedo-wearing pressed sandwich from Antarctica!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["An Italian pressed sandwich", "A flightless Antarctic bird", "Fancy and flat!"],
            fun_fact="Penguinis slide on their bellies to deliver themselves!"
        ),
        Foodimal(
            id=52, name="Wolffle", food_part="Waffle", animal_part="Wolf",
            description="A howling breakfast predator that hunts syrup bottles!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A grid-patterned breakfast", "A wild canine", "Howls at the butter moon!"],
            fun_fact="Wolffles travel in packs called 'brunch clubs'!"
        ),
        Foodimal(
            id=53, name="Clampagne", food_part="Champagne", animal_part="Clam",
            description="A bubbly shellfish that celebrates special occasions!",
            difficulty=Difficulty.LEGENDARY, rarity=Rarity.LEGENDARY,
            hints=["A sparkling French wine", "A two-shelled mollusk", "Pop goes the shell!"],
            fun_fact="Clampagnes only open at midnight on New Year's Eve!",
            unlock_cost=800
        ),
        Foodimal(
            id=54, name="Spaghettigar", food_part="Spaghetti", animal_part="Tiger",
            description="A fierce striped feline made entirely of noodles!",
            difficulty=Difficulty.HARD, rarity=Rarity.EPIC,
            hints=["Long Italian pasta", "A striped big cat", "Earns its stripes!"],
            fun_fact="Spaghettigars have perfectly al dente stripes!",
            unlock_cost=400
        ),
        Foodimal(
            id=55, name="Beagle Bagel", food_part="Bagel", animal_part="Beagle",
            description="A ring-shaped hound that fetches cream cheese!",
            difficulty=Difficulty.EASY, rarity=Rarity.COMMON,
            hints=["A round bread with a hole", "A small hunting dog", "Everything breed!"],
            fun_fact="Beagle Bagels bark in New York accents!"
        ),
        Foodimal(
            id=56, name="Racoondiment", food_part="Condiment", animal_part="Raccoon",
            description="A masked creature that collects sauces from trash cans!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["Sauces like ketchup/mustard", "A masked night creature", "Trash panda of flavor!"],
            fun_fact="Racoondiments can identify 500 different sauces!"
        ),
        Foodimal(
            id=57, name="Sealhorse", food_part="Sea Salt", animal_part="Seahorse",
            description="A tiny crystal marine creature that adds flavor to oceans!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["An ocean mineral", "A tiny horse-shaped fish", "Worth its salt!"],
            fun_fact="Sealhorses are responsible for the ocean's saltiness!"
        ),
        Foodimal(
            id=58, name="Platypus Platter", food_part="Platter", animal_part="Platypus",
            description="The most confusing foodimal - is it a dish? Is it an animal?",
            difficulty=Difficulty.LEGENDARY, rarity=Rarity.EPIC,
            hints=["A large serving dish", "Australia's weirdest mammal", "Nobody knows what it is!"],
            fun_fact="Scientists still argue if it's food or animal!",
            unlock_cost=500
        ),
        Foodimal(
            id=59, name="Muffaloat", food_part="Muffin", animal_part="Buffalo",
            description="A massive fluffy bison that roams the breakfast plains!",
            difficulty=Difficulty.MEDIUM, rarity=Rarity.UNCOMMON,
            hints=["A breakfast pastry", "A large wild bovine", "Where the blueberry roam!"],
            fun_fact="Muffaloats once numbered in the millions before over-eating!"
        ),
        Foodimal(
            id=60, name="Currypillar", food_part="Curry", animal_part="Caterpillar",
            description="A spicy larva that transforms into a naan butterfly!",
            difficulty=Difficulty.HARD, rarity=Rarity.RARE,
            hints=["An Indian spiced dish", "A butterfly larva", "Very hungry and spicy!"],
            fun_fact="Currypillars eat their weight in rice daily!"
        ),
    ]


def get_foodimals_by_difficulty(difficulty: Difficulty) -> list[Foodimal]:
    return [f for f in get_all_foodimals() if f.difficulty == difficulty]


def get_foodimals_by_rarity(rarity: Rarity) -> list[Foodimal]:
    return [f for f in get_all_foodimals() if f.rarity == rarity]


def get_foodimal_by_id(foodimal_id: int) -> Foodimal | None:
    for f in get_all_foodimals():
        if f.id == foodimal_id:
            return f
    return None


def get_foodimal_by_name(name: str) -> Foodimal | None:
    for f in get_all_foodimals():
        if f.name.lower() == name.lower():
            return f
    return None


def get_random_foodimal(difficulty: Difficulty | None = None, exclude_ids: list[int] | None = None) -> Foodimal:
    import random
    
    foodimals = get_all_foodimals()
    
    if difficulty:
        foodimals = [f for f in foodimals if f.difficulty == difficulty]
    
    if exclude_ids:
        foodimals = [f for f in foodimals if f.id not in exclude_ids]
    
    if not foodimals:
        foodimals = get_all_foodimals()
    
    return random.choice(foodimals)
