# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# link = "http://suninjuly.github.io/simple_form_find_task.html"
# try:
#     browser = webdriver.Chrome()
#     browser.get(link)
#
#     field_any = browser.find_element(By.NAME, "first_name")
#     field_any.send_keys("Метод для введения информации")
#
#     last_any = browser.find_element(By.NAME, "last_name")
#     last_any.send_keys("Метод для введения last_name")
#
#     city_any = browser.find_element(By.XPATH, "/html/body/div/form/div[3]/input")
#     city_any.send_keys("Метод для введения City информации")
#
#     country_any = browser.find_element(By.ID, "country")
#     country_any.send_keys("Метод для введения Country информации")
#
#     button = browser.find_element(By.ID, "submit_button")
#     button.click()
#
# finally:
#     time.sleep(10)
#     browser.quit()


#Концептуальный пример
# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# browser = webdriver.Chrome()
# # открываем страницу первого товара
# # данный сайт не существует, этот код приведен только для примера
# browser.get("https://fake-shop.com/book1.html")
#
# # добавляем товар в корзину
# add_button = browser.find_element(By.CSS_SELECTOR, ".add")
# add_button.click()
#
# # открываем страницу второго товара
# browser.get("https://fake-shop.com/book2.html")
#
# # добавляем товар в корзину
# add_button = browser.find_element(By.CSS_SELECTOR, ".add")
# add_button.click()
#
# # тестовый сценарий
# # открываем корзину
# browser.get("https://fake-shop.com/basket.html")
#
# # ищем все добавленные товары
# goods = browser.find_elements(By.CSS_SELECTOR, ".good")
#
# # проверяем, что количество товаров равно 2
# assert len(goods) == 2




#Заполнение любого количества формы 1 названием для проверки
# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# link = "http://suninjuly.github.io/huge_form.html"
# try:
#     browser = webdriver.Chrome()
#     browser.get(link)
#
#     elements = browser.find_elements(By.TAG_NAME, 'input')
#
#     for element in elements:
#         element.send_keys(("Вводим произвольный текст"))        #Вводим произвольный текст
#
#     button = browser.find_element(By.CSS_SELECTOR, 'button.btn')
#     button.click()
# finally:
#     #Успеваем скопировать код за 30 секунд
#     time.sleep(30)
#     #Закрываем браузер после всех манипуляций
#     browser.quit()

"""Задание: поиск элемента по XPath

На этот раз воспользуемся возможностью искать элементы по XPath.

На странице http://suninjuly.github.io/find_xpath_form вы найдете
такую же форму регистрации, как в шаге 3, при этом в нее добавилась
куча одинаковых кнопок отправки. Но сработает только кнопка с
текстом "Submit", и наша задача нажать в коде именно на неё.

Ваши шаги:

В коде из шага 4 замените ссылку на  http://suninjuly.github.io/find_xpath_form.
Подберите уникальный XPath-селектор так, чтобы он находил только кнопку с
текстом Submit. XPath можете формулировать как угодно (по тексту,
по структуре, по атрибутам) - главное, чтобы он работал.
Модифицируйте код из шага 3 таким образом, чтобы поиск кнопки
происходил с помощью XPath.
Запустите ваш код.
Если вы подобрали правильный селектор и все прошло хорошо, то вы
получите код, который нужно отправить в качестве ответа на это задание."""

# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# link = "http://suninjuly.github.io/find_xpath_form"
# try:
#     browser = webdriver.Chrome()
#     browser.get(link)
#
#     elements = browser.find_elements(By.TAG_NAME, 'input')
#
#     for element in elements:
#         element.send_keys(("Вводим текст"))
#
#     button = browser.find_element(By.XPATH, "/html/body/div/form/div[6]/button[3]")
#     button.click()
#
# finally:
#     time.sleep(30)
#     browser.quit()


import time
from selenium import webdriver
from selenium.webdriver.common.by import By

link = "http://tlt.kuvalda.ru"
try:
    browser = webdriver.Chrome()
    # Открываем сайт
    browser.get(link)

    time.sleep(2)
    # Нажимаю кнопку поиска
    button = browser.find_element(By.XPATH, "/html/body/header/div[2]/div[2]/div/form/div/input")
    button.click()

    time.sleep(2)

    # Вводим в поисковую строку
    elements = browser.find_element(By.XPATH, '/html/body/header/div[2]/div[2]/div/form/div/input')
    elements.send_keys("Циркулярные пилы")


    time.sleep(10)

    # добавляем товар в корзину
    add_button1 = browser.find_element(By.XPATH, "/html/body/div[10]/div/div[2]/div[3]/div/div[1]/div/div[7]/div/a")
    add_button1.click()

    time.sleep(5)

    add_button2 = browser.find_element(By.XPATH, "/html/body/div[10]/div/div[2]/div[3]/div/div[2]/div/div[7]/div/a")
    add_button2.click()

    add_button3 = browser.find_element(By.XPATH, "/html/body/div[10]/div/div[2]/div[3]/div/div[3]/div/div[7]/div/a")
    add_button3.click()


    # открываем корзину
    browser.get("https://tlt.kuvalda.ru/cart")

    korzina = browser.find_element(By.XPATH, "/html/body/div[3]/div/div[2]/div[4]/div[1]/b")
    print(f"Товаров в корзине: {korzina.text}")

    goods = browser.find_elements(By.CSS_SELECTOR, "cart-snippet cart__item")

finally:
    time.sleep(30)
    browser.quit()
