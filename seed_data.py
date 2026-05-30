import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'recipehub.settings')
django.setup()

from django.contrib.auth.models import User
from recipes.models import Category, Recipe
from django.utils.text import slugify

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@recipehub.id', 'admin123')
    print("Superuser created: admin / admin123")

# Create categories
categories_data = [
    {'name': 'Makanan Indonesia', 'icon': 'bi-basket2', 'desc': 'Masakan tradisional nusantara'},
    {'name': 'Dessert', 'icon': 'bi-cake2', 'desc': 'Kue dan makanan manis'},
    {'name': 'Minuman', 'icon': 'bi-cup-hot', 'desc': 'Minuman segar dan hangat'},
    {'name': 'Seafood', 'icon': 'bi-fish', 'desc': 'Olahan ikan dan makanan laut'},
    {'name': 'Healthy Food', 'icon': 'bi-heart-pulse', 'desc': 'Makanan sehat bergizi'},
    {'name': 'Street Food', 'icon': 'bi-fire', 'desc': 'Jajanan pinggir jalan favorit'},
]

cats = {}
for d in categories_data:
    slug = slugify(d['name'])
    cat, created = Category.objects.get_or_create(
        slug=slug,
        defaults={'name': d['name'], 'icon': d['icon'], 'description': d['desc']}
    )
    cats[d['name']] = cat
    if created:
        print(f"  Category created: {d['name']}")

