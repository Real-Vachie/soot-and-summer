# Pet sprites (the app's own art, sitting, hats on), logo, pack art and room photos for docs/media.
from pathlib import Path
from PIL import Image
H = Path.home(); F = H/'Projects/summer-phone/promo/frames'; S = H/'Projects/summer-phone/store'; M = Path('docs/media')
# One hat per pet, never the same hat twice in a pack, no Halloween hats (event exclusives). Free pets go bare: hats come with a pack.
PETS = {
    'free': 'summer_none soot_none lab_none redpanda_none',
    'cat': 'lynx_trapper serval_flowers caracal_fez snowleopard_chullo sandcat_panama ocelot_pirate pallas_tam bobcat_cowboy '
           'siamese_crown ragdoll_bow mainecoon_viking bengal_propeller sphynx_beret '
           'tiger_party cheetah_cap jaguar_beanie british_deerstalker russianblue_bow2',
    'dog': 'corgi_party husky_beanie pug_chef dachshund_tyrolean dalmatian_tophat shiba_tenugui beagle_flatcap greyhound_moto '
           'wolf_wizard arcticfox_halo golden_bow2 poodle_beret bordercollie_cap chihuahua_crown bernese_cowboy '
           'pomeranian_flowers africanwilddog_bucket manedwolf_deerstalker',
    'backyard': 'raccoon_cap fox_bucket skunk_nonla possum_fila coati_viking squirrel_beret redsquirrel_tyrolean '
                'palmsquirrel_propeller chipmunk_chullo groundhog_flatcap prairiedog_bow '
                'ringtail_crown kinkajou_party genet_tophat grayfox_trapper kitfox_flowers',
}
def fit(im, w, h=None):
    im = im.copy(); im.thumbnail((w, h or w), Image.LANCZOS); return im
DOGS = 'lab corgi husky pug wolf dachshund dalmatian shiba beagle arcticfox greyhound golden poodle bordercollie chihuahua bernese pomeranian '\
       'africanwilddog manedwolf'.split()   # the dogs' own body: promo/dogs
SQ = {'squirrel': 'sit', 'redsquirrel': 'sit', 'palmsquirrel': 'sit', 'chipmunk': 'sit', 'groundhog': 'upright', 'prairiedog': 'upright'}  # promo/squirrels
for p in ' '.join(PETS.values()).split():
    name, hat = p.split('_')
    if name in DOGS: f = H/('Projects/summer-phone/promo/dogs/' + f'{name}_sit' + ('' if hat == 'none' else f'-{hat}') + '_0.png')
    elif name in SQ: f = H/f'Projects/summer-phone/promo/squirrels/{p}_{SQ[name]}_0.png'
    else: f = F/f'{p}_0.png'
    im = Image.open(f).convert('RGBA'); im = im.crop(im.getbbox())
    fit(im, 200).save(M/f'pets/{name}.webp', quality=85)
fit(Image.open(S/'icon-512.png'), 256).save(M/'app-icon.png')  # the brand mark is copied by hand from summer-phone promo/brand/out
# Hopper Pack (on sale since 1.5.96): the hoppers' own body, resting pose in a hat (promo/hoppers, pull_hoppers.sh)
HOP = 'bunny_grey_sit-beanie bunny_lop_sit-flowers bunny_dutch_sit-bow jackrabbit_sit-cowboy hare_sit-tyrolean frog_tree_squat-crown frog_pond_squat-nonla ' \
      'frog_dart_squat-propeller bullfrog_squat-viking toad_squat-fez roo_red_stand-panama roo_grey_stand-cap wallaby_stand-chullo quokka_stand-party ' \
      'hare_snowshoe_sit-trapper kangaroo_rat_sit-bucket jerboa_sit-beret springhare_sit-flatcap'.split()
for p in HOP:
    im = Image.open(H/f'Projects/summer-phone/promo/hoppers/{p}_0.png').convert('RGBA'); im = im.crop(im.getbbox())
    fit(im, 200).save(M/f'pets/{p.rsplit("_", 1)[0]}.webp', quality=85)
# Reptile Pack (on sale with the release after 1.5.104): resting pose in a hat (promo/reptiles, summer-phone promo/pull_reptiles.sh); a dozen covering every body, coiled snakes only (lying-out ones shrink to a line)
REP = 'leopardgecko-beanie crestedgecko-bow beardeddragon-crown bluetongue-cap greeniguana-panama veiledchameleon-flowers hermannstortoise-cowboy ' \
      'boxturtle-tophat americanalligator-viking gharial-fez cornsnake-party kingsnake-wizard'.split()
for p in REP:
    pet, hat = p.split('-')
    im = Image.open(H/f'Projects/summer-phone/promo/reptiles/{pet}_rest-{hat}_0.png').convert('RGBA'); im = im.crop(im.getbbox())
    fit(im, 200).save(M/f'pets/{pet}.webp', quality=85)
# Prehistoric Pack (Stay tuned with the release after 1.5.106): one look per animal, resting, bare (promo/prehistoric, summer-phone promo/pull_prehistoric.sh)
for pet in 'trex tri ste ank mam sab'.split():
    im = Image.open(H/f'Projects/summer-phone/promo/prehistoric/{pet}_rest_0.png').convert('RGBA'); im = im.crop(im.getbbox())
    fit(im, 200).save(M/f'pets/{pet}.webp', quality=85)
for p in ('cat_pack', 'dog_pack', 'backyard_pack', 'hopper_pack', 'reptile_pack', 'prehistoric_pack'): fit(Image.open(S/f'packs/{p}.png'), 360).save(M/f'{p}.webp', quality=85)
O = H/'Projects/sns-shorts/out/photos'
room = Image.open(O/'group_a_16x9.png').convert('RGB'); room = room.crop((0, int(room.height * .38), room.width, room.height))  # below its title
fit(room, 1600).save(M/'room.webp', quality=78)
fit(Image.open(O/'group_b_4x5.png').convert('RGB'), 800, 1000).save(M/'group.webp', quality=80)
