from playwright.sync_api import Page, expect


def test_dropdown(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    colors = page.locator("#colors option")

    print("Total colors in dropdown: ", colors.count())
    expect(colors).to_have_count(7)
    colors_list = colors.all_inner_texts()
    sorted_list = sorted(colors_list)

    print("Original colors List: ", colors_list)
    print("Sorted colors List: ", sorted_list)

    page.locator("#colors").select_option(["Blue", "Yellow"])

    if colors_list == sorted_list:
        print("Colors Dropdown items are sorted")
    else:
        print("Colors Dropdown items are not sorted")

    page.wait_for_timeout(5000)


def test_sorted_dropdown(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    animals = page.locator("#animals option")
    print(animals.count())
    expect(animals).to_have_count(10)

    original_animal_list = animals.all_inner_texts()
    sorted_animal_list = sorted(original_animal_list)
    print("Original animal List: ", original_animal_list)
    print("Sorted animal List: ", sorted_animal_list)

    page.locator("#animals").select_option(['Cat', 'Deer'])

    if original_animal_list == sorted_animal_list:
        print("Animal Dropdown items are sorted")
    else:
        print("Animal Dropdown items are not sorted")

    page.wait_for_timeout(5000)


