from html import escape as e
D="$7.99"
cold=[("The Sicily",D,"Fresh mozzarella, spinach, roasted red peppers, tomatoes & City Sauce"),
("The Chicago",D,"Bacon, lettuce, tomato & mayo"),
("The New Yorker",D,"Piled-high thin-sliced corned beef with mustard on fresh rye (full size +$3.00)"),
("The Berlin",D,"Smoked turkey, bacon, cheddar, mayo, lettuce & tomatoes on a fresh pretzel bun"),
("The Indy",D,"Roast beef, bacon, cheddar, garlic mayo, lettuce & tomatoes"),
("The Washington D.C.",D,"Ham, turkey, American cheese, garlic mayo, spinach & onions on a pretzel bun"),
("The Vegas",D,"Sliced deli chicken breast, Swiss, garlic mayo, spinach, tomatoes & onions"),
("The Palermo",D,"Ham, Genoa salami, pepperoni, provolone, City Sauce, lettuce, tomato & onion"),
("The Crown Point",D,"Roast beef, smoked turkey, Swiss, lettuce, tomatoes, mayo & City Sauce"),
("The Warsaw",D,"Polish ham, American cheese, lettuce, tomatoes & mayo"),
("The Athens",D,"Ham, salami, feta, mild banana peppers, tomatoes, onions & City Sauce"),
("The Rome",D,"Mortadella, hot capicola, Genoa salami, provolone, lettuce, tomatoes & City Sauce"),
("The Wakefield",D,"Homemade chicken salad with toasted almonds, lettuce & tomatoes"),
("The Saratoga",D,"Polish ham, smoked turkey, bacon, garlic mayo, provolone, lettuce & tomatoes"),
("The Austin",D,"Double deli-style chicken breast, provolone, BBQ sauce, onions & mild banana peppers"),
("The Phoenix",D,"Deli-style chicken breast, bacon, provolone, garlic mayo, lettuce, tomatoes & onions"),
("The San Diego",D,"Deli-style chicken breast, Swiss, mayo, lettuce, tomatoes & onions on a pretzel bun"),
("The Dallas",D,"Double deli-style roast beef, provolone, BBQ sauce, onions & mild banana peppers"),
("The DeParma","$9.49","Thin-sliced prosciutto, fresh mozzarella, spinach, roasted red peppers & City Sauce"),
("The Venice","$9.49","Prosciutto, mortadella, salami, Italian dressing, provolone, lettuce, tomatoes & onion")]
hot=[("The Windy City",D,"Hot Italian beef on a toasted French roll with pepperoncini, banana peppers or hot giardiniera (add provolone +50¢)"),
("The Houston",D,"Italian beef on a toasted French roll with BBQ sauce, provolone & red onions"),
("The Gary, IN (Millworker)",D,"Double roast beef, American cheese, mayo, lettuce, tomatoes & onions, grilled on rye"),
("The Jersey Panini",D,"Genoa salami, hot capicola, pepperoni, provolone, City Sauce, lettuce & tomato"),
("The Philly Panini",D,"Double roast beef, provolone, red onions, banana peppers & garlic mayo"),
("The Omaha",D,"Thin-sliced corned beef, Swiss, sauerkraut & Thousand Island on rye"),
("The Alpine Valley","$4.99","Grilled American & cheddar on Texas toast. With a bowl of soup: $7.99")]
salads=[("Greek",D,"Tomatoes, cucumbers, onion, pepperoncini, feta, olives, oregano & mild banana peppers"),
("Chef",D,"Smoked turkey, Polish ham, cheddar & Swiss, egg, tomatoes & cucumbers"),
("Chicken Caesar",D,""),
("House","$5.99","Tomatoes, cucumbers, onion & pepperoncini")]
import os,re
BASE='/home/user/robloxgame/website/sandwich-city/'
def photo(n):
    slug=re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-')
    for ext in ('jpg','jpeg','png','webp'):
        if os.path.exists(f'{BASE}photos/{slug}.{ext}'):
            return f'<img class="thumb" src="photos/{slug}.{ext}" alt="{e(n)} sandwich" loading="lazy">'
    return ''
