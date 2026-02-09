package tests;

import org.openqa.selenium.By;
import org.openqa.selenium.support.ui.Select;
import org.testng.Assert;
import org.testng.annotations.Test;

public class PerformanceUserTest extends BaseTest {

    @Test
    public void performanceUserCheckoutFlow() {

        // Login
        driver.findElement(By.id("user-name")).sendKeys("performance_glitch_user");
        driver.findElement(By.id("password")).sendKeys("secret_sauce");
        driver.findElement(By.id("login-button")).click();

        // Reset App State
        driver.findElement(By.id("react-burger-menu-btn")).click();
        driver.findElement(By.id("reset_sidebar_link")).click();

        // Sort Z to A
        Select sortDropdown =
                new Select(driver.findElement(By.className("product_sort_container")));
        sortDropdown.selectByVisibleText("Name (Z to A)");

        // Add first product
        driver.findElement(By.cssSelector(".inventory_item button")).click();

        // Cart
        driver.findElement(By.className("shopping_cart_link")).click();

        // Checkout
        driver.findElement(By.id("checkout")).click();

        driver.findElement(By.id("first-name")).sendKeys("Perf");
        driver.findElement(By.id("last-name")).sendKeys("User");
        driver.findElement(By.id("postal-code")).sendKeys("1207");

        driver.findElement(By.id("continue")).click();

        // Verify product exists
        String summaryText = driver.findElement(By.className("cart_list")).getText();
        Assert.assertFalse(summaryText.isEmpty());

        // Finish
        driver.findElement(By.id("finish")).click();

        // Verify success message
        String successMsg =
                driver.findElement(By.className("complete-header")).getText();

        Assert.assertEquals(successMsg, "THANK YOU FOR YOUR ORDER");

        // Reset App State
        driver.findElement(By.id("react-burger-menu-btn")).click();
        driver.findElement(By.id("reset_sidebar_link")).click();

        // Logout
        driver.findElement(By.id("logout_sidebar_link")).click();
    }
}
