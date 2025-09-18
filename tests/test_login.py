
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

class TestLogin(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("http://127.0.0.1:5000/login")
        self.driver.maximize_window()

    def tearDown(self):
        self.driver.quit()

    def test_login_success(self):
        driver = self.driver
        driver.find_element(By.NAME, "email").send_keys("admin@example.com")
        driver.find_element(By.NAME, "password").send_keys("123456")
        driver.find_element(By.ID, "btn-login").click()
        time.sleep(1)
        self.assertIn("/dashboard", driver.current_url)

    def test_login_failure(self):
        driver = self.driver
        driver.find_element(By.NAME, "email").send_keys("admin@example.com")
        driver.find_element(By.NAME, "password").send_keys("mauvaismdp")
        driver.find_element(By.ID, "btn-login").click()
        time.sleep(1)
        error = driver.find_element(By.ID, "erreur").text
        self.assertEqual(error.strip(), "Identifiants incorrects.")

if __name__ == "__main__":
    unittest.main(verbosity=2)
# import unittest
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.common.exceptions import NoSuchElementException, TimeoutException
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# class TestLogin(unittest.TestCase):

#     def setUp(self):
#         # Initialiser Chrome
#         self.driver = webdriver.Chrome()
#         self.driver.maximize_window()
#         self.driver.get("http://127.0.0.1:5000/login")

#     def tearDown(self):
#         self.driver.quit()

#     def test_login_failure(self):
#         """Connexion échouée avec mauvais mot de passe"""
#         driver = self.driver

#         # Saisir mauvais identifiants
#         driver.find_element(By.NAME, "email").send_keys("admin@example.com")
#         driver.find_element(By.NAME, "password").send_keys("mauvaismdp")
#         driver.find_element(By.ID, "btn-login").click()

#         try:
#             # Attendre que le message d'erreur apparaisse
#             error = WebDriverWait(driver, 5).until(
#                 EC.presence_of_element_located((By.ID, "erreur"))
#             )
#             self.assertIn("incorrect", error.text.lower())
#             print("✅ Message d'erreur détecté :", error.text)
#         except TimeoutException:
#             self.fail("❌ Aucun message d'erreur affiché après échec de connexion.")

#     def test_login_success(self):
#         """Connexion réussie + vérifie le bouton 'Ajouter' sur le dashboard"""
#         driver = self.driver

#         # Saisir bons identifiants
#         driver.find_element(By.NAME, "email").send_keys("admin@example.com")
#         driver.find_element(By.NAME, "password").send_keys("123456")
#         driver.find_element(By.ID, "btn-login").click()

#         # Attendre la redirection vers /dashboard
#         WebDriverWait(driver, 10).until(
#             EC.url_contains("/dashboard")
#         )
#         print("✅ Connexion réussie. URL actuelle :", driver.current_url)

#         try:
#             # Attendre que le bouton "Ajouter" apparaisse (ID à adapter si besoin)
#             ajouter_btn = WebDriverWait(driver, 10).until(
#                 EC.presence_of_element_located((By.ID, "btn-ajouter"))
#             )
#             print("✅ Bouton 'Ajouter' détecté sur le dashboard.")
#         except TimeoutException:
#             self.fail("❌ Le bouton 'Ajouter' n'a pas été trouvé sur le dashboard.")


# if __name__ == "__main__":
#     unittest.main(verbosity=2)
