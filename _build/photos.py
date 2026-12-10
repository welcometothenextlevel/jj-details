"""Photo data for the JJ Details site.

Index = position of the file in the client's folder sorted by name (Instagram
photo IDs). VEH maps each index to a vehicle, VIEW to what the photo shows.
"""
VEHICLES = {
 'scion':   'Scion coupe',
 'chevy':   'Chevrolet SUV',
 'sedanlt': 'sedan with light leather seats',
 'lexus-es':'Lexus sedan with tan leather',
 'ford-pu': 'Ford pickup',
 'lexus-is':'Lexus sedan with black leather',
 'classic': 'classic car',
 'bmw':     'BMW sedan',
 'audi':    'Audi A3',
 'hyundai': 'Hyundai sedan',
 'kia':     'Kia sedan',
 'ford-suv':'Ford SUV',
 'honda':   'Honda Accord',
 'merc':    'Mercedes-Benz sedan',
 'civic':   'Honda Civic',
 'toyota':  'Toyota Corolla',
 'subaru':  'Subaru',
 'focus':   'Ford Focus',
 'unknown': 'car',
}
VIEWS = {
 'F': ('front seats and floor', 'front-seats'),
 'R': ('rear seats', 'rear-seats'),
 'D': ('door panel', 'door-panel'),
 'C': ('dashboard and center console', 'dashboard'),
 'K': ('cargo area', 'cargo-area'),
 'M': ('carpet and floor', 'carpet'),
 'S': ('cup holders', 'cup-holders'),
}
RAW = """
0 scion R|1 scion R|2 scion D|3 scion D|4 scion F|5 scion F|6 scion F|7 scion F
8 chevy R|9 chevy S|10 chevy D|11 chevy R|12 chevy R|13 chevy K|14 chevy F|15 chevy F
16 unknown K|17 sedanlt F|18 chevy C|19 sedanlt M|20 chevy S|21 sedanlt F|22 chevy F|23 sedanlt R
24 sedanlt F|25 chevy K|26 lexus-es R|27 lexus-es R|28 lexus-es C|29 lexus-es F|30 ford-pu M|31 ford-pu F
32 lexus-es F|33 lexus-es C|34 ford-pu R|35 lexus-es F|36 lexus-es F|37 ford-pu C|38 ford-pu D|39 ford-pu D
40 lexus-es F|41 lexus-es F|42 ford-pu R|43 ford-pu M|44 ford-pu F|45 lexus-es F|46 ford-pu F|47 ford-pu C
48 lexus-is C|49 lexus-is F|50 lexus-is F|51 lexus-is F|52 lexus-is C|53 lexus-is R|54 lexus-is R|55 lexus-is F
56 lexus-is R|57 lexus-is R|58 classic D|59 classic C|60 classic R|61 classic R|62 classic F|63 classic M
64 classic F|65 classic D|66 ford-pu D|67 ford-pu D|68 ford-pu C|69 ford-pu C|70 ford-pu F|71 ford-pu R
72 ford-pu F|73 bmw C|74 bmw F|75 ford-pu F|76 ford-pu F|77 bmw D|78 bmw R|79 bmw F
80 bmw C|81 bmw F|82 bmw R|83 ford-pu R|84 bmw D|85 bmw D|86 bmw D|87 bmw F
88 audi F|89 audi F|90 audi D|91 MENU|92 audi R|93 audi F|94 audi D|95 audi D
96 audi D|97 audi F|98 audi F|99 hyundai F|100 hyundai D|101 hyundai K|102 hyundai F|103 hyundai D
104 hyundai R|105 hyundai C|106 hyundai C|107 kia F|108 hyundai D|109 kia F|110 kia C|111 ford-suv R
112 kia F|113 kia C|114 hyundai F|115 ford-suv D|116 hyundai R|117 hyundai D|118 kia F|119 kia F
120 kia R|121 ford-suv R|122 ford-suv C|123 honda F|124 honda D|125 honda F|126 ford-suv F|127 ford-suv D
128 honda F|129 ford-suv D|130 kia R|131 honda D|132 honda R|133 honda D|134 ford-suv F|135 ford-suv F
136 ford-suv F|137 honda D|138 honda D|139 honda R|140 kia R|141 honda F|142 honda C|143 ford-suv C
144 kia R|145 merc R|146 merc R|147 honda C|148 merc F|149 merc F|150 merc C|151 civic C
152 merc C|153 civic R|154 merc F|155 merc R|156 toyota D|157 toyota F|158 merc F|159 toyota D
160 civic C|161 civic R|162 civic F|163 civic R|164 civic R|165 civic F|166 civic F|167 toyota F
168 civic F|169 toyota R|170 toyota R|171 toyota C|172 toyota C|173 toyota F|174 toyota F|175 merc R
176 civic D|177 civic D|178 toyota R|179 toyota R|180 subaru R|181 subaru C|182 focus F|183 focus F
184 focus C|185 subaru F|186 subaru R|187 focus D|188 focus R|189 subaru F|190 subaru F|191 subaru F
192 focus F|193 focus D|194 focus D|195 focus D|196 subaru F|197 subaru F|198 subaru C|199 focus F
200 focus R|201 focus C
"""
PHOTOS = {}
for tok in RAW.replace('\n', '|').split('|'):
    tok = tok.strip()
    if not tok:
        continue
    parts = tok.split()
    PHOTOS[int(parts[0])] = (parts[1], parts[2] if len(parts) > 2 else None)

# Before/after pairs (before index, after index, short description of the "before" state)
HERO_PAIR = (9, 20, 'cup holders full of coins, a spoon and debris', 'the same cup holders wiped clean')
PAIRS = [
 (5, 7,    'Driver side of a Scion coupe with dusty mats and seats', 'Same driver side after the interior detail'),
 (53, 54,  'Rear leather seat of a Lexus sedan covered in clutter', 'Same rear seat cleared, cleaned and wiped down'),
 (145, 146,'Rear seat of a Mercedes-Benz sedan with trash and bottles', 'Same rear seat cleaned out and wiped down'),
 (99, 102, 'Front passenger area of a Hyundai sedan with trash on the floor', 'Same passenger area vacuumed and cleaned'),
 (134, 135,'Front seat of a Ford SUV with trash and debris', 'Same front seat and mats cleaned'),
 (38, 39,  'Door panel of a Ford pickup before cleaning', 'Same door panel cleaned and dressed'),
 (197, 196,'Driver seat and mat of a Subaru caked in dirt', 'Same driver area after the interior detail'),
 (2, 3,     'Door panel of a Scion coupe with dust and smudges', 'Same door panel cleaned'),
]
# Shown first in the gallery (bright, varied shots); the rest follow newest first
LEAD = [142, 25, 80, 92, 48, 151, 62, 181, 88, 150, 37, 110, 201, 28, 139, 64, 122, 132, 105, 69, 18, 97, 33, 198]
EXCLUDED = {91: 'price-menu graphic, duplicates the services section'}
