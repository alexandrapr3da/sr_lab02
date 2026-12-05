# Laborator 6 - Sisteme de Recomandare (Interacțiuni și Recomandări în Recombee)

1. **Generarea utilizatorilor și a interacțiunilor (`AddDetailView`):**
   - Au fost generați 20 de utilizatori (`user_001` – `user_020`), fiecare având câte 6 vizualizări asociate aleatoriu cu ID-uri valide (`isbn13`) din `books.csv` (120 de interacțiuni).
   - A fost creat un utilizator demonstrativ (`demo_user`) cu un istoric de 4 vizualizări pe cărți din genul *Fantasy* (seria *Harry Potter* / *The Hobbit*).
   - Utilizatorii au fost creați automat la trimiterea interacțiunilor folosind parametrul `cascade_create=True`.
   - Toate cele 124 de cereri `AddDetailView` au fost trimise optimizat în loturi prin `Batch`.

2. **Generarea recomandărilor (`RecommendItemsToUser`):**
   - S-a interogat motorul de recomandare Recombee pentru `demo_user` cu `return_properties=True`.

## Exemplu de Recomandări Obținute (`demo_user`)

**Cărți vizualizate de `demo_user`:**
9780007136582
9780007135653
9780007124015
9780007116263

Recomandari obtinute pentru 'demo_user':
------------------------------------------------------------
1. The Art of The Lord of the Rings - Gary Russell
   ID: 9780007191925 | Categorie: Costume | Rating: 4.52
2. The Lord of the Rings - J. R. R. Tolkien;Alan Lee
   ID: 9780395647417 | Categorie: Fiction | Rating: 0.0
3. The Lord of the Rings - J. R. R. Tolkien
   ID: 9780618153978 | Categorie: Fiction | Rating: 4.49
4. The Lord of the Rings Complete Visual Companion - Jude Fisher
   ID: 9780618510825 | Categorie: Fiction | Rating: 4.5
5. The Lord of the Rings - Brian Sibley
   ID: 9780618260225 | Categorie: Performing Arts | Rating: 4.46

# Laborator 3 - Sisteme de Recomandare (Popularea Catalogului în Recombee)

Acest repository conține rezolvarea pentru Laboratorul 3.

## Descrierea Procesului de Încărcare

Pentru acest pas am continuat utilizarea dataset-ului **[7k Books with Metadata](https://www.kaggle.com/datasets/dylanjcastillo/7k-books-with-metadata)**, preluat de pe platforma Kaggle.

Fișierul `books.csv` a fost parcurs și curățat folosind biblioteca Pandas, asigurând gestionarea corectă a valorilor lipsă înainte de trimitere. 

Ca identificator unic (`itemId`) pentru fiecare entitate, am folosit coloana **`isbn13`** (codul de bare internațional al cărții). Pentru a optimiza timpul de execuție, cărțile au fost trimise către API-ul Recombee folosind cereri de tip **Batch** (în loturi de câte 100 de produse).

Prin intermediul request-urilor `SetItemValues`, am mapat valorile din CSV pe următoarele proprietăți definite anterior în interfața Recombee:

* **`title`** (*String*): Titlul cărții.
* **`authors`** (*String*): Autorul sau autorii cărții.
* **`categories`** (*String*): Genul literar sau categoria din care face parte cartea.
* **`published_year`** (*Integer*): Anul în care a fost publicată ediția.
* **`average_rating`** (*Double*): Nota medie de evaluare oferită de cititori.
* **`num_pages`** (*Integer*): Numărul de pagini.
* **`description`** (*String*): Un scurt rezumat sau o descriere a cărții.

# Laborator 2 - Sisteme de Recomandare (Integrare Recombee)

Acest repository conține rezolvarea pentru Laboratorul 2.

## Descrierea Dataset-ului

Pentru acest proiect a fost ales dataset-ul **[7k Books with Metadata](https://www.kaggle.com/datasets/dylanjcastillo/7k-books-with-metadata)**, preluat de pe platforma Kaggle.

Fișierul `books.csv` conține metadate detaliate pentru aproximativ 7.000 de cărți.

Din totalul coloanelor disponibile, am selectat și definit următoarele proprietăți în interfața Recombee pentru entitățile de tip *Item*:

* **`title`** (*String*): Titlul cărții.
* **`authors`** (*String*): Autorul sau autorii cărții.
* **`categories`** (*String*): Genul literar sau categoria din care face parte cartea.
* **`published_year`** (*Integer*): Anul în care a fost publicată ediția.
* **`average_rating`** (*Double*): Nota medie de evaluare oferită de cititori.
* **`num_pages`** (*Integer*): Numărul de pagini.
* **`description`** (*String*): Un scurt rezumat sau o descriere a cărții.