def slot(name,alt,cls='slot'):
    for ext in ('jpg','jpeg','png','webp'):
        if os.path.exists(f'{BASE}photos/{name}.{ext}'):
            return f'<img class="{cls}" src="photos/{name}.{ext}" alt="{alt}" loading="lazy">'
    return ''
def items(l):
    return "\n".join(f'<li>{photo(n)}<div class="row"><span class="name">{e(n)}</span><span class="dots"></span><span class="price">{p}</span></div>'+(f'<p>{e(d)}</p>' if d else '')+'</li>' for n,p,d in l)
HERO=' style="background-image:linear-gradient(rgba(60,10,10,.7),rgba(60,10,10,.7)),url(photos/hero.jpg);background-size:cover;background-position:center"' if os.path.exists(BASE+'photos/hero.jpg') else ''
html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sandwich City | Deli Sandwiches in Crown Point, Indiana</title>
<meta name="description" content="Old-school deli with a twist in Crown Point, Indiana. Fresh-baked French bread, premium meats and cheeses, homemade soups, and catering. Call 219-661-1700.">
<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Restaurant","name":"Sandwich City","servesCuisine":"Deli","telephone":"+1-219-661-1700","faxNumber":"+1-219-661-4300","address":{{"@type":"PostalAddress","streetAddress":"1441 E. Summit Plaza","addressLocality":"Crown Point","addressRegion":"IN"}},"openingHours":"Mo-Sa 09:00-18:00"}}
</script>
</head>
<body>
<header class="site-header">
  <a class="brand" href="#top">Sandwich City</a>
  <nav>
    <a href="#menu">Menu</a><a href="#about">About</a><a href="#catering">Catering</a><a href="#visit">Visit</a>
  </nav>
  <a class="btn btn-small" href="tel:+12196611700">Call 219.661.1700</a>
</header>

<main id="top">
<section class="hero"{HERO}>
  <div class="hero-inner">
    <p class="eyebrow">Old-school deli with a twist &bull; Crown Point, Indiana</p>
    <h1>Sandwiches that make you say <em>WOW!</em></h1>
    <p class="lead">Premium meats and cheeses on French bread baked fresh every morning. Most sandwiches are $7.99.</p>
    <div class="actions">
      <a class="btn" href="tel:+12196611700">Call in your order</a>
      <a class="btn btn-outline" href="#menu">See the menu</a>
    </div>
  </div>
</section>

<section class="infobar">
  <div><strong>Address</strong><span>1441 E. Summit Plaza, Crown Point, IN</span></div>
  <div><strong>Hours</strong><span>Mon&ndash;Sat, 9:00 a.m. &ndash; 6:00 p.m.</span></div>
  <div><strong>Phone</strong><span><a href="tel:+12196611700">219.661.1700</a></span></div>
  <div><strong>Fax your order</strong><span>219.661.4300</span></div>
</section>

<section id="about" class="section">
  <h2>About Sandwich City</h2>
  <p>Sandwich City / Olympic Imported Foods is an &ldquo;Old School Deli with a Twist&rdquo; &mdash; two businesses under one roof. We use premium meats and cheeses on fresh-baked French baguette bread, baked every morning, with fresh toppings cut daily.</p>
  {slot('about','The Sandwich City team behind the counter')}
  <p>Choose from gourmet sandwiches and hot paninis, fresh-made soups (homemade lemon rice and chili daily, plus two more), fresh salads, sides, and homemade cookies, brownies, baklava and cheesecakes. We don&rsquo;t do much advertising, because our food does that for us.</p>
</section>

