# Arbetsdomstolen RSS: datumkorrigering för Power Automate

Det här projektet hämtar Arbetsdomstolens offentliga RSS-flöde från
`https://arbetsdomstolen.se/rss` och gör om RSS-datum med tidszon `+00:00`
till RSS-kompatibla datum, exempelvis `GMT`. Rubriker, beskrivningar,
länkar och de ursprungliga publiceringstidpunkterna bevaras.

## Installera utan Premium

1. Skapa ett **publikt** GitHub-projekt med namnet `hcc-arbetsdomstolen-rss` och välj huvudgren `main`.
2. Lägg in `fix_rss.py` och `README.md` i projektets rot.
3. Skapa filen `.github/workflows/update_rss.yml` med samma mappstruktur som i paketet. På GitHub: **Add file > Create new file** och skriv hela sökvägen som filnamn.
4. Öppna **Settings > Actions > General** och säkerställ att Actions får köras samt att **Workflow permissions** tillåter **Read and write permissions**. Om organisationens policy inte tillåter det, be administratören om hjälp; ändra inte säkerhetspolicy utan godkännande.
5. Gå till **Actions**, välj **Uppdatera Arbetsdomstolens RSS** och klicka **Run workflow**. Första körningen skapar `docs/feed.xml`.
6. Öppna **Settings > Pages**. Välj **Deploy from a branch**, gren **main**, mapp **/docs**, och spara.
7. När Pages har publicerats finns RSS-filen normalt på `https://DITT-GITHUB-NAMN.github.io/hcc-arbetsdomstolen-rss/feed.xml`.
8. Öppna adressen i webbläsaren och kontrollera att `pubDate` och `lastBuildDate` slutar på `GMT`.
9. Ersätt RSS-URL:en i Power Automate-flödet `HCC - RSS Nyhetsinsamling 02` med den nya adressen. Behåll övriga steg, men testa först en ny artikel och kontrollera att dubblettkontrollen fungerar.

## Viktigt

- Körningen är schemalagd varannan timme, men GitHub kan försena schemalagda körningar.
- Koden använder endast Pythons standardbibliotek och kräver ingen Power Automate Premium-anslutning.
- Ett publikt GitHub-projekt och Pages är synliga för alla. Lägg inte in interna uppgifter eller hemligheter.
- Detta är en inofficiell spegling av offentliga uppgifter, inte Arbetsdomstolens egen tjänst.
- Om källans XML eller datumformat ändras kan arbetsflödet misslyckas. Kontrollera **Actions** vid fel.
- Ändra inte datumen till körningstid: RSS-utlösaren använder publiceringstid för att identifiera nya objekt.
- Om källan tillfälligt inte kan hämtas, behåller Pages senaste lyckade filen.

## Testa lokalt (valfritt)

Kör `python fix_rss.py` på en dator med Python och internet. Filen `docs/feed.xml` skapas.
