import re, unicodedata
RULES = {'characters': {'!': 'exclamationmark', '"': 'quote.opening', '#': 'number.sign', '$': 'dollarsign', '%': 'percent', '&': 'ampersand', '(': 'parentheses', ')': 'parentheses', '*': 'asterisk', '+': 'plus', '-': 'minus', '/': 'slash', '<': 'lessthan', '=': 'equal', '>': 'greaterthan', '?': 'questionmark', '@': 'at', '[': 'brackets', ']': 'brackets', '^': 'chevron.up', '{': 'curlybraces', '|': 'line.vertical', '}': 'curlybraces', '¡': 'exclamationmark', '¢': 'centsign', '£': 'sterlingsign', '¥': 'yensign', '±': 'plusminus', '¶': 'paragraphsign', '¿': 'questionmark', '×': 'multiply', '÷': 'divide', 'ƒ': 'florinsign', 'π': 'pi', '฿': 'bahtsign', '“': 'quote.opening', '”': 'quote.closing', '…': 'ellipsis', '₡': 'coloncurrencysign', '₢': 'cruzeirosign', '₣': 'francsign', '₤': 'lirasign', '₥': 'millsign', '₦': 'nairasign', '₧': 'pesetasign', '₨': 'rupeesign', '₩': 'wonsign', '₪': 'shekelsign', '₫': 'dongsign', '€': 'eurosign', '₭': 'kipsign', '₮': 'tugriksign', '₱': 'pesosign', '₲': 'guaranisign', '₳': 'australsign', '₴': 'hryvniasign', '₵': 'cedisign', '₸': 'tengesign', '₹': 'indianrupeesign', '₺': 'turkishlirasign', '₼': 'manatsign', '₽': 'rublesign', '₾': 'larisign', '₿': 'bitcoinsign', '№': 'numero.sign', '←': 'arrow.left', '↑': 'arrow.up', '→': 'arrow.right', '↓': 'arrow.down', '↩': 'return', '⇤': 'arrow.left.to.line', '⇥': 'arrow.right.to.line', '⇧': 'shift', '⇪': 'capslock', '∑': 'sum', '−': 'minus', '√': 'squareroot', '∞': 'infinity', '≈': 'approximatelyequal', '≠': 'notequal', '≤': 'lessthanorequalto', '≥': 'greaterthanorequalto', '⌃': 'control', '⌘': 'command', '⌥': 'option', '⌦': 'delete.forward', '⌫': 'delete.backward', '⎋': 'escape', '⏏': 'eject'}, 'preferred': {'account': 'person.crop.circle', 'add': 'plus', 'add plus': 'plus', 'admin': 'person.2.badge.gearshape', 'administrator': 'person.2.badge.gearshape', 'alert': 'bell', 'apple': 'apple.logo', 'archive': 'archivebox', 'attach': 'paperclip', 'audio': 'waveform', 'back': 'chevron.backward', 'bacteria': 'bacterium', 'bank': 'building.classical.columns', 'battery': 'battery.100percent', 'beer': 'beer.mug', 'bookmark': 'bookmark', 'brightness': 'sun.max', 'c number sign': 'chevron.left.forwardslash.chevron.right', 'c plus plus': 'chevron.left.forwardslash.chevron.right', 'cancel': 'xmark', 'cash': 'banknote', 'cast': 'airplay.video', 'caution': 'exclamationmark.triangle', 'caution sign': 'exclamationmark.triangle', 'cellular': 'cellularbars', 'close': 'xmark', 'code': 'chevron.left.forwardslash.chevron.right', 'coding': 'chevron.left.forwardslash.chevron.right', 'collapse': 'arrow.down.right.and.arrow.up.left', 'compose': 'square.and.pencil', 'computer': 'desktopcomputer', 'confirm': 'checkmark', 'console': 'apple.terminal', 'contacts': 'person.2', 'controls': 'slider.horizontal.3', 'copy': 'document.on.document', 'cut': 'scissors', 'danger': 'exclamationmark.triangle', 'dark mode': 'circle.lefthalf.filled', 'dashboard': 'rectangle.split.top.and.bottom.pair', 'delete': 'trash', 'deselect': 'xmark', 'desktop': 'desktopcomputer', 'developer': 'chevron.left.forwardslash.chevron.right', 'disabled': 'nosign', 'dislike': 'hand.thumbsdown', 'doctor': 'stethoscope', 'documents': 'document', 'done': 'checkmark', 'down': 'arrow.down', 'download': 'arrow.down.to.line', 'duplicate': 'plus.square.on.square', 'edit': 'pencil', 'email': 'envelope', 'error': 'exclamationmark.triangle', 'expand': 'arrow.up.left.and.arrow.down.right', 'expired': 'clock.badge.xmark', 'export': 'square.and.arrow.up', 'failure': 'xmark.octagon', 'feedback': 'exclamationmark.bubble', 'file': 'document', 'files': 'document', 'filter': 'line.3.horizontal.decrease', 'find': 'magnifyingglass', 'fire': 'flame', 'fitness': 'dumbbell', 'flashlight': 'flashlight.on.fill', 'flip': 'arrow.trianglehead.left.and.right.righttriangle.left.righttriangle.right', 'font': 'textformat', 'food': 'fork.knife', 'food tracker': 'fork.knife', 'forward': 'arrow.forward', 'fullscreen': 'arrow.up.left.and.arrow.down.right', 'game': 'gamecontroller', 'go back': 'chevron.backward', 'grid view': 'square.grid.2x2', 'group': 'person.2', 'gym': 'dumbbell', 'hashtag': 'number.sign', 'help': 'questionmark.circle', 'help button': 'questionmark.circle', 'help circle': 'questionmark.circle', 'hide password': 'eye.slash', 'history': 'clock.arrow.circlepath', 'hotspot': 'personalhotspot', 'image': 'photo', 'import': 'tray.and.arrow.down', 'intel': 'logo.intel', 'like': 'hand.thumbsup', 'line chart': 'chart.xyaxis.line', 'list': 'list.bullet', 'list view': 'list.bullet', 'loading': 'hourglass', 'login': 'arrow.right.to.line', 'magnifying glass': 'magnifyingglass', 'messages': 'message', 'microphone': 'microphone', 'mobile': 'iphone', 'money': 'banknote', 'more': 'ellipsis', 'more options': 'ellipsis', 'mouse fill': 'mouse.fill', 'move': 'arrow.trianglehead.up.and.down.and.arrow.trianglehead.left.and.right.dashed', 'music': 'music.note', 'mute': 'speaker.slash', 'new': 'square.and.pencil', 'offline': 'wifi.slash', 'paste': 'document.on.clipboard', 'payment': 'creditcard', 'photos': 'photo', 'picture': 'photo', 'pin': 'pin', 'playlist': 'music.note.list', 'preferences': 'gearshape', 'print': 'printer', 'product': 'shippingbox', 'profile': 'person.crop.circle', 'profile picture': 'person.crop.circle', 'programming': 'chevron.left.forwardslash.chevron.right', 'rain': 'cloud.rain', 'record': 'record.fill', 'redo': 'arrow.uturn.forward', 'refresh': 'arrow.clockwise', 'reload': 'arrow.clockwise', 'remind': 'bell', 'reminder': 'bell', 'remove': 'minus', 'remove minus': 'minus', 'rename': 'pencil', 'repeat': 'repeat', 'reply': 'arrow.uturn.backward', 'reply all': 'arrowshape.turn.up.backward.2', 'resize horizontal': 'arrow.trianglehead.left.and.right.dashed', 'resize vertical': 'arrow.trianglehead.up.and.down.dashed', 'restore': 'arrow.counterclockwise', 'save': 'square.and.arrow.down', 'savings': 'piggybank', 'schedule': 'calendar', 'search': 'magnifyingglass', 'select all': 'checkmark.rectangle.stack', 'sell': 'tag', 'send': 'paperplane', 'server': 'server.rack', 'settings': 'gearshape', 'share': 'square.and.arrow.up', 'shop': 'storefront', 'sign in': 'arrow.right.to.line', 'sign up': 'person.badge.plus', 'signin': 'arrow.right.to.line', 'siren': 'light.beacon.max', 'slash': 'line.diagonal', 'sort': 'arrow.up.arrow.down', 'sound': 'speaker.wave.2', 'spinner': 'progress.indicator', 'storage': 'externaldrive', 'store': 'storefront', 'subscription': 'creditcard.arrow.trianglehead.2.clockwise.rotate.90', 'sun': 'sun.max', 'superscript': 'textformat.superscript', 'support': 'lifepreserver', 'sync': 'arrow.2.squarepath', 'sync files': 'arrow.2.squarepath', 'synchronise': 'arrow.2.squarepath', 'synchronize': 'arrow.2.squarepath', 'tax': 'percent', 'taxes': 'percent', 'temperature': 'thermometer.medium', 'terminal': 'apple.terminal', 'text': 'textformat', 'timeout': 'hourglass', 'tools': 'wrench.and.screwdriver', 'undo': 'arrow.uturn.backward', 'unfavorite': 'heart.slash', 'unlock': 'lock.open', 'unmute': 'speaker.wave.2', 'unpin': 'pin.slash', 'update': 'arrow.clockwise', 'upload': 'tray.and.arrow.up', 'user': 'person.crop.circle', 'verified': 'checkmark.seal', 'volume': 'speaker.wave.2', 'warning': 'exclamationmark.triangle', 'watch': 'applewatch', 'weather': 'cloud.sun', 'window': 'interface.window', 'wine': 'wineglass', 'workout': 'dumbbell'}, 'leading': ['archive', 'attach', 'bookmark', 'cancel', 'compose', 'copy', 'cut', 'delete', 'download', 'duplicate', 'edit', 'export', 'filter', 'find', 'import', 'paste', 'pin', 'print', 'redo', 'refresh', 'remind', 'reminder', 'rename', 'reply', 'restore', 'search', 'send', 'share', 'sort', 'undo', 'upload'], 'corrections': {'calandar': 'calendar', 'calender': 'calendar', 'dashbord': 'dashboard', 'fllter': 'filter', 'grdi': 'grid', 'hambuger': 'hamburger', 'notifcations': 'notifications', 'prefrences': 'preferences', 'setings': 'settings'}, 'animalNames': {'fruit bat': 'bat', 'fruit bats': 'bat', 'honey bee': 'bee', 'honey bees': 'bee', 'honeybee': 'bee', 'honeybees': 'bee'}, 'culinary': ['allergen', 'allergens', 'appetizer', 'appetizers', 'apricot', 'asado', 'avocado', 'bacon', 'baguette', 'bake', 'baked', 'bakery', 'baking', 'banana', 'barbecue', 'battered', 'bbq', 'bean', 'beans', 'beef', 'beefburger', 'beefsteak', 'beverage', 'beverages', 'bisque', 'bistro', 'boil', 'boiled', 'boiling', 'bread', 'breaded', 'breakfast', 'broccoli', 'broiled', 'broth', 'brunch', 'burger', 'burgers', 'burrito', 'burritos', 'butcher', 'butchery', 'cafe', 'cafeteria', 'cake', 'cakes', 'calamari', 'calorie', 'calories', 'candy', 'candycane', 'carbonara', 'carrot', 'carrots', 'casserole', 'catering', 'ceviche', 'cheese', 'cheeseburger', 'cheeseburgers', 'cherries', 'chicken finger', 'chicken fingers', 'chicken nugget', 'chicken nuggets', 'chicken wing', 'chicken wings', 'chicken wrap', 'chicken wraps', 'chickenburger', 'chips', 'chipshop', 'chocolate', 'chop', 'chops', 'chowder', 'cinnamonroll', 'cook', 'cookbook', 'cooked', 'cookie', 'cookies', 'cooking', 'cooks', 'corn', 'crab leg', 'crab legs', 'croissant', 'cuisine', 'cupcake', 'curry', 'custard', 'cutlet', 'cutlets', 'dairy', 'deepfried', 'deli', 'delicacies', 'delicacy', 'delicatessen', 'dessert', 'desserts', 'deviled', 'devilled', 'diet', 'dietary', 'dine', 'dining', 'dinner', 'dinners', 'dish', 'dishes', 'donut', 'donuts', 'dumpling', 'dumplings', 'eat', 'eaten', 'eating', 'eats', 'edible', 'egg benedict', 'egg white', 'egg whites', 'eggplant', 'eggs benedict', 'entree', 'entrees', 'fats', 'fillet', 'fillets', 'fish finger', 'fish fingers', 'fish fry', 'fish stick', 'fish sticks', 'fishcake', 'fishcakes', 'food', 'foodanddrinks', 'foodie', 'foods', 'foodstuff', 'fried', 'fries', 'fruit', 'fruits', 'fry', 'frying', 'gourmet', 'grapes', 'gravy', 'grill', 'grilled', 'grilling', 'groceries', 'grocery', 'ham', 'hamburger', 'honey', 'hotdog', 'hotdogs', 'icecream', 'ingredient', 'ingredients', 'kabob', 'kebab', 'lasagna', 'lemon', 'lettuce', 'lobsterroll', 'lobstertail', 'lollipop', 'lunch', 'lunchbox', 'lunches', 'lunchtime', 'maincourse', 'marinade', 'marinated', 'meal', 'mealplan', 'mealprep', 'meals', 'mealtime', 'meat', 'meatball', 'meatballs', 'meatmarket', 'meats', 'menu', 'milk', 'mushroom', 'noodle', 'noodles', 'nutrition', 'nutritious', 'oden', 'omelet', 'omelets', 'omelette', 'omelettes', 'onion', 'paella', 'pancakes', 'pasta', 'pastries', 'pastry', 'patties', 'patty', 'peach', 'peanut', 'pear', 'pepperoni', 'pie', 'pies', 'pineapple', 'pizza', 'platter', 'platters', 'poach', 'poached', 'poaching', 'popcorn', 'popsicle', 'pork', 'poultry', 'prawn cocktail', 'pretzel', 'protein', 'proteins', 'pumpkin', 'quinoa', 'ramen', 'recipe', 'recipes', 'restaurant', 'restaurants', 'rice', 'risotto', 'roast', 'roasted', 'roasting', 'roll', 'rolls', 'rotisserie', 'salad', 'salami', 'sandwich', 'sandwiches', 'sashimi', 'sauce', 'sausage', 'sausages', 'sauteed', 'scramble', 'scrambled', 'scrambling', 'seafood', 'shawarma', 'shellfish', 'shrimp cocktail', 'simmer', 'simmering', 'skewer', 'skewers', 'slaughterhouse', 'smoked', 'snack', 'snacks', 'soup', 'soups', 'spaghetti', 'steak', 'steakhouse', 'steaks', 'steam', 'steamed', 'steaming', 'stew', 'stewed', 'stirfry', 'strawberry', 'supper', 'sushi', 'taco', 'tacos', 'takeaway', 'takeout', 'tart', 'tarts', 'tasty', 'tempura', 'teriyaki', 'toast', 'tomato', 'topping', 'toppings', 'vegan', 'vegetable', 'vegetables', 'vegetarian', 'waffle', 'waffles', 'watermelon', 'yogurt', 'yolk', 'yolks'], 'equivalents': {'accounts': 'account', 'alerts': 'alert', 'application': 'app', 'applications': 'app', 'apps': 'app', 'arrowheads': 'arrowhead', 'articles': 'article', 'bars': 'bar', 'bigger': 'enlarge', 'boxes': 'box', 'bulleted': 'bullet', 'bullets': 'bullet', 'buttons': 'button', 'cards': 'card', 'changing': 'change', 'chats': 'chat', 'choices': 'choice', 'circles': 'circle', 'cleaning': 'clean', 'columns': 'column', 'conceal': 'hide', 'converting': 'convert', 'dashed': 'dash', 'dashes': 'dash', 'decreasing': 'shorter', 'desktops': 'desktop', 'digit': 'number', 'digits': 'number', 'diminishing': 'shorter', 'directories': 'folder', 'directory': 'folder', 'display': 'show', 'dividers': 'divider', 'documents': 'document', 'dots': 'dot', 'dotted': 'dot', 'downs': 'down', 'dragged': 'drag', 'dragging': 'drag', 'edges': 'edge', 'editing': 'edit', 'edits': 'edit', 'eight': '8', 'eleven': '11', 'emergencies': 'emergency', 'entries': 'item', 'entry': 'item', 'equal': 'same', 'expanding': 'expand', 'expenses': 'expense', 'eyes': 'eye', 'favorites': 'favorite', 'favourite': 'favorite', 'favourites': 'favorite', 'files': 'file', 'filtered': 'filter', 'filtering': 'filter', 'filters': 'filter', 'five': '5', 'folders': 'folder', 'four': '4', 'funds': 'cash', 'goals': 'goal', 'grids': 'grid', 'grip': 'handle', 'grips': 'handle', 'groceries': 'grocery', 'groups': 'group', 'handles': 'handle', 'headings': 'heading', 'hiding': 'hide', 'hierarchical': 'nested', 'hierarchy': 'nested', 'holiday': 'vacation', 'holidays': 'vacation', 'hyphen': 'dash', 'hyphens': 'dash', 'ideas': 'idea', 'identical': 'same', 'images': 'image', 'income': 'revenue', 'instructions': 'instruction', 'items': 'item', 'larger': 'enlarge', 'letters': 'letter', 'lines': 'line', 'lists': 'list', 'mask': 'hide', 'menus': 'menu', 'messages': 'message', 'money': 'cash', 'moving': 'move', 'narrowing': 'shorter', 'nesting': 'nested', 'nine': '9', 'notifications': 'notification', 'numbered': 'number', 'numbers': 'number', 'one': '1', 'opening': 'open', 'options': 'option', 'ordering': 'order', 'organized': 'organize', 'pages': 'page', 'pair': '2', 'pane': 'panel', 'panels': 'panel', 'panes': 'panel', 'passcode': 'password', 'passcodes': 'password', 'passwords': 'password', 'paying': 'pay', 'payments': 'payment', 'photo': 'image', 'photos': 'image', 'picture': 'image', 'pictures': 'image', 'pins': 'pin', 'pointing': 'point', 'points': 'point', 'previews': 'preview', 'projects': 'project', 'purchases': 'purchase', 'rearrange': 'reorder', 'rearranged': 'reorder', 'rearranging': 'reorder', 'received': 'receive', 'receives': 'receive', 'receiving': 'receive', 'rectangles': 'rectangle', 'reminders': 'reminder', 'reordering': 'reorder', 'requests': 'request', 'results': 'result', 'reveal': 'show', 'rows': 'row', 'saved': 'save', 'saving': 'savings', 'sections': 'section', 'selected': 'select', 'selecting': 'select', 'separator': 'divider', 'separators': 'divider', 'seven': '7', 'shapes': 'shape', 'shipping': 'ship', 'ships': 'ship', 'shortening': 'shorter', 'showing': 'show', 'single': '1', 'six': '6', 'sold': 'sell', 'sorted': 'sort', 'sorting': 'sort', 'squares': 'square', 'stacked': 'stack', 'stacking': 'stack', 'stacks': 'stack', 'steps': 'step', 'stories': 'article', 'story': 'article', 'stroke': 'line', 'strokes': 'line', 'subfolders': 'folder', 'switched': 'switch', 'switching': 'switch', 'tapering': 'shorter', 'tasks': 'task', 'ten': '10', 'three': '3', 'thumbnails': 'thumbnail', 'tiles': 'tile', 'toggling': 'toggle', 'tracks': 'track', 'twelve': '12', 'two': '2', 'typeface': 'text', 'views': 'view', 'widgets': 'widget', 'windows': 'window', 'words': 'word'}, 'examples': {'32.cpu': ['32 bit chip', 'square chip with pins and the number 32 inside'], '64.cpu': ['64 bit chip', 'square chip with pins and the number 64 inside'], 'acorn': ['start small', 'early stages of a project', 'small beginnings', 'put something aside', 'little savings that grow', 'save up a little at a time', 'plant the seed of an idea', 'oak tree seed', 'set aside for later'], 'alarm': ['set a time alert', 'remind me at a specific time', 'remind me later', 'scheduled reminder', 'notify me at a time'], 'ammunition': ['load a magazine', 'reload a magazine', 'reloading a magazine', 'reload weapon', 'reload ammunition', 'reloading a weapon'], 'app.grid': ['design an app icon', 'home screen design template', 'construction grid for an app icon'], 'app.grid.2x2': ['launch an app', 'switch between apps', 'all applications', 'app picker', 'four app tiles', 'show app grid'], 'app.grid.2x2.and.person.fill': ['manage apps for a family member', 'applications shared with me', 'apps assigned to this user'], 'app.grid.2x2.bottom.dashed': ['reserve space for more apps', 'two empty slots', 'add another row to the home screen'], 'app.grid.2x2.topleading.dashed': ['empty leading slot', 'add an item at the start of a grid'], 'app.grid.2x2.topleading.filled': ['selected leading tile', 'pin an app at the start'], 'app.grid.2x2.topleft.dashed': ['drop an app in the top left', 'missing first tile'], 'app.grid.2x2.topleft.filled': ['choose the top left app', 'highlight the first tile'], 'apple.silicon.cpu': ['apple silicon mac', 'square chip with pins and an apple logo inside'], 'archivebox': ['archive messages', 'store old files', 'put away for later'], 'arrow.2.squarepath': ['file sync', 'file synchronization', 'file synchronisation'], 'arrow.backward': ['previous screen', 'go back one step', 'navigate back'], 'arrow.clockwise': ['refresh page', 'fetch the latest data', 'try again', 'reload page', 'reload data', 'reload browser'], 'arrow.counterclockwise': ['restore previous version', 'reset to defaults', 'reverse last change', 'start again'], 'arrow.down': ['arrow pointing down', 'downward arrow', 'scroll to bottom', 'move lower'], 'arrow.down.document': ['download pdf'], 'arrow.down.line.3.horizontal': ['sort descending', 'newest first', 'order from high to low'], 'arrow.forward': ['next step', 'continue to the next screen', 'forward arrow'], 'arrow.left': ['arrow pointing left', 'left arrow', 'move to the left'], 'arrow.right': ['arrow pointing right', 'right arrow', 'move to the right'], 'arrow.trianglehead.2.clockwise.rotate.90.icloud': ['cloud sync', 'icloud sync'], 'arrow.trianglehead.left.and.right.dashed': ['change the width of a selection', 'dashed arrows pointing left and right'], 'arrow.trianglehead.up.and.down.and.arrow.trianglehead.left.and.right.dashed': ['move a selection in any direction', 'four arrows with a dashed center'], 'arrow.trianglehead.up.and.down.dashed': ['change the height of a selection', 'dashed arrows pointing up and down'], 'arrow.up': ['arrow pointing up', 'upward arrow', 'scroll to top', 'move higher', 'up arrow'], 'arrow.up.arrow.down': ['sort items', 'change sort order', 'sort by date', 'sort by price', 'reorder a list', 'ascending or descending order', 'reverse sort order', 'sort alphabetically', 'reorder by dragging', 'sort list items', 'change the order of rows'], 'arrow.up.line.3.horizontal': ['sort ascending', 'oldest first', 'order from low to high'], 'arrow.uturn.backward': ['undo', 'undo changes', 'take back an edit', 'reverse the last edit', 'return to the previous step', 'reply', 'undo the previous edit', 'undo a deletion', 'restore deleted text', 'revert a change'], 'arrow.uturn.forward': ['redo', 'restore an undone change', 'redo an edit', 'forward mail'], 'arrow.uturn.left': ['undo typing', 'turn back to the left', 'reply to mail'], 'arrow.uturn.right': ['redo typing', 'forward an email', 'turn back to the right'], 'bacterium': ['rod shaped microbe', 'diagonal capsule with spikes', 'bacteria under a microscope'], 'basket': ['collect groceries', 'items to buy', 'food shopping', 'buy groceries'], 'bell': ['notify me', 'set a reminder', 'enable notifications', 'turn on alerts', 'notify when ready', 'send me a reminder', 'event reminder', 'alert me later', 'reminder for tomorrow'], 'bell.slash': ['disable notifications', 'silence alerts', 'turn off notifications', 'mute reminders', 'notifications off', 'alerts off', 'turn off alerts', 'mute chat notifications', 'disable alerts for a conversation', 'switch off alerts', 'stop conversation notifications'], 'beziercurve.curved.singlepoint': ['curve between two square nodes', 'edit a curved segment with one round handle'], 'bolt.cpu': ['chip with a lightning bolt', 'square chip with pins and a lightning bolt inside'], 'bookmark': ['save an article', 'read later', 'return to this page later', 'save this post', 'keep a link for later', 'save to favorites', 'remember this page'], 'bookmark.text.page': ['save a story to read later', 'come back to an article', 'saved reading', 'save a document for later'], 'bookshelf': ['browse a book collection', 'reference library', 'organize books'], 'brain': ['brainstorm', 'thinking', 'memory', 'learn a skill'], 'broom': ['clear temporary files', 'clean up storage', 'remove clutter', 'sweep away old items', 'clean old downloads', 'clear cached files', 'clean up files'], 'calendar': ['choose a date', 'plan the week', 'habit tracker', 'track daily activity'], 'calendar.weekly': ['highlight a week on the calendar', 'calendar with one vertical bar'], 'camera.viewfinder': ['take a screenshot', 'capture screen'], 'can.soup': ['soup tin', 'open a can of soup'], 'cart': ['buy items', 'add to cart', 'check out purchases'], 'chart.bar': ['analytics dashboard', 'view usage statistics', 'compare categories', 'weekly report'], 'chart.gantt': ['project milestones', 'plan a project by date', 'overlapping project milestones'], 'chart.line.downtrend.xyaxis': ['falling revenue', 'loss over time', 'declining sales', 'downward trend'], 'chart.line.uptrend.xyaxis': ['growth over time', 'rising revenue', 'sales increasing', 'track progress over time', 'show growth in sales', 'income going up', 'revenue growth'], 'chart.pie': ['expense breakdown', 'budget by category', 'spending distribution', 'percentage breakdown'], 'checklist': ['list with checkboxes', 'tick off tasks', 'track a to do list', 'check off completed tasks', 'manage chores', 'shopping list'], 'checkmark': ['mark complete', 'confirm selection', 'finish editing', 'accept changes'], 'chevron.backward': ['back button', 'return to previous screen', 'go up a level'], 'chevron.down': ['expand section', 'open dropdown', 'show more rows'], 'chevron.forward': ['drill into details', 'open next level', 'disclosure arrow'], 'chevron.up': ['collapse section', 'hide rows'], 'chilipepper': ['chilli pepper', 'show the spice level'], 'circle.grid.2x1': ['two dots', 'page indicator', 'two steps', 'compare two choices', 'pair of choices'], 'circle.grid.2x1.left.filled': ['first slide active', 'page one of two', 'left dot selected'], 'circle.grid.2x1.right.filled': ['second slide active', 'page two of two', 'right dot selected'], 'circle.grid.2x2': ['four dots', 'four circles', 'two by two dots', 'four circular controls'], 'circle.grid.2x2.topleft.checkmark.filled': ['mark the first choice', 'select a single option', 'tick in the top left circle'], 'circle.grid.3x3': ['enter a pin', 'phone keypad', 'nine dots', 'nine circles', 'three by three dots', 'three rows of three circles', 'app launcher menu', '3x3 grid of dots', 'nine dots in a square', 'a square of circles', 'keypad of round dots', 'dots on a dial pad', 'lock screen keypad'], 'circle.grid.3x3.chevron.compact.down.fill': ['put away the keypad', 'hide the number pad', 'nine dots and a down arrow', 'keypad with a down arrow', 'hide the phone keypad'], 'circle.grid.3x3.circle': ['bring up the dialer', 'call with the keypad', 'nine dots inside a circle'], 'circle.grid.cross': ['game controller face buttons', 'diamond of four dots', 'choose a controller button'], 'circle.grid.cross.down.filled': ['lower controller button', 'bottom dot selected'], 'circle.grid.cross.left.filled': ['left controller button', 'left dot in a diamond'], 'circle.grid.cross.right.filled': ['right controller button', 'right dot in a diamond'], 'circle.grid.cross.up.filled': ['top controller button', 'top dot selected'], 'cloche': ['dinner service', 'covered serving platter'], 'clock': ['time remaining', 'recent activity', 'view history', 'recent activity log', 'time of day'], 'clock.arrow.trianglehead.counterclockwise.rotate.90': ['recently opened', 'restore a previous version', 'change history'], 'cloud': ['weather cloud'], 'cloud.sun': ['weather forecast'], 'coins.stacked': ['cash balance', 'track spending', 'budgeting', 'total savings'], 'creditcard': ['change payment method', 'billing settings', 'pay online'], 'dashed.line': ['broken stroke', 'draw with dashes', 'dash pattern'], 'document.on.clipboard': ['paste', 'insert copied content'], 'document.on.document': ['copy', 'copy a document', 'make a copy', 'copy a file to the clipboard', 'duplicate this file'], 'dollarsign.bag.tied': ['payout', 'money earned', 'accumulated wealth'], 'dollarsign.jar': ['tip jar', 'tip the author', 'support a creator', 'send a tip', 'emergency fund', 'savings fund', 'travel fund', 'collect money for a goal', 'raise funds', 'donation jar', 'set funds aside', 'save up for a trip', 'tip the creator', 'build an emergency reserve', 'savings for a holiday', 'set some money aside', 'save cash each week', 'save toward a purchase'], 'dotted.line': ['dotted divider', 'line of dots', 'dot pattern', 'dotted horizontal separator', 'a row of little dots'], 'egg': ['hatching egg', 'incubate an egg', 'egg shell', 'easter egg hunt', 'egg shape', 'nesting season'], 'egg.2': ['pair of eggs', 'bird eggs', 'two oval eggs'], 'eggplant': ['aubergine', 'purple vegetable', 'fresh eggplant'], 'ellipsis': ['additional commands', 'other actions', 'show more actions', 'more menu', 'overflow menu', 'options menu', 'three dots', 'three horizontal dots', 'three dots in a row', 'three dots next to each other', 'horizontal ellipsis', 'side by side dots'], 'ellipsis.circle': ['more actions button', 'options in a circle'], 'exclamationmark.triangle': ['caution', 'warning message', 'danger sign'], 'eye': ['reveal password', 'show what i typed', 'reveal hidden text', 'password visibility', 'make visible', 'display a password', 'read a hidden password', 'see the password in a text field', 'show typed characters'], 'eye.closed': ['mask password', 'conceal typed text', 'hide private content', 'keep password hidden', 'sensitive data hidden'], 'eye.slash': ['mask a password', 'hide the text', 'turn off visibility'], 'flag': ['flag for review', 'mark for follow up', 'report a post'], 'flag.and.grid': ['mark a tile on the map', 'finish a game level', 'capture territory on a board'], 'flame': ['keep a streak going', 'daily habit', 'consecutive days', 'trending now', 'hot topic'], 'folder': ['move to a folder', 'place to store files'], 'folder.3.hierarchy': ['organize directories', 'parent folder and subfolders'], 'fork.knife': ['meals', 'log a meal', 'dining', 'track food', 'food tracker', 'record meals', 'something to eat', 'choose a place to eat', 'dining options', 'meal planner', 'food diary'], 'gamecontroller': ['game controller', 'gaming controller'], 'gear': ['open preferences', 'system settings', 'configure options'], 'gearshape': ['change settings', 'configure the app', 'app configuration', 'manage settings'], 'grid': ['hash mark', 'hashtag', 'pound sign', 'alignment grid', 'drawing guides', 'show grid', 'table layout', 'alignment guides'], 'grid.circle': ['hashtag button', 'toggle grid overlay', 'pound sign in a circle'], 'hand.and.banknote': ['cash gift', 'give a tip', 'donate money', 'cash received', 'accept payment', 'cash payment received', 'pay for services'], 'hand.and.coin': ['give a coin', 'small donation', 'accept money', 'receive a payment', 'receive money', 'payment received', 'incoming payment', 'get paid for work'], 'hand.thumbsdown': ['negative feedback', 'reject a suggestion', 'downvote'], 'hand.thumbsup': ['positive feedback', 'approve a post', 'upvote'], 'hands.and.coin': ['send a payment', 'transfer money to someone', 'split expenses', 'give a donation', 'tip a creator', 'pay a contributor', 'cash donation'], 'heart': ['add to wishlist', 'like a post', 'mark a favorite', 'save a favorite'], 'inset.filled.rectangle.and.pointer.arrow': ['screen share'], 'intel.cpu': ['intel cpu', 'intel processor chip', 'old intel logo on a chip', 'tilted oval on a chip', 'square chip with an open oval and horizontal bar'], 'key': ['api key', 'change password', 'api token'], 'lightbulb': ['new idea', 'inspiration', 'brainstorm ideas', 'helpful tip'], 'line.2.horizontal.decrease.circle': ['filter search results', 'two short lines in a circle', 'refine search options'], 'line.3.crossed.swirl.circle': ['adjust camera aperture', 'set the lens opening', 'camera shutter blades'], 'line.3.diagonal': ['grab the corner to resize', 'resize window', 'diagonal grip', 'three slanted lines', 'three parallel diagonal lines of different lengths'], 'line.3.horizontal': ['three lines', 'three bars', 'three horizontal lines', 'three stacked bars', 'three equal lines', 'hamburger button', 'navigation menu', 'open side menu', 'grabber', 'drag handle', 'drag to reorder', 'grab a list item', 'rearrange list rows', 'move a row', 'drag to sort items', 'reorder grip', 'reorder a list by dragging', 'three horizontal bars', 'equal length bars', 'three parallel strokes', 'open the navigation menu', 'drag rows to change order', 'drag list items to reorder them', 'three horizontal bars of the same width', 'parallel menu lines'], 'line.3.horizontal.button.angledtop.vertical.right': ['open controller options', 'game menu key', 'pause a game'], 'line.3.horizontal.circle': ['round menu button', 'open menu options', 'three lines in a circle'], 'line.3.horizontal.decrease': ['filter results', 'filter search results', 'filter options', 'filter a list of items', 'choose what to show', 'limit results', 'refine search', 'narrow down results', 'apply a filter', 'three lines getting shorter', 'three bars of decreasing length', 'funnel', 'filter by category', 'filter list', 'narrow results', 'sort options', 'tapering horizontal lines', 'stack of successively shorter bars', 'lines narrowing toward the bottom', 'uneven horizontal lines'], 'line.3.horizontal.decrease.circle': ['show filter controls', 'round filter button', 'shortening bars in a circle'], 'line.and.points': ['edit vector points', 'connect the dots', 'three nodes on a line'], 'line.cap.butt': ['trim a stroke at its endpoint', 'flat line cap', 'flush stroke'], 'line.cap.round': ['round off the end of a line', 'rounded stroke cap'], 'line.cap.square': ['extend a line with a square end', 'square line cap'], 'line.diagonal': ['draw a diagonal stroke', 'line tool', 'slanting line'], 'line.diagonal.trianglehead.up.right': ['draw a pointer', 'point to an annotation', 'diagonal arrow tool'], 'line.diagonal.trianglehead.up.right.left.down': ['drag to scale', 'resize a window from the corner', 'arrow at both ends'], 'line.horizontal': ['section divider', 'separator between sections', 'separate list rows', 'horizontal rule', 'divide content', 'one horizontal line'], 'line.horizontal.and.circle': ['line ending in a dot', 'connector with a circular endpoint', 'a circle at the end of a line', 'horizontal line with a circle'], 'line.horizontal.dashed': ['dashed divider', 'dashed horizontal line', 'broken horizontal line', 'row of dashes', 'perforation', 'tear here', 'receipt separator', 'short dashes in a row', 'a horizontal line made of dashes', 'line broken into segments'], 'line.horizontal.star.fill.line.horizontal': ['featured items section', 'mark a favorite section', 'star between two lines'], 'line.join.bevel': ['cut off the corner of a path', 'beveled line corner'], 'line.join.miter': ['join strokes at a sharp corner', 'pointed line join'], 'line.join.round': ['smooth the corners of a path', 'rounded stroke join'], 'line.vertical': ['column separator', 'vertical rule', 'split panes', 'one vertical line', 'one vertical stroke'], 'list.and.film': ['movie queue', 'watch list', 'video library in list view', 'queue up videos'], 'list.bullet': ['switch to list view', 'view as a list', 'show items in rows', 'one item per row', 'list mode', 'bullet points', 'table of contents', 'plain list', 'dots beside text', 'rows of text with bullets', 'files in a list', 'view files as rows', 'show as a list', 'contacts list', 'browse contacts in rows', 'bulleted rows', 'a dot before every line'], 'list.bullet.badge.ellipsis': ['edit bullet styles', 'list actions menu', 'options for a list'], 'list.bullet.below.rectangle': ['summary under a preview', 'details below a photo', 'show a list under a header'], 'list.bullet.circle': ['open list view', 'browse all items', 'bullets in a circle'], 'list.bullet.clipboard': ['track work items', 'inspection checklist', 'inventory list', 'list of tasks on a clipboard'], 'list.bullet.indent': ['indent a list', 'nested outline', 'child items', 'subtasks under a task', 'multiple list levels', 'nested bulleted list', 'outline with sub items', 'indented list levels'], 'list.bullet.page': ['notes with bullets', 'meeting agenda', 'outline on a page', 'document with a list'], 'list.bullet.rectangle': ['show list panel', 'list inside a window', 'table of contents panel'], 'list.clipboard': ['copy to clipboard', 'view clipboard history', 'fill out a form', 'clipboard with notes'], 'list.dash': ['switch to a compact list', 'show text rows', 'a list with dashes', 'list without bullets', 'rows with hyphens', 'short dashes next to text'], 'list.dash.badge.ellipsis': ['format dashed list', 'more options for a plain list'], 'list.dash.header.rectangle': ['group by section', 'list grouped under a title', 'card with a header'], 'list.number': ['steps to follow', 'step by step instructions', 'rank items', 'leaderboard', 'numbered steps', 'ranked list', 'steps in a sequence', 'instructions in order', 'numbered rows', 'digits before lines of text', 'line numbers', 'prefix items with numbers'], 'list.number.badge.ellipsis': ['change numbering style', 'numbered list options'], 'list.star': ['show my favorites', 'saved items list', 'starred messages', 'wishlist', 'rated list', 'stars before lines of text'], 'list.tree': ['folder hierarchy', 'nested folders', 'file tree', 'directory tree', 'expand child items', 'browse subfolders', 'parent and child tasks', 'hierarchical outline', 'expand and collapse branches', 'nested comments', 'nested directories', 'folder tree'], 'list.triangle': ['play next', 'up next queue', 'audio playlist', 'playing order', 'play buttons beside text rows'], 'location.slash': ['no location'], 'lock': ['protect private data', 'secure information', 'keep private', 'restrict access'], 'logo.dropbox': ['sync with dropbox'], 'logo.intel': ['intel mac', 'lowercase intel with a square dot'], 'magnifyingglass': ['search files', 'find a document', 'look up a name', 'search by name', 'find an item'], 'microphone': ['unmute microphone', 'record a voice message'], 'microphone.slash': ['mute microphone', 'turn off mic', 'microphone muted', 'microphone off'], 'music.flat': ['lower a note by a semitone', 'lower pitch by a half step'], 'music.sharp': ['raise a note by a semitone', 'raise pitch by a half step'], 'paperplane': ['send email', 'send to someone'], 'percent': ['sales tax', 'tax rate'], 'person.2': ['invite someone', 'manage members', 'team members', 'share with a friend', 'add a teammate', 'add a friend', 'add a new team member', 'contact list', 'all contacts', 'phone contacts'], 'person.2.badge.minus': ['remove users'], 'person.2.badge.plus': ['add users', 'invite members'], 'person.3': ['manage team', 'community members'], 'person.badge.minus': ['remove a user', 'remove friend'], 'person.badge.plus': ['invite a teammate', 'add a contact', 'invite another user', 'invite user', 'invite friend', 'add a user', 'add friend'], 'person.crop.circle': ['profile', 'user', 'account', 'profile avatar', 'change profile picture', 'account settings', 'sign up for an account'], 'person.crop.circle.badge.plus': ['add user account'], 'photo.badge.plus': ['add photo'], 'piggybank': ['put money aside', 'build savings', 'save for a vacation', 'save for a goal', 'cash reserve', 'emergency savings', 'save some cash', 'set money aside', 'saving for a purchase', 'weekly savings', 'savings account'], 'pin': ['pin a chat', 'pin this message', 'keep a conversation at the top'], 'pin.slash': ['pin off'], 'plate.2': ['serve a meal', 'dinner plates', 'serving platter'], 'play': ['play button'], 'plus.square.on.square': ['duplicate an object', 'copy as new', 'add a duplicate'], 'questionmark': ['open the help button'], 'rectangle.grid.1x2': ['stack two cards', 'split view vertically', 'two panels one above another', 'two rows', 'list with two items'], 'rectangle.grid.1x3': ['row view', 'list of cards', 'one card per row', 'three rows', 'three stacked rectangles'], 'rectangle.grid.2x2': ['show cards in a grid', 'dashboard cards', 'project tiles', 'four tiles', 'four panels', 'two by two rectangles', 'app gallery'], 'rectangle.grid.3x1': ['filmstrip under a photo', 'browse thumbnails below a preview', 'gallery with a main image'], 'rectangle.grid.3x2': ['gallery of cards', 'browse video thumbnails', 'two rows of three rectangles', 'six portrait tiles', 'contact sheet', 'thumbnail grid view', 'photo contact sheet'], 'rectangle.grid.3x3': ['overview of all pages', 'dense thumbnail layout', 'nine cards', 'three rows of three rectangles'], 'rectangle.split.1x2': ['split screen top and bottom', 'two rows', 'stack two panes'], 'rectangle.split.2x1': ['two columns', 'side by side view', 'compare two panels', 'split screen'], 'rectangle.split.3x1': ['three columns', 'board view', 'kanban board', 'kanban columns', 'three side by side panes'], 'rectangle.split.top.and.bottom.pair': ['dashboard layout', 'overview with cards', 'bento layout'], 'rectangle.stack': ['browse collections', 'a deck of cards'], 'safe': ['secure storage', 'protect valuables', 'keep money safe'], 'safetypin': ['attach fabric', 'pin clothes together', 'clothing fastener'], 'safetypin.open': ['undo a safety pin', 'open a fastener', 'unfasten clothing'], 'scissors': ['cut', 'cut to clipboard', 'cut out selection', 'trim a clip'], 'scribble.stickynote': ['sticky note with scribble', 'jot on a sticky note'], 'seedling': ['new project', 'the start of something', 'an idea taking root', 'personal growth'], 'shield': ['privacy protection', 'protect an account', 'safety settings'], 'ship.cargo': ['export goods', 'import goods', 'transport cargo by sea', 'freight vessel'], 'shippingbox': ['parcel delivery', 'order shipped', 'package tracking', 'ready to ship'], 'sidebar.leading': ['toggle navigation', 'show navigation sidebar', 'open the navigation pane', 'expand sidebar'], 'sidebar.left': ['show left panel', 'hide left panel', 'open left navigation', 'collapse left sidebar'], 'sidebar.right': ['show right panel', 'toggle right panel', 'show inspector panel', 'hide right sidebar'], 'sidebar.trailing': ['open inspector', 'toggle inspector', 'show details pane', 'hide inspector'], 'slider.horizontal.3': ['adjust preferences', 'fine tune controls', 'change filter settings', 'image adjustments', 'customize settings'], 'snake': ['coiled snake', 'curled up snake', 'resting snake', 'snake with a raised head', 'coiled'], 'soup.bowl': ['serve a bowl of soup', 'bowl of soup', 'serve soup', 'soup for dinner', 'soup dish'], 'speaker.slash': ['turn off audio', 'sound off', 'speaker off', 'volume off'], 'speaker.wave.1': ['volume down', 'volume down button'], 'speaker.wave.2': ['turn sound on', 'unmute sound', 'audio playback'], 'speaker.wave.3': ['volume up', 'volume up button'], 'square.and.arrow.down': ['save a file', 'download a copy', 'arrow going down into a box', 'save as', 'save changes'], 'square.and.arrow.up': ['open the share sheet', 'share with others', 'export file', 'export a photo', 'share an article', 'send to another app', 'share a copy', 'box with an arrow pointing up', 'up arrow coming out of a square', 'export pdf'], 'square.fill.text.grid.1x2': ['list with pictures and captions', 'show thumbnails next to text', 'media items in rows'], 'square.grid.2x2': ['switch to grid view', 'view as icons', 'icon view', 'show as a grid', 'browse projects', 'project gallery', 'tile view', 'display as tiles', 'four squares', 'four boxes', 'four equal squares', 'two by two grid', 'two rows of two squares', 'dashboard overview', 'show all apps', 'category tiles', 'switch from a list to a grid'], 'square.grid.2x3.and.arrow.trianglehead.right': ['flow items across columns', 'rearrange columns', 'move tiles to the right', 'arrow weaving between columns', 'shift items forward'], 'square.grid.3x1.below.line.grid.1x2': ['group apps into sections', 'group thumbnails by date', 'two groups of three tiles', 'layout with header', 'grid below a divider', 'toolbar and content'], 'square.grid.3x1.folder.badge.plus': ['group apps in a folder', 'new app folder', 'organize the home screen'], 'square.grid.3x2': ['thumbnail browser', 'photo gallery', 'browse photos as thumbnails', 'switch to thumbnails', 'photo album grid', 'contact sheet of photos', 'show pictures as tiles', 'six squares', 'two rows of three squares', 'three columns of two squares', 'three by two grid', 'tile layout', 'grid of photos', 'gallery of thumbnails', 'photo previews', 'thumbnail wall', 'small picture previews'], 'square.grid.3x2.and.arrow.trianglehead.down': ['wrap items to the next row', 'move tiles down', 'rearrange rows of tiles', 'arrow weaving between rows'], 'square.grid.3x3': ['all photos as thumbnails', 'app launcher', 'view all apps', 'dense photo grid', 'nine squares', 'three by three grid', 'three rows of three squares', 'waffle menu', 'thumbnails', 'collection of pictures', 'browse a wall of photos'], 'square.grid.3x3.bottomleft.filled': ['set bottom left anchor point', 'select the bottom left cell', 'position content at the bottom left'], 'square.grid.3x3.bottommiddle.filled': ['set bottom center anchor point', 'select the bottom center cell', 'position content at the bottom center'], 'square.grid.3x3.bottomright.filled': ['set bottom right anchor point', 'select the bottom right cell', 'position content at the bottom right'], 'square.grid.3x3.middle.filled': ['set center anchor point', 'select the center cell', 'position content at the center'], 'square.grid.3x3.middleleft.filled': ['set middle left anchor point', 'select the middle left cell', 'position content at the middle left'], 'square.grid.3x3.middleright.filled': ['set middle right anchor point', 'select the middle right cell', 'position content at the middle right'], 'square.grid.3x3.square': ['contact sheet inside a frame', 'nine squares in a box', 'app grid in a square'], 'square.grid.3x3.square.badge.ellipsis': ['change grid settings', 'more gallery actions', 'manage app layout'], 'square.grid.3x3.topleft.filled': ['set top left anchor point', 'select the top left cell', 'position content at the top left'], 'square.grid.3x3.topmiddle.filled': ['set top center anchor point', 'select the top center cell', 'position content at the top center'], 'square.grid.3x3.topright.filled': ['set top right anchor point', 'select the top right cell', 'position content at the top right'], 'square.grid.4x3.fill': ['overview of many thumbnails', 'twelve squares', 'four columns of three tiles'], 'square.grid.month': ['switch to calendar view', 'view the whole month', 'monthly planner', 'select a day'], 'square.on.square': ['duplicate an item', 'copy selected object', 'two overlapping squares'], 'square.split.2x2': ['split a square into four cells', 'two by two sections'], 'squirrel': ['keep for later', 'save things for later', 'stash something away', 'gather supplies for winter'], 'star': ['mark as favorite', 'save a favorite', 'favorite item', 'rate an item'], 'star.banner': ['achievement unlocked', 'award pennant', 'hanging banner with a star'], 'stickynote': ['sticky note', 'blank sticky note', 'square note with a folded corner', 'note with a dog ear'], 'stickynote.curled': ['curled sticky note', 'note with a peeling corner'], 'stickynote.curled.scribble': ['curled handwritten note', 'curled sticky note with scribble'], 'stickynote.curled.text': ['curled sticky note with text'], 'storefront': ['retail shop', 'retail store'], 'tablecells': ['show a table', 'switch to table view', 'view as a table', 'rows and columns', 'tabular view'], 'takeoutbag.and.cup.and.straw': ['order food', 'restaurant delivery'], 'text.document': ['tax return', 'tax document', 'pdf viewer'], 'text.justify': ['justify paragraph', 'align both edges', 'rows of equal length'], 'text.stickynote': ['sticky note with text', 'two lines on a sticky note'], 'textformat.size.larger': ['use larger type', 'bigger lettering', 'zoom in on text'], 'trash': ['remove a file', 'throw away a document', 'discard changes', 'delete selected items'], 'tray.and.arrow.down': ['import a file', 'download to the inbox', 'save a document'], 'tray.and.arrow.up': ['upload a file', 'export data', 'send out of the app'], 'trex.bones': ['t rex skeleton', 'tyrannosaurus skeleton', 'dinosaur bones'], 'virus': ['circle with ten short spikes', 'round germ with spikes', 'virus particle'], 'wallet.bifold': ['personal finances', 'manage payment methods', 'spending money'], 'widget.grid.2x1.rectangle': ['bento grid', 'widget dashboard', 'two tiles over a wider card', 'widget stack'], 'wifi': ['connect to wifi', 'wireless network settings', 'wifi on', 'connect to a network'], 'wifi.exclamationmark': ['connection problem', 'internet unavailable', 'cannot connect to wifi', 'no internet connection', 'lost internet access'], 'wifi.slash': ['disconnect wifi', 'no wifi', 'turn off wireless', 'wifi off'], 'xmark': ['deselect', 'dismiss window', 'cancel editing', 'clear selection']}}
FILLERS = frozenset(['a', 'an', 'and', 'any', 'are', 'as', 'at', 'be', 'can', 'do', 'for', 'get', 'go', 'has', 'have', 'how', 'i', 'icon', 'in', 'is', 'it', 'its', 'make', 'me', 'my', 'need', 'of', 'or', 'please', 'some', 'something', 'symbol', 'that', 'the', 'this', 'to', 'want', 'what', 'with', 'you', 'your'])
def offered(record, source=None):
    return source in record["sources"] if source else True

