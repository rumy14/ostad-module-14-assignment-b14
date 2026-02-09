export class InventoryPage {
  constructor(page) {
    this.page = page;
  }

  async resetAppState() {
    await this.page.click('#react-burger-menu-btn');
    await this.page.click('#reset_sidebar_link');
  }

  async addThreeItems() {
    await this.page.click('#add-to-cart-sauce-labs-backpack');
    await this.page.click('#add-to-cart-sauce-labs-bike-light');
    await this.page.click('#add-to-cart-sauce-labs-bolt-t-shirt');
  }

  async goToCart() {
    await this.page.click('.shopping_cart_link');
  }

  async sortZtoA() {
    await this.page.selectOption('.product_sort_container', 'za');
  }

  async logout() {
    await this.page.click('#react-burger-menu-btn');
    await this.page.click('#logout_sidebar_link');
  }
}
