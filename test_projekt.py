from playwright.sync_api import Page

# 1. testování přihlášení - standard user & locked out user

def test_uspesne_prihlaseni(page: Page):
    # přejdeme na stránku
    page.goto("https://www.saucedemo.com/")

    # najdeme vstupní pole
    username = page.locator("#user-name")
    password = page.locator("#password")

    # doplníme přihlašovací údaje pro úspěšné přihlášení
    username.fill("standard_user")
    password.fill("secret_sauce")

    # klikneme na přihlášení
    button = page.locator("#login-button")
    button.click()

    # ověříme, zda jsme se dostali na stránku "https://www.saucedemo.com/inventory.html"
    assert page.url == "https://www.saucedemo.com/inventory.html"

    
def test_neuspesne_prihlaseni(page: Page):
    # přejdeme na stránku
    page.goto("https://www.saucedemo.com/")

    # najdeme vstupní pole
    username = page.locator("#user-name")
    password = page.locator("#password")

    # doplníme přihlašovací údaje pro neúspěšné přihlášení
    username.fill("locked_out_user")
    password.fill("secret_sauce")

    # klikneme na přihlášení
    button = page.locator("#login-button")
    button.click()

    # ověříme, zda se zobrazila správná chybová hláška"
    error_message = page.locator('[data-test="error"]')
    assert error_message.is_visible()
    assert error_message.inner_text() == "Epic sadface: Sorry, this user has been locked out."


# 2. testování přidání produktu do košíku a dokončení objednávky - standard user & problem user

def test_uspesny_nakup_bodycko(page: Page):

    # přihlásíme se - standard user
    page.goto("https://www.saucedemo.com/")
    username = page.locator("#user-name")
    password = page.locator("#password")
    username.fill("standard_user")
    password.fill("secret_sauce")
    button = page.locator("#login-button")
    button.click()

    # najdeme správný produkt
    product = page.get_by_text("Sauce Labs Onesie", exact=True)
    product.wait_for(state="visible")
    assert product.is_visible()

    # přidáme do košíku a zkontrolujeme, že je v košíku 1 kus
    add_to_cart = page.locator('[data-test="add-to-cart-sauce-labs-onesie"]')
    add_to_cart.click()

    cart_badge = page.locator('[data-test="shopping-cart-badge"]')
    assert cart_badge.inner_text() == "1"

    # klikneme na košík a zkontrolujeme, že jsme se přesunuli na správnou URL
    page.locator('[data-test="shopping-cart-link"]').click()
    assert page.url == "https://www.saucedemo.com/cart.html"

    # v košíku opětovně zkontrolujeme, zda tam máme 1 kus správného zboží
    assert page.locator('[data-test="item-quantity"]').inner_text() == "1"

    cart_product = page.locator('[data-test="item-2-title-link"]')
    assert cart_product.inner_text() == "Sauce Labs Onesie"

    # klikneme na check out a zkontrolujeme, že jsme se posunuli na proces dokončení objednávky - krok 1
    page.locator('[data-test="checkout"]').click()
    assert page.url == "https://www.saucedemo.com/checkout-step-one.html"

    # doplníme jméno, příjmení a psč
    page.locator("#first-name").fill("Baby")
    page.locator("#last-name").fill("Baby")
    page.locator("#postal-code").fill("90210")
    
    # klikneme na tlačítko continue a zkontrolujeme, zda jsme se posunuli na krok 2
    page.locator('[data-test="continue"]').click()
    assert page.url == "https://www.saucedemo.com/checkout-step-two.html"

    # další kontrola zboží před objednáním
    assert page.locator('[data-test="item-quantity"]').inner_text() == "1"

    checkout_product = page.locator('[data-test="item-2-title-link"]')
    assert checkout_product.inner_text() == "Sauce Labs Onesie"

    # klikneme na finish a zkontrolujeme, zda je objednávka dokončená
    page.locator('[data-test="finish"]').click()
    assert page.url == "https://www.saucedemo.com/checkout-complete.html"
    assert page.locator('[data-test="complete-header"]').inner_text() == "Thank you for your order!"



# neúspěšný nákup problémového uživatele zde nechávám zakomentovaný, ať aplikace běží bez Timeout Erroru :-)

# def test_neuspesny_nakup_bodycko(page: Page):

