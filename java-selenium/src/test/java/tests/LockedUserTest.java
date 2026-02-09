package tests;

import org.openqa.selenium.By;
import org.testng.Assert;
import org.testng.annotations.Test;

public class LockedUserTest extends BaseTest {

    @Test
    public void lockedUserLoginTest() {

        driver.findElement(By.id("user-name")).sendKeys("locked_out_user");
        driver.findElement(By.id("password")).sendKeys("secret_sauce");
        driver.findElement(By.id("login-button")).click();

        String error =
                driver.findElement(By.cssSelector("h3")).getText();

        Assert.assertTrue(error.contains("locked out"));
    }
}
