class InventoryPage:

    def __init__(self, page):
        self.page = page

    def reset_app_state(self):
        self.page.click("#react-burger-menu-btn")
        self.page.click("#reset_sidebar_link")

    def add_backpack(self):
        self.page.click("#add-to-cart-sauce-labs-backpack")

    def add_bike_light(self):
        self.page.click("#add-to-cart-sauce-labs-bike-light")

    def add_tshirt(self):
        self.page.click("#add-to-cart-sauce-labs-bolt-t-shirt")

    def go_to_cart(self):
        self.page.click(".shopping_cart_link")

    def sort_z_to_a(self):
        self.page.select_option(".product_sort_container", "za")