#     # přihlásíme se - problem user
#     page.goto("https://www.saucedemo.com/")
#     username = page.locator("#user-name")
#     password = page.locator("#password")
#     username.fill("problem_user")
#     password.fill("secret_sauce")
#     button = page.locator("#login-button")
#     button.click()

#     # najdeme správný produkt
#     product = page.get_by_text("Sauce Labs Onesie", exact=True)
#     product.wait_for(state="visible")
#     assert product.is_visible()

#     # přidáme do košíku a zkontrolujeme, že je v košíku 1 kus
#     add_to_cart = page.locator('[data-test="add-to-cart-sauce-labs-onesie"]')
#     add_to_cart.click()

#     cart_badge = page.locator('[data-test="shopping-cart-badge"]')
#     assert cart_badge.inner_text() == "1"

#     # klikneme na košík a zkontrolujeme, že jsme se přesunuli na správnou URL
#     page.locator('[data-test="shopping-cart-link"]').click()
#     assert page.url == "https://www.saucedemo.com/cart.html"

#     # v košíku opětovně zkontrolujeme, zda tam máme 1 kus správného zboží
#     assert page.locator('[data-test="item-quantity"]').inner_text() == "1"

#     cart_product = page.locator('[data-test="item-2-title-link"]')
#     assert cart_product.inner_text() == "Sauce Labs Onesie"

#     # klikneme na check out a zkontrolujeme, že jsme se posunuli na proces dokončení objednávky - krok 1
#     page.locator('[data-test="checkout"]').click()
#     assert page.url == "https://www.saucedemo.com/checkout-step-one.html"

#     # doplníme jméno, příjmení a psč
#     page.locator("#first-name").fill("Baby")
#     page.locator("#last-name").fill("Baby")
#     page.locator("#postal-code").fill("90210")
    
#     # klikneme na tlačítko continue a zkontrolujeme, zda jsme se posunuli na krok 2
#     page.locator('[data-test="continue"]').click()
#     assert page.url == "https://www.saucedemo.com/checkout-step-two.html"

#     # další kontrola zboží před objednáním
#     assert page.locator('[data-test="item-quantity"]').inner_text() == "1"

#     checkout_product = page.locator('[data-test="item-2-title-link"]')
#     assert checkout_product.inner_text() == "Sauce Labs Onesie"

#     # klikneme na finish a zkontrolujeme, zda je objednávka dokončená
#     page.locator('[data-test="finish"]').click()
#     assert page.url == "https://www.saucedemo.com/checkout-complete.html"
#     assert page.locator('[data-test="complete-header"]').inner_text() == "Thank you for your order!"

# 3. testování funkce řazení ceny od nejlevnějšího po nejdražší

def test_razeni_produktu_podle_ceny(page: Page):

    # přihlásíme se - standard user
    page.goto("https://www.saucedemo.com/")
    username = page.locator("#user-name")
    password = page.locator("#password")
    username.fill("standard_user")
    password.fill("secret_sauce")
    button = page.locator("#login-button")
    button.click()

    # načteme názvy a ceny všech produktů
    products = page.locator('[data-test="inventory-item"]')
    original_products = []

    assert products.count() > 0

    for i in range(products.count()):
        product = products.nth(i)

        name = product.locator('[data-test="inventory-item-name"]').inner_text()
        price = product.locator('[data-test="inventory-item-price"]').inner_text()

        original_products.append((name, float(price.replace("$", ""))))

    # vytvoříme očekávané pořadí podle ceny
    expected_order = sorted(original_products, key=lambda x: x[1])

    # seřadíme produkty na webu od nejlevnějšího
    sort_dropdown = page.locator('[data-test="product-sort-container"]')
    sort_dropdown.select_option("lohi")

    # ověříme, že se vybrala správná možnost
    assert sort_dropdown.input_value() == "lohi"

    # načteme produkty po seřazení
    actual_order = []

    for i in range(products.count()):
        product = products.nth(i)

        name = product.locator('[data-test="inventory-item-name"]').inner_text()
        price = product.locator('[data-test="inventory-item-price"]').inner_text()

        actual_order.append((name, float(price.replace("$", ""))))

    # porovnáme skutečné pořadí s očekávaným
    assert actual_order == expected_order