def folded(value):
    """Fold full-width forms and accents on letters, without turning ≠ into =."""
    if value.isascii():
        return value
    width = "".join(unicodedata.normalize("NFKC", c) if unicodedata.east_asian_width(c) == "F" else c for c in value)
    plain = re.sub(r"(?<=[A-Za-z])[\u0300-\u036f]+", "", unicodedata.normalize("NFD", width))
    return unicodedata.normalize("NFC", plain)

def words(value):
    if not value.isascii():
        # A keycap emoji is one character, not the digit underneath.
        value = re.sub(r"[0-9]\ufe0f?\u20e3", " ", folded(value))
    return re.findall(r"[a-z0-9]+", value.lower())

def query_text(value, categories=None, *, suggesting=False):
    """Expand typed marks, keeping separators as in SearchRules.queryText."""
    text = folded(value)
    parts = [part for part in text.split() if part.lower() not in FILLERS]
    if len(parts) == 1 and parts[0] in RULES["characters"]:
        return "" if suggesting else RULES["characters"][parts[0]]
    if "&" in text and categories:
        label = " ".join(forms(t)[-1] for t in words(text) if t != "and")
        if " " in label and label in categories[1]:
            return text
    result = []
    for i, mark in enumerate(text):
        name = RULES["characters"].get(mark)
        if not name or text[i + 1:i + 2] in ("\ufe0f", "\u20e3"):
            result.append(mark)
        elif mark in "-/" and 0 < i < len(text) - 1 and not text[i - 1].isspace() and not text[i + 1].isspace():
            result.append(mark)
        elif mark == "×":
            left, right = words(text[:i]), words(text[i + 1:])
            grid = left and right and all(RULES["equivalents"].get(w, w).isdigit() for w in (left[-1], right[0]))
            result.append("x" if grid else f" {name} ")
        else:
            result.append(f" {name} ")
    return " ".join("".join(result).split())

