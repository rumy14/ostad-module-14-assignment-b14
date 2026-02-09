package tests;

import org.openqa.selenium.By;
import org.testng.Assert;
import org.testng.annotations.Test;

public class StandardUserCheckoutTest extends BaseTest {

    @Test
    public void standardUserCheckoutFlow() {

        // Login
        driver.findElement(By.id("user-name")).sendKeys("standard_user");
        driver.findElement(By.id("password")).sendKeys("secret_sauce");
        driver.findElement(By.id("login-button")).click();

        // Reset App State
        driver.findElement(By.id("react-burger-menu-btn")).click();
        driver.findElement(By.id("reset_sidebar_link")).click();

        // Add 3 products
        driver.findElement(By.id("add-to-cart-sauce-labs-backpack")).click();
        driver.findElement(By.id("add-to-cart-sauce-labs-bike-light")).click();
        driver.findElement(By.id("add-to-cart-sauce-labs-bolt-t-shirt")).click();

        // Go to cart
        driver.findElement(By.className("shopping_cart_link")).click();

        // Checkout
        driver.findElement(By.id("checkout")).click();

        driver.findElement(By.id("first-name")).sendKeys("Test");
        driver.findElement(By.id("last-name")).sendKeys("User");
        driver.findElement(By.id("postal-code")).sendKeys("1207");

        driver.findElement(By.id("continue")).click();

        // Verify product present
        String summaryText = driver.findElement(By.className("cart_list")).getText();
        Assert.assertTrue(summaryText.contains("Sauce Labs Backpack"));

        // Finish
        driver.findElement(By.id("finish")).click();

        // Verify success message
        String successMsg =
                driver.findElement(By.className("complete-header")).getText();

        Assert.assertEquals(successMsg, "THANK YOU FOR YOUR ORDER");

        // Reset App State again
        driver.findElement(By.id("react-burger-menu-btn")).click();
        driver.findElement(By.id("reset_sidebar_link")).click();

        // Logout
        driver.findElement(By.id("logout_sidebar_link")).click();
    }
}
