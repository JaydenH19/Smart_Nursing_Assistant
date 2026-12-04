# Smart_Nursing_Assistant

Smart Nursing Assistant

Gegevens student

Naam: Jayden Herbrink Studentnummer: 97096023

Wat ga ik bouwen?

Ik ga samen met mijn medestudent Luca van de Laar een kleine webapplicatie maken die verpleegkundigen helpt bepalen welke patiënt het eerst aandacht nodig heeft. De verpleegkundige voert de metingen van een patiënt in, zoals hartslag, temperatuur, zuurstofsaturatie en bloeddruk. Een machine learning model berekent daarna een risicoscore. Een dashboard toont de patiënten gesorteerd op die score.

Luca bouwt de backend (in Go) en API, de database, de webinterface en de serveromgeving. Ik ben verantwoordelijk voor het onderzoek en het machine learning gedeelte:

onderzoeken hoe verpleegkundigen patiënten nu prioriteren;
de kenmerken (features) kiezen en onderbouwen;
het model trainen en evalueren;
uitleggen welke overwegingen er in de zorg zijn.

Het model geeft een getal van 0 tot 1, een categorie (laag, midden of hoog) en een korte reden met de belangrijkste metingen. Ik lever het model op als JSON-bestand met de gewichten van het model, met een duidelijke afspraak over de invoer en uitvoer, zodat Luca het in zijn Go-backend kan gebruiken. Ik beheer ook de repository en het Kanban-bord.

Waarom wil ik dit maken?

Ik wil leren hoe je een machine learning model van begin tot eind maakt: van data kiezen en voorbereiden tot trainen, testen en opleveren. Ik wil ook oefenen met samenwerken in een team, met afspraken, overleg en elkaars werk beoordelen. Daarnaast vind ik het een betekenisvol onderwerp, omdat software hier verpleegkundigen kan ondersteunen bij een belangrijke afweging. Ik gebruik dit project ook om bewijsstukken voor mijn portfolio te maken.

Randvoorwaarden

Dit project gebruikt geen echte patiëntgegevens, omdat dat onder de AVG valt. Ik gebruik een openbare, synthetische dataset en de applicatie bevat alleen verzonnen patiënten. Ik verzamel zo min mogelijk gegevens.

Ik werk samen met Luca. Ons project hangt af van de afspraken die we samen maken over de invoer en uitvoer van het model en over de planning. Die afspraken leggen we vast in een afsprakenlijst.

Maatschappelijke impact

Een goed model kan verpleegkundigen helpen om sneller te zien welke patiënt het meeste risico loopt. Het risico is dat een model fouten maakt. Een gemiste ernstige patiënt is erger dan een vals alarm. Het model kan ook beter of slechter werken voor bepaalde groepen, omdat de data beperkt is. Daarom moet de verpleegkundige altijd zelf beslissen. Het model ondersteunt en vervangt niemand.

Wettelijke impact

Voor dit schoolproject is de AVG het belangrijkste wettelijke kader. Software die zorgbeslissingen ondersteunt kan in de praktijk onder wetgeving voor medische hulpmiddelen vallen. Mijn project is een schoolprototype en niet bedoeld voor gebruik bij echte patiënten.

Bron Link naar de dataset die ik gebruik

Ik gebruik de dataset Synthetic NEWS Data uit het R-pakket NHSRdatasets (versie 1.0.0). De data is synthetisch en heeft de licentie CC0, dus het gebruik is vrij. Ik vermeld de bron toch. De broncode van het pakket staat op GitHub.

Begin- en einddatum

Startdatum: 20 november 2026 Einddatum: 30 januari 2027 (eindevaluatie)

Leerdoelen

Mijn leerdoelen voor dit project zijn: Onderzoek doen naar een werkveld en dat vertalen naar keuzes in software Een machine learning model trainen en evalueren, en uitleggen waarom ik die meetmethode kies Samenwerken met afspraken, overleg en feedback, en dat vastleggen Werken met branches, pull requests en duidelijke commitberichten Software testen met geautomatiseerde tests

Motiverende quote: [kies zelf een quote]

Werkprocessen

B1-K1-W1 Stemt opdracht af, plant werkzaamheden en bewaakt de voortgang B1-K1-W2 Maakt een technisch ontwerp voor software B1-K1-W3 Realiseert (onderdelen van) software B1-K1-W4 Test software B1-K1-W5 Doet verbetervoorstellen voor de software B1-K2-W1 Werkt samen in een projectteam B1-K2-W3 Evalueert de samenwerking