def forms(token):
    """A query word and the singulars it may stand for, as `devices` does for `device`."""
    result = [token]
    if len(token) > 3 and token.endswith("s") and not token.endswith("ss"):
        result.append(token[:-1])
        if token.endswith("ies"):
            result.append(token[:-3] + "y")
        elif token.endswith(("ses", "xes", "zes", "ches", "shes")):
            result.append(token[:-2])
    return result

def relevance(form, components, terms, term_words):
    """How well a query word fits a symbol, best first, or None when it doesn't.

    0: a whole component of the name or a whole term, as `bug` is for `ant`.
    1: the start of a component, or inside the name for a word of four letters
       or more, as `glass` is in `magnifyingglass`. A shorter word would turn
       up anywhere, as `art` does in `cart`.
    2: one word of a longer term, as `find` is in `find and replace`.
    3: the start of a term's word, which follows a search as it is typed.
    """
    if form in components or form in terms:
        return 0
    if any(c.startswith(form) for c in components) or (len(form) > 3 and any(form in c for c in components)):
        return 1
    if form in term_words:
        return 2
    if len(form) > 3 and any(word.startswith(form) for word in term_words):
        return 3
    return None

def intent_words(query):
    """Normalize a search phrase without changing literal name lookup."""
    tokens = [RULES["equivalents"].get(w, w) for w in words(query.replace("×", "x"))]
    if "instead" in tokens:
        tokens = tokens[:tokens.index("instead")]
    if not {"switch", "change", "convert", "toggle", "view", "show"}.isdisjoint(tokens):
        to = max((i for i, t in enumerate(tokens) if t in ("to", "as", "into")), default=-1)
        target = [t for t in tokens[to + 1:] if t not in FILLERS]
        layouts = {"list", "grid", "tile", "thumbnail", "table", "column", "card"}
        if to >= 0 and target and target[0] in layouts and (len(target) == 1 or target[-1] == "view"):
            tokens = [target[0], "view"]
    for i in range(1, len(tokens) - 1):
        if tokens[i] in ("x", "by") and tokens[i - 1].isdigit() and tokens[i + 1].isdigit():
            tokens[i - 1:i + 2] = [tokens[i - 1] + "x" + tokens[i + 1]]
            break
    return [word for word in tokens if word not in FILLERS]