# Create sample recipes
recipes_data = [
    {
        'name': 'Rendang Sapi',
        'category': 'Makanan Indonesia',
        'description': 'Rendang adalah masakan daging sapi yang dimasak dengan santan dan rempah-rempah pilihan. Salah satu masakan terenak di dunia!',
        'ingredients': '500g daging sapi\n400ml santan kental\n3 batang serai\n4 lembar daun jeruk\n2 lembar daun salam\n3 sdm bumbu rendang\n1 sdt garam\n1 sdt gula merah',
        'steps': 'Potong daging sapi ukuran sedang, cuci bersih\nHaluskan bumbu rendang atau gunakan bumbu siap pakai\nTumis bumbu halus hingga harum\nMasukkan daging, aduk rata dengan bumbu\nTuangkan santan, masak dengan api sedang\nMasukkan serai, daun jeruk, dan daun salam\nMasak hingga santan menyusut dan daging empuk\nAduk terus hingga rendang kering kecoklatan',
        'cooking_time': 120, 'servings': 6, 'difficulty': 'hard', 'is_popular': True,
    },
    {
        'name': 'Nasi Goreng Spesial',
        'category': 'Makanan Indonesia',
        'description': 'Nasi goreng adalah hidangan nasi yang digoreng dengan bumbu khas dan berbagai topping lezat. Mudah dibuat dan selalu mengenyangkan.',
        'ingredients': '2 piring nasi putih\n2 butir telur\n3 siung bawang putih\n5 siung bawang merah\n2 sdm kecap manis\n1 sdm saus tiram\n1/2 sdt garam\n1/4 sdt merica\n2 sdm minyak goreng\nDaun bawang secukupnya',
        'steps': 'Haluskan bawang merah dan bawang putih\nPanaskan minyak, tumis bumbu halus hingga harum\nMasukkan nasi, aduk rata\nTambahkan kecap, saus tiram, garam dan merica\nBuat ruang di tengah, masukkan telur, orak-arik\nCampurkan telur dengan nasi, aduk rata\nTaburi daun bawang, sajikan panas',
        'cooking_time': 20, 'servings': 2, 'difficulty': 'easy', 'is_popular': True,
    },
    {
        'name': 'Soto Ayam Lamongan',
        'category': 'Makanan Indonesia',
        'description': 'Soto ayam bening khas Lamongan dengan kuah kuning yang gurih, disajikan dengan berbagai pelengkap yang menggugah selera.',
        'ingredients': '1 ekor ayam kampung\n2L air\n3 batang serai\n4 lembar daun jeruk\n2 lembar daun salam\n5 siung bawang putih\n8 siung bawang merah\n2 ruas jahe\n1 ruas kunyit\nGaram dan merica secukupnya',
        'steps': 'Rebus ayam dengan air, buang buih yang muncul\nHaluskan bawang putih, bawang merah, jahe, kunyit\nTumis bumbu hingga harum, masukkan ke kaldu\nTambahkan serai, daun jeruk, daun salam\nMasak hingga ayam empuk sekitar 45 menit\nAmbil ayam, suwir-suwir dagingnya\nSajikan kuah dengan ayam suwir dan pelengkap',
        'cooking_time': 60, 'servings': 6, 'difficulty': 'medium', 'is_popular': True,
    },
    {
        'name': 'Es Teh Manis Segar',
        'category': 'Minuman',
        'description': 'Minuman klasik Indonesia yang menyegarkan. Cocok dinikmati di hari panas bersama keluarga.',
        'ingredients': '4 kantong teh celup\n500ml air panas\n4 sdm gula pasir\nEs batu secukupnya\nIrisan lemon (opsional)',
        'steps': 'Seduh teh dengan air panas\nTambahkan gula, aduk hingga larut\nDinginkan di kulkas\nSajikan dengan es batu',
        'cooking_time': 10, 'servings': 2, 'difficulty': 'easy', 'is_popular': False,
    },
    {
        'name': 'Cheesecake Matcha',
        'category': 'Dessert',
        'description': 'Perpaduan sempurna antara kelembuatan cheesecake dengan aroma matcha yang khas. Dessert premium untuk momen spesial.',
        'ingredients': '250g cream cheese\n100ml krim kental\n3 sdm tepung matcha\n100g gula pasir\n3 butir telur\n150g biskuit oreo\n50g mentega leleh',
        'steps': 'Hancurkan biskuit, campurkan dengan mentega\nPadatkan di dasar loyang, dinginkan\nKocok cream cheese dan gula hingga lembut\nMasukkan telur satu per satu, kocok rata\nTambahkan tepung matcha, aduk rata\nTuang ke loyang\nPanggang bain marie 160°C selama 50 menit',
        'cooking_time': 70, 'servings': 8, 'difficulty': 'hard', 'is_popular': True,
    },
    {
        'name': 'Ikan Bakar Madu',
        'category': 'Seafood',
        'description': 'Ikan segar yang dibakar dengan bumbu madu dan kecap. Harum, manis, dan gurih. Sempurna disajikan dengan nasi panas.',
        'ingredients': '2 ekor ikan gurame\n3 sdm madu\n2 sdm kecap manis\n2 siung bawang putih\n1 ruas jahe\nGaram dan merica\n1 buah jeruk nipis',
        'steps': 'Bersihkan ikan, beri irisan di badan ikan\nMarinade dengan perasan jeruk, garam, merica\nDiamkan 15 menit\nCampurkan madu, kecap, bawang putih, jahe\nOleskan bumbu ke ikan\nBakar di atas bara api sambil dioles bumbu\nBakar hingga matang sekitar 20 menit',
        'cooking_time': 40, 'servings': 4, 'difficulty': 'medium', 'is_popular': True,
    },
    {
        'name': 'Salad Buah Yogurt',
        'category': 'Healthy Food',
        'description': 'Salad buah segar dengan saus yogurt yang menyegarkan. Sehat, bergizi, dan mudah dibuat.',
        'ingredients': '200g yogurt plain\n1 buah mangga\n1 buah apel\n1 cangkir stroberi\n100g anggur\n1 sdm madu\n1 sdm perasan lemon',
        'steps': 'Potong semua buah ukuran dadu\nCampurkan yogurt dengan madu dan lemon\nTuang dressing ke buah\nAduk perlahan, sajikan dingin',
        'cooking_time': 15, 'servings': 3, 'difficulty': 'easy', 'is_popular': False,
    },
    {
        'name': 'Bakso Kuah Spesial',
        'category': 'Street Food',
        'description': 'Bakso kenyal dalam kuah kaldu sapi yang gurih. Jajanan favorit semua kalangan yang tak pernah membosankan.',
        'ingredients': '500g daging sapi giling\n200g tepung tapioka\n2 siung bawang putih\nGaram dan merica\n1,5L kaldu sapi\nDaun bawang dan seledri',
        'steps': 'Haluskan bawang putih, campur dengan daging\nTambahkan tepung tapioka, garam, merica\nUleni hingga kalis\nBentuk bulat menggunakan tangan\nRebus dalam air mendidih hingga mengapung\nPindahkan ke kaldu sapi yang sudah dibumbui\nSajikan panas dengan mie dan sayur',
        'cooking_time': 45, 'servings': 5, 'difficulty': 'medium', 'is_popular': True,
    },
]

for d in recipes_data:
    slug = slugify(d['name'])
    cat = cats.get(d['category'])
    r, created = Recipe.objects.get_or_create(
        slug=slug,
        defaults={
            'name': d['name'], 'category': cat,
            'description': d['description'],
            'ingredients': d['ingredients'],
            'steps': d['steps'],
            'cooking_time': d['cooking_time'],
            'servings': d['servings'],
            'difficulty': d['difficulty'],
            'is_popular': d['is_popular'],
        }
    )
    if created:
        print(f"  Recipe created: {d['name']}")

print("\nSeed complete!")
print("Admin credentials: admin / admin123")