<section class="section deal">
  <div class="deal-box">
    {slot('combo','A sandwich with chips and a pop')}
    <h2>Combo special</h2>
    <p>Add chips &amp; a pop to any sandwich for only <strong>$1 more</strong>.</p>
    <div class="two">
      <div><h3>Chips &mdash; $1.25</h3><p>Regular Lays &bull; BBQ Doritos &bull; Cheddar Sun Chips</p></div>
      <div><h3>Pop &mdash; $1.00</h3><p>Coke &bull; Diet Coke &bull; Pepsi &bull; Diet Pepsi &bull; Dr Pepper &bull; Root beer &bull; Sprite &bull; Brisk Tea &bull; Bottled water</p></div>
    </div>
  </div>
</section>

<section id="menu" class="section">
  <h2>Menu</h2>
  <p class="note">Freshly made to order on an 8&Prime; French roll. Other breads: wheat, rye or pretzel bun. Extra meat $2.00 &bull; Extra cheese $1.50.</p>
  <p class="note"><strong>Half &amp; half:</strong> half a sandwich and a bowl of soup for $7.99 (choose Sicily, Chicago, New Yorker, Vegas, Warsaw, Wakefield, Austin or Dallas) &mdash; or a half salad (Chef, Greek or House).</p>

  <h3 class="cat">Specialty sandwiches</h3>
  <ul class="menu">
{items(cold)}
  </ul>

  <h3 class="cat">Hot sandwiches &amp; paninis</h3>
  <ul class="menu">
{items(hot)}
  </ul>

  <h3 class="cat">Salads</h3>
  <p class="note">Dressings: Greek, ranch, French, honey mustard, Thousand Island.</p>
  <ul class="menu">
{items(salads)}
  </ul>

  <h3 class="cat">Soups &amp; sides</h3>
  <ul class="menu">
    <li><div class="row"><span class="name">Soup of the day</span><span class="dots"></span><span class="price">$3.99 / bowl</span></div><p>Homemade lemon rice served daily, plus other soups of the day</p></li>
    <li><div class="row"><span class="name">Chili</span><span class="dots"></span><span class="price">$4.50</span></div></li>
    <li><div class="row"><span class="name">Quart of soup</span><span class="dots"></span><span class="price">$8.99</span></div></li>
    <li><div class="row"><span class="name">Sides</span><span class="dots"></span><span class="price">$1.99</span></div><p>Potato salad, macaroni salad, coleslaw, Greek pasta salad</p></li>
  </ul>
</section>

<section id="catering" class="section section-alt">
  <h2>Catering</h2>
  {slot('catering','Sandwich party platter')}
  <p>Party platters, bagged lunches and office lunches. We offer dine-in, carry-out, and delivery to local businesses from 11&ndash;2 ($15 minimum).</p>
  <div class="actions"><a class="btn" href="tel:+12196611700">Call to order catering</a></div>
</section>

<section id="visit" class="section">
  <h2>Visit us</h2>
  {slot('storefront','Sandwich City storefront on E. Summit Plaza')}
  <div class="two">
    <div>
      <p><strong>1441 E. Summit Plaza</strong><br>Crown Point, Indiana</p>
      <p><strong>Mon&ndash;Sat</strong> 9:00 a.m. &ndash; 6:00 p.m.<br>Closed Sunday</p>
      <p>Phone: <a href="tel:+12196611700">219.661.1700</a><br>Fax orders: 219.661.4300</p>
      <p><a href="https://www.google.com/maps/search/?api=1&query=1441+E+Summit+Plaza+Crown+Point+Indiana" target="_blank" rel="noopener">Get directions</a></p>
    </div>
    <iframe class="map" title="Map to Sandwich City" loading="lazy" src="https://www.google.com/maps?q=1441+E+Summit+Plaza+Crown+Point+Indiana&amp;output=embed"></iframe>
  </div>
</section>
</main>

<footer class="site-footer"><p>&copy; <span id="y">2026</span> Sandwich City / Olympic Imported Foods. All rights reserved.</p></footer>
<script>document.getElementById('y').textContent=new Date().getFullYear();</script>
</body>
</html>
'''
open('/home/user/robloxgame/website/sandwich-city/index.html','w').write(html)