def requested_grid(tokens, raw):
    """Column count comes first in catalog names, even for 'two rows of three'."""
    size = next((w for w in tokens if re.fullmatch(r"[0-9]+x[0-9]+", w)), None)
    if not size:
        for a, label, b in zip(tokens, tokens[1:], tokens[2:]):
            if label in ("column", "row") and a.isdigit() and b.isdigit():
                size = a + "x" + b if label == "column" else b + "x" + a
                break
    if not size:
        for number, shape in zip(raw, raw[1:]):
            if shape in ("circles", "dots", "squares", "tiles") or (
                    number in ("four", "nine") and shape in ("circle", "dot", "square", "tile")):
                size = {"4": "2x2", "9": "3x3"}.get(RULES["equivalents"].get(number, number), size)
    if not size:
        return None
    form = ("circle" if "circle" in tokens or "dot" in tokens else
            "rectangle" if "rectangle" in tokens or "panel" in tokens else "square")
    layout = "split" if "split" in tokens or "divided" in tokens else "grid"
    return f"{form}.{layout}.{size}"

def grid_compatible(name, grid):
    if not (".grid." in name or ".split." in name):
        return True
    sizes = [part for part in name.split(".") if re.fullmatch(r"[0-9]+x[0-9]+", part)]
    return len(sizes) != 1 or sizes[0] == grid.split(".")[-1]

