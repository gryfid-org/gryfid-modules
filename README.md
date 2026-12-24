# Modules for Gryfid Studio

Ready circuits that [Gryfid Studio](https://gryfidstudio.app) puts on the board as one part: regulators, drivers, amplifiers, sensors.
In Studio open the **Modules** tab, choose **Download more modules…** and click **Add**.

Without that button, take a `.gryfidmod` file from the [release](../../releases/tag/modules) and drag it onto the window of Studio.

How often the modules were downloaded is in [downloads.txt](../../releases/download/modules/downloads.txt). GitHub counts that by itself; nobody learns who downloaded them.

*[Po polsku](#po-polsku)*

## Share a module of your own

1. Build the circuit in Studio, mark its inputs and outputs with ports and choose **Save circuit as module or chip…**. Fill in the author, a description and a version such as `1.0`.
2. Right-click the module in the library and choose **Save to file…**.
3. Put the file into the folder `modules` here and open a pull request. The file is called by the `id` that stands in it, for example `0f3c….gryfidmod`; the check tells you the right name.
4. If you like, add texts in more languages at the top of the file, after the line with `format`:

```json
"words": {
  "en": { "name": "Dusk sensor", "category": "Sensors", "description": "OUT = 1 when it is dark." },
  "pl": { "name": "Czujnik zmierzchu", "category": "Czujniki", "description": "OUT = 1, gdy jest ciemno." }
},
```

A changed module needs a higher version. What is in the list is chosen by the people who look after this repository.

A module file holds data only, nothing that could be run on your computer, and Studio checks everything in it before use. A program for a
controller on the board runs in the simulation only. Still, a simulation is no proof: check a circuit before you build it, above all one that
works with mains voltage, large currents or batteries.

## Licence

The modules are given to everybody under [CC0 1.0](LICENSE): use them for anything, also in products you sell, without asking. They come
without any warranty. Send in only what you made yourself or may give away like that.

## Po polsku

Gotowe układy, które [Gryfid Studio](https://gryfidstudio.app) stawia na płytce jako jedną część. W Studio otwórz zakładkę **Moduły**, wybierz
**Pobierz więcej modułów…** i kliknij **Dodaj**.

**Własny moduł:** zapisz go w Studio (**Zapisz układ jako moduł albo układ scalony…**, potem prawy przycisk myszy na module i zapis do pliku),
dodaj plik do folderu `modules` i otwórz pull request. Teksty w innych językach mogą stać na początku pliku, jak wyżej.
Zmieniony moduł musi mieć wyższą wersję.

Moduły są dla wszystkich, na licencji [CC0 1.0](LICENSE): wolno ich używać do wszystkiego, także w sprzedawanych urządzeniach, bez pytania i bez
żadnej gwarancji. Dodawaj tylko to, co jest Twoje.
