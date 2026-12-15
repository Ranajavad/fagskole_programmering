
# API-prosjekt – Dataanalyse

## 1. Om prosjektet

Dette prosjektet er utviklet som en del av programmeringsfaget ved Fagskolen i Viken.

Formålet er å hente, behandle og analysere data fra to forskjellige API-er ved hjelp av Python.

Prosjektet kombinerer geografiske data med informasjon om soloppgang, solnedgang og månen. Ved å bruke koordinater fra det første API-et som parametere i det andre API-et, viser prosjektet hvordan flere API-er kan brukes sammen.

Programmet bruker norske byer som utgangspunkt for analysene.

## 2. Funksjonalitet

Programmet kan:

- Hente geografiske koordinater for en norsk by.
- Hente informasjon om soloppgang og solnedgang.
- Hente informasjon om månefase og månebelysning.
- Analysere endringen i dagslengde gjennom september 2026.
- Finne dagen med høyest månebelysning i en periode på omtrent seks måneder.
- Demonstrere bruk av datetime, timedelta og ISO 8601.
- Håndtere flere typer feil fra API-ene.

Brukeren kan skrive inn en norsk by. Hvis ingen by oppgis, brukes Oslo som standardvalg.

## 3. API-er

Prosjektet bruker to API-er.

### OpenWeatherMap Geocoding API

OpenWeatherMap brukes til å finne geografiske koordinater basert på et bynavn.

API-dokumentasjon:
https://openweathermap.org/api

Eksempel på parametere:

| Parameter | Beskrivelse |
|---|---|
| q | Bynavn og landskode |
| limit | Maksimalt antall resultater |
| appid | Personlig API-nøkkel |

Eksempel på forespørsel:

```text
q=Oslo,NO
limit=1
appid=YOUR_API_KEY
```

API-et returnerer blant annet:

- Navn på byen
- Breddegrad (lat)
- Lengdegrad (lon)

Disse koordinatene brukes videre i Sunrise-Sunset API.

### Sunrise-Sunset API

Sunrise-Sunset API brukes til å hente sol- og måneinformasjon basert på geografiske koordinater og dato.

API-dokumentasjon:
https://sunrise-sunset.org/api

Eksempel på parametere:

| Parameter | Beskrivelse |
|---|---|
| lat | Breddegrad |
| lng | Lengdegrad |
| date_start | Startdato |
| date_end | Sluttdato |

API-et returnerer informasjon som:

- Dato
- Soloppgang
- Solnedgang
- Dagslengde
- Månefase
- Månebelysning
- Måneoppgang
- Månenedgang

Responsen behandles og konverteres til Python-objekter ved hjelp av dataclasses.

## 4. Hvordan API-ene brukes sammen

Prosjektet bruker en kjede med to API-kall:

1. Brukeren skriver inn et bynavn.
2. OpenWeatherMap Geocoding API finner byens breddegrad og lengdegrad.
3. Python-programmet henter koordinatene fra API-responsen.
4. Koordinatene sendes som parametere til Sunrise-Sunset API.
5. Sunrise-Sunset API returnerer sol- og måneinformasjon.
6. Programmet behandler og analyserer resultatene.

Dette viser hvordan data fra ett API kan brukes som input til et annet API.

## 5. Prosjektstruktur