def food_search(tokens):
    """Check ordered pairs too, so 'egg white' doesn't classify 'white egg' as food."""
    if " ".join(tokens) in RULES["animalNames"]:
        return False
    culinary = set(RULES["culinary"])
    return not culinary.isdisjoint(tokens) or any(a + " " + b in culinary for a, b in zip(tokens, tokens[1:]))

def named_subject(tokens):
    """A circled digit or explicit animal name should only offer its own family."""
    if (len(tokens) >= 2 and tokens[0].isdigit() and tokens[1] in ("circle", "square")
            and set(tokens[2:]) <= {"fill", "inverse"}):
        return ".".join(tokens[:2])
    return RULES["animalNames"].get(" ".join(tokens))

def excluded_from_food(record):
    """Use whole subjects, so eggplant, an egg timer and a nest egg still work."""
    if record["name"].split(".")[0] == "egg":
        return True
    return not {"animal", "animals", "wildlife", "mammal", "insect", "amphibian", "reptile",
                "bird", "arachnid", "dinosaur", "marine life"}.isdisjoint(record["terms"])

def correction(word):
    """Known spelling slips, adjacent swaps and doubled keys on UI commands."""
    if word in RULES["corrections"]:
        return RULES["corrections"][word]
    if not (4 <= len(word) <= 24 and word.isalpha()) or word in RULES["preferred"]:
        return None
    candidates = set()
    for i, (a, b) in enumerate(zip(word, word[1:])):
        replacement = a if a == b else b + a
        candidate = word[:i] + replacement + word[i + 2:]
        if candidate in RULES["preferred"]:
            candidates.add(candidate)
    return next(iter(candidates)) if len(candidates) == 1 else None

