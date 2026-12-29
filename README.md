# Vizsgakvíz: kérdésbank

Gyakorlókérdések az informatika és távközlés ágazat alapvizsgájának és a Szoftverfejlesztő és -tesztelő szakmai vizsgájának tesztjéhez. A kérdésekből az [oktatói weboldal](https://juhaszzoltan.github.io/) állít össze egy-egy próbatesztet.

**Ez nem hivatalos anyag.** A témák és az arányok a [képzési és kimeneti követelményekből](https://api.ikk.hu/v1/media/457) (KKK) valók, a kérdések saját készítésűek. Valódi vizsgakérdés nincs köztük.

Hibát találtál, vagy vitatnál egy választ? Írd meg egy [issue](https://github.com/JuhaszZoltan/ExamQuizBank/issues)-ban, a kérdés azonosítójával (például `databases-005`).

## Témák

**Ágazati alapvizsga**: 15 kérdés, 30 perc

| Téma | Fájl | Kérdés egy tesztben |
|---|---|---|
| Elektronikai alapok | [`electronics.json`](questions/electronics.json) | 1 |
| Operációs rendszerek telepítése és beállítása | [`operating-systems.json`](questions/operating-systems.json) | 3 |
| A PC, a mobil eszközök és az irodai környezet | [`hardware.json`](questions/hardware.json) | 2 |
| Karbantartás | [`maintenance.json`](questions/maintenance.json) | 1 |
| Hálózati alapok, otthoni és irodai hálózat | [`home-networks.json`](questions/home-networks.json) | 1 |
| Kis- és középvállalati hálózat | [`business-networks.json`](questions/business-networks.json) | 1 |
| Hálózatbiztonság | [`network-security.json`](questions/network-security.json) | 1 |
| Új technológiák és trendek | [`new-technologies.json`](questions/new-technologies.json) | 3 |
| Git és csoportmunka-eszközök | [`git-basics.json`](questions/git-basics.json) | 1 |
| Projektmenedzsment | [`project-management.json`](questions/project-management.json) | 1 |

**Szakmai vizsga**: 20 kérdés, 45 perc

| Téma | Fájl | Kérdés egy tesztben |
|---|---|---|
| Csoportmunka-eszközök, Git | [`git.json`](questions/git.json) | 2 |
| HTML5, CSS3 | [`html-css.json`](questions/html-css.json) | 2 |
| JavaScript, ECMAScript | [`javascript.json`](questions/javascript.json) | 2 |
| A tiszta kód alapelvei | [`clean-code.json`](questions/clean-code.json) | 2 |
| Adatbázis-tervezés, adatbázis-kezelés, SQL | [`databases.json`](questions/databases.json) | 2 |
| Mobilalkalmazás-fejlesztés | [`mobile.json`](questions/mobile.json) | 1 |
| Frontend: JavaScript-keretrendszerek | [`js-frameworks.json`](questions/js-frameworks.json) | 2 |
| Backend: nyelvek, keretrendszerek, ORM | [`backend-orm.json`](questions/backend-orm.json) | 2 |
| Objektumorientált programozás | [`oop.json`](questions/oop.json) | 2 |
| Tartalomkezelő rendszerek (CMS) | [`cms.json`](questions/cms.json) | 1 |
| Tesztelés | [`testing.json`](questions/testing.json) | 2 |

## Mi hol van?

| Fájl | Tartalma |
|---|---|
| `exams.json` | A két vizsga: idő, témák, és hogy melyik témából hány kérdés jön. |
| `questions/<téma>.json` | Egy téma kérdései. |
| `tools/check.py` | Az ellenőrző: `python3 tools/check.py` (mind) vagy `python3 tools/check.py databases` (egy téma). |

## Egy kérdés

Minta mind a négy típusra: [`questions/example.json`](questions/example.json).

| Mező | Mit jelent? |
|---|---|
| `id` | `téma-001`. Ha a kérdés egyszer megjelent, az azonosítója nem változik, és törlés után sem használható újra. |
| `type` | `single` (egy jó válasz), `multiple` (több jó válasz), `matching` (párosítás), `fill` (kiegészítés; csak az alapvizsgán van ilyen). |
| `level` | 1: egy fogalom felismerése; 2: két hasonló dolog megkülönböztetése, vagy egy rövid kód olvasása; 3: következtetés, több ismeret összekapcsolása. |
| `question` | A kérdés, Markdownban. |
| `code` | Elhagyható. `language` és `lines` (soronként egy szöveg), legfeljebb 12 sor. |
| `options` | `single` és `multiple`: 3–6 válasz (`single` esetén lehetőleg 4). Mindegyikhez kell a `why`: miért jó, vagy mi a tévedés benne. |
| `pairs`, `extra` | `matching`: 3–6 pár (`left`, `right`), és ha kell, egy-két kakukktojás a jobb oldalra. |
| `answers` | `fill`: az összes elfogadott válasz. A kérdésben pontosan egy `____` áll. Egyetlen szó vagy szám; a kis- és nagybetű nem számít, az ékezet nélküli alakot is vedd fel. |
| `explanation` | Egy-két mondat, amely a kérdés tudnivalóját mondja ki. A diák a kiértékelésben látja. |
| `learnMore` | Hol nézhet utána: `note` és `chapter` (a weboldal egyik jegyzete), vagy `url` és `title`. |
| `checkedAt` | Miből derült ki, hogy a megoldás helyes: a hivatalos leírás címe, vagy `lefuttatva: …`. A diák nem látja. |

## Írási szabályok

- **Egy kérdés egy dolgot kérdez,** és a többi kérdés nélkül is érthető.
- **A rossz válasz valódi tévedés legyen,** olyan, amelyet egy diák tényleg gondolhat. Vicces vagy nyilvánvalóan rossz válasz nem kell.
- **A jó válasz ne lógjon ki:** nagyjából ugyanolyan hosszú és ugyanolyan pontos legyen, mint a többi. Az ellenőrző számolja, hányszor a jó válasz a leghosszabb.
- **Nincs** „mindegyik helyes”, „egyik sem” és „a fentiek közül”. A válaszok sorrendjét az oldal keveri, ezért betűjelre vagy sorrendre sem lehet hivatkozni.
- **Több jó válasznál a kérdés mondja ki:** „Jelöld be az összes igaz állítást!”
- **Tagadás csak kivételesen,** és akkor félkövéren: Melyik **nem** …?
- **Az eszköz ne számítson, ha a téma nem kéri.** A vizsga témája „JavaScript-keretrendszerek” és „tesztelés”, nem az Angular vagy az xUnit: a kérdés a közös fogalmat kérdezze (komponens, állapot, egységteszt), az egyik eszköz kódja csak példa lehet.
- **Ami gyorsan elavul, az nem kérdés:** verziószám, ár, piaci részesedés, menüpont pontos helye.
- **A kódot futtasd le,** a tényt a hivatalos leírásban nézd meg.
- **Valódi vizsgakérdés, más kérdésbank vagy tananyag kérdése nem kerülhet bele,** átfogalmazva sem.

## Pontozás

A KKK szerint a részben jó megoldás részpontot ér, de teljes pontot nem kaphat az, amelyik hibás választ is tartalmaz. A pontos képletet nem írja elő, ez a miénk:

| Típus | 2 pont | 1 pont | 0 pont |
|---|---|---|---|
| `single`, `fill` | jó válasz | – | minden más |
| `multiple` | minden jó válasz be van jelölve, hibás egy sem | a jó válaszok legalább fele be van jelölve, és több a jó jelölés, mint a hibás | minden más |
| `matching` | minden pár jó | a párok legalább fele jó | minden más |

A teszt 40%-tól eredményes. A záróvizsgánál a KKK nem a kérdések számát, hanem a pontok arányát adja meg témánként; az `exams.json` darabszámai egyforma pontértékű kérdésekkel felelnek meg ennek.

## Licenc

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu), Juhász Zoltán
