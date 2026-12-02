# Automatizované testování webové aplikace SauceDemo

## 1. Popis projektu

Projekt se zaměřuje na automatizované testování webové aplikace [SauceDemo](https://www.saucedemo.com/) pomocí nástroje **Playwright** a frameworku **pytest** v jazyce Python.

Cílem je ověřit základní funkčnost aplikace, konkrétně přihlašování uživatelů, dokončení nákupu a řazení produktů podle ceny.

## 2. Použité technologie

- Python
- Playwright
- pytest
- pytest-playwright
- Visual Studio Codium

## 3. Testované scénáře

Projekt obsahuje čtyři automatizované testy:

| Test | Popis |
|---|---|
| `test_uspesne_prihlaseni` | Ověření úspěšného přihlášení standardního uživatele a přesměrování na stránku s produkty. |
| `test_neuspesne_prihlaseni` | Ověření neúspěšného přihlášení zablokovaného uživatele a zobrazení odpovídající chybové hlášky. |
| `test_uspesny_nakup` | Ověření kompletního nákupního procesu – přidání produktu Sauce Labs Onesie do košíku, vyplnění údajů a dokončení objednávky. |
| `test_razeni_produktu_podle_ceny` | Ověření správného seřazení produktů od nejlevnějšího po nejdražší. |

## 4. Testovací údaje

Pro testování je využíván standardní testovací účet aplikace SauceDemo:

- Uživatelské jméno: `standard_user`
- Heslo: `secret_sauce`

Pro test neúspěšného přihlášení je využíván zablokovaný účet:

- Uživatelské jméno: `locked_out_user`
- Heslo: `secret_sauce`

## 5. Instalace a spuštění testů

### Požadavky

- Nainstalovaný Python
- Nainstalovaný pip
- Projekt uložený v počítači

### Instalace potřebných knihoven

V terminálu otevři složku projektu a nainstaluj potřebné knihovny:

```bash
pip install pytest pytest-playwright
```

Následně nainstaluj prohlížeč Chromium:

```bash
playwright install chromium
```

### Spuštění všech testů

V terminálu spusť příkaz:

```bash
pytest -v
```

Testy se automaticky spustí v prohlížeči Chromium.

### Spuštění konkrétního testu

Pro spuštění pouze vybraného testu použij jeho název:

```bash
pytest -v -k test_uspesne_prihlaseni
```

Například pro spuštění testu nákupu:

```bash
pytest -v -k test_uspesny_nakup
```

### Spuštění testů v grafickém prohlížeči

Pokud chceš během testování sledovat jednotlivé kroky v prohlížeči, použij parametr `--headed`:

```bash
pytest -v --headed
```

## 6. Výsledek testování

Při posledním spuštění byly všechny čtyři testovací scénáře úspěšné.

**Výsledek: 4 passed**