def phrase_score(phrase, asked, example):
    """Prefer one coherent phrase over unrelated words in several fields."""
    if phrase == example:
        return 130 if len(asked) > 1 else 72
    held = set(intent_words(example))
    shared = len(asked & held)
    if shared >= 3 and shared == len(held) and phrase.startswith(example + " "):
        return 110
    if shared < 2 or shared * 2 < max(len(held), len(asked)):
        return 0
    if held == asked:
        return 109
    return 35 + 40 * shared // len(asked) + 26 * shared // len(held)

def search(records, query, source=None, categories=None, *, explain=False):
    """Rank exact names, UI actions, task and shape examples and word matches.
    Include the rest of a named category after more specific results."""
    query = query_text(query, categories)
    tokens = words(query)
    if not tokens:
        # Only a blank field means browse. An emoji or other unrecognized
        # input needs an explicit literal term in the index.
        return [{**r, "match": "all words"} if explain else r for r in records
                if offered(r, source) and (not query or query in r["terms"])]
    culinary = food_search(tokens)
    subject = named_subject(tokens)
    indexed = [
        (r, words(r["name"]), set(r["terms"]), set(words(" ".join(r["terms"])))) for r in records
        if offered(r, source) and not (culinary and excluded_from_food(r))
        and (not subject or r["name"] == subject or r["name"].startswith(subject + "."))
    ]
    fixed = correction(tokens[0]) if len(tokens) == 1 and not culinary else None
    if fixed and any(relevance(tokens[0], *entry[1:]) is not None for entry in indexed):
        fixed = None
    if fixed:
        tokens = [fixed]
        query = fixed
    members, named = categories or ({}, {})
    keys = named.get(" ".join(forms(t)[-1] for t in tokens if t != "and"), set())
    phrase = " ".join(tokens)
    preferred = RULES["animalNames"].get(phrase) or RULES["preferred"].get(phrase)
    normalized = intent_words(query)
    asked = set(normalized)
    evidence = {}
    if len(asked) > 1 and normalized[0] in RULES["leading"]:
        command = RULES["preferred"][normalized[0]]
        modifiers = {"circle", "square", "rectangle", "capsule", "fill", "slash", "inverse", "badge"}
        if set(normalized[1:]) <= modifiers:
            evidence[command + "." + ".".join(normalized[1:])] = 120
        elif asked.isdisjoint(modifiers):
            evidence[command] = 93
    if asked:
        for name, examples in RULES["examples"].items():
            score = max(phrase_score(phrase, asked, p) for p in examples)
            if score:
                evidence[name] = max(evidence.get(name, 0), score)
    food_subjects = (asked.intersection(RULES["culinary"]) - {"food"}) if culinary and len(asked) > 1 else set()
    grid = requested_grid(normalized, tokens)
    if grid:
        details = {"filled", "solid", "selected", "select", "dash", "arrow", "chevron", "left", "right", "top",
                   "bottom", "middle", "center", "divider", "above", "below", "inside", "frame", "checkmark", "header"}
        plain = asked.isdisjoint(details)
        for i, shape in enumerate(("square", "rectangle", "circle", "app")):
            name = shape + ".grid." + grid.split(".")[-1]
            evidence[name] = max(evidence.get(name, 0), 107 - i if plain else 65)
        evidence[grid] = max(evidence.get(grid, 0), 115 if plain else 80)

    def fit(spelling, components, terms, term_words):
        found = [relevance(form, components, terms, term_words) for form in spelling]
        return min((f for f in found if f is not None), default=None)

    spellings = [
        [token] if not token.endswith("s") or any(fit([token], *entry[1:]) is not None for entry in indexed) else forms(token)
        for token in tokens
    ]
    ranked = []
    for record, components, terms, term_words in indexed:
        name = record["name"].lower()
        if grid and not grid_compatible(name, grid):
            continue
        fits = [fit(spelling, components, terms, term_words) for spelling in spellings]
        found = None not in fits
        best = 0 if phrase in terms else max(fits) if found else 4
        inherited = evidence.get(record.get("exampleOwner"), 0)
        score = max(evidence.get(name, 0), inherited)
        if "food" in terms and not food_subjects.isdisjoint(components):
            score = max(score, 94)
        if components == tokens:
            score = 150
        elif name == preferred:
            score = 140
        elif components == tokens + ["fill"]:
            score = max(score, 135)
        elif len(tokens) > 1 and all(t in components for t in tokens):
            score = max(score, 105)
        elif phrase in terms:
            # Keep the plain form of a preferred circle ahead of other term matches.
            score = max(score, 101 if preferred == name + ".circle" else 100)
        elif found:
            score = max(score, 85 - 10 * best)
        elif not score and keys.isdisjoint(members.get(record["name"], ())):
            continue
        if explain:
            reason = "all words" if found else "intent" if score else "category"
            record = {**record, "match": reason}
            if fixed:
                record.update(match="corrected", corrected_query=fixed)
        # A shorter legacy spelling can inherit the same high-scoring
        # example. Prefer the authoring cut on a tie unless named explicitly.
        ranked.append(((-score, best, bool(inherited and score == inherited), len(name), name), record))
    return [r for _, r in sorted(ranked, key=lambda pair: pair[0])]

