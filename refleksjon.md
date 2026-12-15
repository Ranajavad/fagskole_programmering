# Personlig refleksjon – Programmeringsprosjekt

## 1. Hva har jeg lært gjennom prosjektet?

Gjennom dette prosjektet har jeg fått bedre forståelse for hvordan Python kan brukes til å hente, behandle og presentere data fra eksterne API-er. Jeg har særlig lært hvordan man kan kombinere flere API-er for å hente ulike typer informasjon og bruke resultatene fra ett API som grunnlag for forespørsler til et annet.

Jeg har også fått mer erfaring med objektorientert programmering, blant annet klasser, arv, abstrakte klasser og dataclasses. Tidligere hadde jeg mindre erfaring med hvordan disse konseptene kan brukes sammen i et større program. Gjennom prosjektet har jeg forstått bedre hvordan man kan dele opp koden i separate moduler og gjøre den mer oversiktlig og gjenbrukbar.

I tillegg har jeg fått bedre forståelse for hvordan API-er kommuniserer gjennom HTTP-forespørsler, JSON-data og parametere.

## 2. Hvilke utfordringer møtte jeg?

En av utfordringene var å få de to API-ene til å fungere sammen. Programmet måtte først hente geografiske koordinater fra OpenWeatherMap og deretter bruke breddegrad og lengdegrad i forespørselen til Sunrise-Sunset API.

Jeg måtte også arbeide med feilhåndtering. Det var viktig at programmet kunne håndtere situasjoner der en bruker skriver inn ugyldige data, API-et ikke finner en lokasjon, eller forespørselen mislykkes.

En annen utfordring var å håndtere API-nøkkelen på en sikker måte. Jeg lærte å bruke Python Keyring i stedet for å skrive API-nøkkelen direkte i kildekoden.

Gjennom testing oppdaget jeg også at API-et kunne returnere en lokasjon som ikke var i Norge. Dette løste jeg ved å kontrollere landkoden i API-responsen før koordinatene ble brukt videre.

## 3. Hvordan har jeg jobbet med å løse utfordringene?

Jeg har jobbet stegvis med prosjektet ved å dele opp funksjonaliteten i flere Python-filer. På denne måten ble det enklere å forstå hva de ulike klassene og funksjonene hadde ansvar for.

Jeg har testet programmet med forskjellige bynavn, både gyldige og ugyldige, for å kontrollere at inputvalideringen og feilhåndteringen fungerer.

Jeg har også brukt terminalen til å installere nødvendige biblioteker, kontrollere avhengigheter og teste at Python-filene kan kompileres uten syntaksfeil.

Underveis har jeg brukt dokumentasjon og digitale hjelpemidler, inkludert KI, til å forstå konsepter, finne feil og forbedre koden. Jeg har brukt dette som støtte i læringsprosessen, samtidig som jeg har jobbet med å forstå hvordan løsningene fungerer.

## 4. Hva er jeg mest fornøyd med?

Jeg er mest fornøyd med at jeg har fått to forskjellige API-er til å kommunisere gjennom ett samlet program. Programmet kan hente koordinater for en norsk by og bruke disse til å hente informasjon om soloppgang, solnedgang, dagslys og månefaser.

Jeg er også fornøyd med at jeg har klart å strukturere prosjektet i flere moduler, implementere en abstrakt basisklasse og bruke dataclasses til å organisere dataene.

Det har vært lærerikt å gå fra mindre kodeoppgaver til å utvikle et program der flere konsepter fra programmering brukes sammen.

## 5. Hva ville jeg forbedret dersom jeg skulle videreutvikle prosjektet?

Dersom jeg skulle videreutviklet prosjektet, ville jeg først gjort brukergrensesnittet mer brukervennlig. Jeg kunne for eksempel laget en enkel grafisk løsning der brukeren kan velge by og dato.

Jeg ville også vurdert å legge til flere analyser og visualiseringer av dagslys og månefaser over lengre tidsperioder.

En annen forbedring ville vært å skrive flere automatiserte tester for å kontrollere at de ulike klassene og funksjonene fungerer som forventet.

## 6. Avsluttende refleksjon

Alt i alt har prosjektet gitt meg en bedre forståelse av hvordan ulike programmeringskonsepter kan brukes sammen i en praktisk løsning.

Jeg har fått mer erfaring med Python, API-integrasjon, objektorientert programmering, databehandling og feilhåndtering. Jeg har også lært hvor viktig det er å teste programmet underveis og håndtere uventede situasjoner.

Det viktigste jeg tar med meg fra prosjektet, er at jeg har blitt tryggere på å jobbe med større programmeringsoppgaver og å dele opp problemer i mindre deler som kan løses systematisk.