```text
fagskole_programmering/
│
├── arbeidskrav1/
│   ├── api_base.py
│   ├── data_models.py
│   ├── open_weather_map_api.py
│   ├── openweathermap_api.py
│   └── sunrise_sunset_api.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. Klasser og objektorientert programmering

Prosjektet bruker objektorientert programmering for å organisere API-kommunikasjonen og dataene.

### ApiBase

`ApiBase` er en abstrakt baseklasse.

Den inneholder den konkrete metoden `getrequest()`, som utfører API-forespørsler og håndterer feil.

Den abstrakte metoden `getresults()` må implementeres av klassene som arver fra `ApiBase`.

### OpenWeatherMapApi

Denne klassen arver fra `ApiBase`.

Den henter geografiske data fra OpenWeatherMap og konverterer responsen til et `GeoData`-objekt.

### SunriseSunsetApi

Denne klassen arver fra `ApiBase`.

Den henter sol- og måneinformasjon og konverterer responsen til en liste med `SunData`-objekter.

### GeoData og SunData

Disse klassene er dataclasses som representerer dataene fra API-ene.

De gjør det enklere å organisere og arbeide med informasjonen i Python.

## 7. Installasjon

Prosjektet krever Python 3 og internettforbindelse.

### Opprett virtuelt miljø

Åpne terminalen i prosjektmappen og kjør:

```bash
python -m venv .venv
```

### Aktiver virtuelt miljø

Windows:

```bash
.venv\Scripts\activate
```

### Installer avhengigheter

```bash
pip install -r requirements.txt
```

## 8. API-nøkkel

OpenWeatherMap krever en personlig API-nøkkel.

For å skaffe en nøkkel:

1. Gå til https://openweathermap.org/
2. Opprett en konto.
3. Logg inn.
4. Finn API Keys i kontoen din.
5. Opprett eller kopier en API-nøkkel.

Prosjektet bruker Keyring for å lagre nøkkelen lokalt.

Lagre nøkkelen ved å kjøre:

```bash
python -m keyring set openweathermap api-key
```

Skriv inn din egen API-nøkkel når terminalen ber om det.

Programmet henter nøkkelen automatisk fra Keyring.

API-nøkkelen skal aldri skrives direkte inn i kildekoden eller lastes opp til GitHub.

Sunrise-Sunset API krever ikke API-nøkkel.

## 9. Hvordan kjøre programmet

Kontroller at:

- Det virtuelle miljøet er aktivert.
- Avhengighetene er installert.
- OpenWeatherMap API-nøkkelen er lagret i Keyring.

Kjør deretter:

```bash
python arbeidskrav1/open_weather_map_api.py
```

Programmet spør etter en norsk by.

Hvis du trykker Enter uten å skrive inn en by, brukes Oslo.

## 10. Feilhåndtering

Programmet har feilhåndtering for flere situasjoner.

Eksempler:

- Manglende API-nøkkel.
- Feil API-nøkkel.
- Ugyldig bynavn.
- Manglende data fra API-et.
- Ugyldig JSON-respons.
- Manglende internettforbindelse.
- Timeout ved API-forespørsler.
- API rate limit.
- Ugyldig responsformat.

Feil håndteres med try/except, validering og forståelige feilmeldinger.

## 11. Begrensninger

Programmet er avhengig av at de eksterne API-ene er tilgjengelige.

Resultatene kan derfor påvirkes av:

- Nettverkstilkobling.
- API-tilgjengelighet.
- API-enes bruksgrenser.
- Gyldigheten til API-nøkkelen.
- Hvilke datoer og data API-ene tilbyr.

OpenWeatherMap krever en API-nøkkel, mens Sunrise-Sunset API ikke krever autentisering.

## 12. Mulige videreutviklinger

Prosjektet kan videreutvikles ved å:

- Legge til flere land og byer.
- La brukeren velge analyseperiode.
- Visualisere dagslengde og månebelysning i grafer.
- Lagre API-resultater lokalt.
- Lage et grafisk brukergrensesnitt.
- Legge til automatiserte tester.

## 13. Bruk av KI

ChatGPT har blitt brukt som et støtteverktøy under arbeidet med prosjektet.

KI har blant annet blitt brukt til å forstå objektorientert programmering, arv, abstrakte klasser, dataclasses, type hints og feilhåndtering.

KI har også blitt brukt til å diskutere kodeforbedringer og strukturering av prosjektet.

Eksempler på spørsmål:

- Hva er forskjellen på en klasse og en funksjon?
- Hva er en abstrakt klasse?
- Hvordan fungerer arv i Python?
- Hva gjør `super().__init__()`?
- Hva er dataclasses?
- Hvordan håndterer man API-feil?
- Hvordan kan man validere JSON-data?

All kode og alle løsninger skal gjennomgås og forstås før innlevering.