def suggest(records, query, described, source=None, exclude=(), *, categories=None):
    """Symbols that fit some of a search's words when none fits them all, as
    `make text bigger` fits a symbol described as `make text bigger or
    smaller`. A word counts three times in a name or its terms, twice in what
    the symbol is used for and once in what it draws. Best first: the most
    words matched, then the weightiest matches, then the shortest name. A
    symbol that fits clearly fewer words than the best one is left out, so
    `wifi off` suggests the symbols that fit both words and not every symbol
    that is off."""
    query = query_text(query, categories, suggesting=True)
    tokens = words(query)
    asked = [t for t in dict.fromkeys(tokens) if t not in FILLERS]
    if not asked:
        return []
    culinary = food_search(tokens)
    subject = named_subject(tokens)
    grid = requested_grid(intent_words(query), tokens)
    skipped = set(exclude)
    ranked = []
    for record in records:
        name = record["name"]
        if (name in skipped or not offered(record, source) or (culinary and excluded_from_food(record))
                or (subject and name != subject and not name.startswith(subject + "."))
                or (grid and not grid_compatible(name, grid))):
            continue
        components, terms = words(name), set(record["terms"])
        term_words = set(words(" ".join(terms)))
        entry = described(name) or {}
        examples = RULES["examples"].get(record.get("exampleOwner", name), [])
        use = set(words(" ".join([*entry.get("use", ()), *examples])))
        shape = set(words(" ".join(entry.get("shape", ()))))
        matched = weight = 0
        for token in asked:
            spellings = forms(token)
            if any(relevance(form, components, terms, term_words) in (0, 1, 2) for form in spellings):
                matched, weight = matched + 1, weight + 3
            elif any(form in use for form in spellings):
                matched, weight = matched + 1, weight + 2
            elif any(form in shape for form in spellings):
                matched, weight = matched + 1, weight + 1
        # One word of a long search fits too many symbols to suggest any.
        if matched and matched * 2 >= len(asked):
            ranked.append(((-matched, -weight, len(name), name), record))
    most = max((-score[0] for score, _ in ranked), default=0)
    return [r for score, r in sorted(ranked, key=lambda pair: pair[0]) if -score[0] >= 0.75 * most]
