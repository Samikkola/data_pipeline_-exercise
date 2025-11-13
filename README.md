[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/yYSwhwh8)
# Soveltava oppimistehtävä

Tehtävän osiot (max. pisteet):

## 1. Data (4 pistettä)

Etsi ja käytä avointa API:a tai datasettiä (esim. säätiedot, valuuttakurssit, osakekurssit) aiheesta, joka kiinnostaa sinua.


## 2. Datan muokkaus (6 pistettä)

Rikasta dataa:

Lisää tietoa toisesta ulkoisesta lähteestä (API tai datasetti), tai luo uusia laskettuja muuttujia (esim. keskiarvot, trendit, jakaumat).

Tee tarvittavat muokkaus- ja siivousoperaatiot. Tarkista mahdolliset ongelmat, kuten tyhjät arvot, duplikaatit jne.


## 3. Tallennus SQLite-tietokantaan (6 pistettä)

Suunnittele sopivat taulut ja relaatiot.

Luo SQLite-tietokanta ja tallenna data sinne. Tällä kertaa riittää käyttää sqlalchemy-kirjastoa ja ORM:ää, alembic vapaavalintainen.

Varmista, että tietokanta tukee kaikkea visualisointiin tarvittavaa dataa.
 

## 4. Visualisointi Dash/Plotlyllä (12 pistettä)

Rakenna Dash-sovellus, joka:
- Hakee dataa SQLite-tietokannasta,
- esittää sen interaktiivisesti käyttäjälle,
- sisältää vähintään yhden graafisen esityksen (viiva-, pylväs- tai karttakaavio), sekä
- sisältää interaktiivisia ominaisuuksia, kuten datan suodattamisen, lajittelun tai muokkaamiseen.
 

## 5. Modulaarisuus ja pakettien käyttö (4 pistettä)

Organisoi koodi funktioilla ja erillisillä Python-moduuleilla/paketeilla. Oikea tapa käyttää standardikirjastoja ja kolmannen osapuolen paketteja (esim. requests, pandas, sqlite3, plotly/dash).


## 6. Virtuaaliympäristö (2 pistettä)

Luo ja käytä virtuaaliympäristöä projektissa. Lisää requirements.txt-tiedosto, jossa on kaikki riippuvuudet.
 

## 7. Testit (2 pistettä)

Tee pytestille testit johonkin sovelluksesi osaan, esimerkiksi moduuliin.


## 8. Dokumentointi (4 pistettä)

Kirjoita raportti, jossa dokumentoit ratkaisusi:
- Selitä mitä teit ja miksi jokaisessa vaiheessa,
- Kerro datalähteistä, muunnosmenetelmistä, tietokannan rakenteesta, visualisointivalinnoista jne.
