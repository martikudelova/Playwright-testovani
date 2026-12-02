from playwright.sync_api import Page, expect


# KONSTANTY

BASE_URL = "https://www.saucedemo.com/"
INVENTORY_URL = BASE_URL + "inventory.html"
CART_URL = BASE_URL + "cart.html"

STANDARD_USER = "standard_user"
LOCKED_USER = "locked_out_user"
PASSWORD = "secret_sauce"

PRODUCT_NAME = "Sauce Labs Onesie"

# POMOCNÉ FUNKCE

def login(page: Page, username: str, password: str):
    page.goto(BASE_URL)

    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)

    page.locator("#login-button").click()

# 1. testování přihlášení - standard user & locked out user

def test_uspesne_prihlaseni(page: Page):
    # přihlášení standardního uživatele
    login(page, STANDARD_USER, PASSWORD)

    # ověření úspěšného přihlášení
    expect(page).to_have_url(INVENTORY_URL)

    
def test_neuspesne_prihlaseni(page: Page):
    # přihlášení zablokovaného uživatele
    login(page, LOCKED_USER, PASSWORD)

    # ověření zobrazení správné chybové hlášky
    error_message = page.locator('[data-test="error"]')

    expect(error_message).to_be_visible()
    expect(error_message).to_have_text(
        "Epic sadface: Sorry, this user has been locked out."
    )


# 2. testování přidání produktu onesie do košíku a dokončení objednávky


# POMOCNÉ FUNKCE PRO NÁKUP

def add_product_to_cart(page: Page):
    # přidání produktu do košíku
    page.locator(
        '[data-test="add-to-cart-sauce-labs-onesie"]'
    ).click()

    # kontrola počtu kusů v košíku
    cart_badge = page.locator('[data-test="shopping-cart-badge"]')
    expect(cart_badge).to_have_text("1")


def checkout(page: Page):
    # přechod k dokončení objednávky
    page.locator('[data-test="checkout"]').click()

    expect(page).to_have_url(
        BASE_URL + "checkout-step-one.html"
    )

    # vyplnění údajů
    page.locator("#first-name").fill("Baby")
    page.locator("#last-name").fill("Baby")
    page.locator("#postal-code").fill("90210")

    # pokračování k druhému kroku
    page.locator('[data-test="continue"]').click()

    expect(page).to_have_url(
        BASE_URL + "checkout-step-two.html"
    )

    # kontrola produktu před dokončením objednávky
    expect(
        page.locator('[data-test="item-2-title-link"]')
    ).to_have_text(PRODUCT_NAME)

    # dokončení objednávky
    page.locator('[data-test="finish"]').click()

    expect(page).to_have_url(
        BASE_URL + "checkout-complete.html"
    )

    # kontrola potvrzení objednávky
    expect(
        page.locator('[data-test="complete-header"]')
    ).to_have_text("Thank you for your order!")


# 2. TESTOVÁNÍ NÁKUPU

def test_uspesny_nakup(page: Page):

    # přihlášení standardního uživatele
    login(page, STANDARD_USER, PASSWORD)
    expect(page).to_have_url(INVENTORY_URL)

    # kontrola dostupnosti produktu
    product = page.get_by_text(PRODUCT_NAME, exact=True)
    expect(product).to_be_visible()

    # přidání produktu do košíku
    add_product_to_cart(page)

    # přechod do košíku
    page.locator('[data-test="shopping-cart-link"]').click()
    expect(page).to_have_url(CART_URL)

    # kontrola množství a názvu produktu
    expect(
        page.locator('[data-test="item-quantity"]')
    ).to_have_text("1")

    expect(
        page.locator('[data-test="item-2-title-link"]')
    ).to_have_text(PRODUCT_NAME)

    # dokončení objednávky
    checkout(page)

# 3. testování funkce řazení ceny od nejlevnějšího po nejdražší

def test_razeni_produktu_podle_ceny(page: Page):

    # přihlášení standardního uživatele
    login(page, STANDARD_USER, PASSWORD)
    expect(page).to_have_url(INVENTORY_URL)

    # načtení názvů a cen všech produktů
    products = page.locator('[data-test="inventory-item"]')

    # počkáme na zobrazení prvního produktu
    expect(products.first).to_be_visible()

    product_count = products.count()

    assert product_count > 0

    original_products = []

    for i in range(product_count):
        product = products.nth(i)

        name = product.locator(
            '[data-test="inventory-item-name"]'
        ).inner_text()

        price = product.locator(
            '[data-test="inventory-item-price"]'
        ).inner_text()

        original_products.append(
            (name, float(price.replace("$", "")))
        )

    # vytvoření očekávaného pořadí podle ceny
    expected_order = sorted(
        original_products,
        key=lambda x: x[1]
    )

    # seřazení produktů od nejlevnějšího
    sort_dropdown = page.locator(
        '[data-test="product-sort-container"]'
    )

    sort_dropdown.select_option("lohi")

    # kontrola vybrané možnosti řazení
    expect(sort_dropdown).to_have_value("lohi")

    # načtení produktů po seřazení
    actual_order = []

    for i in range(product_count):
        product = products.nth(i)

        name = product.locator(
            '[data-test="inventory-item-name"]'
        ).inner_text()

        price = product.locator(
            '[data-test="inventory-item-price"]'
        ).inner_text()

        actual_order.append(
            (name, float(price.replace("$", "")))
        )

    # porovnání skutečného a očekávaného pořadí
    assert actual_order == expected_order
