from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

## configuracion del edge
driver = webdriver.Edge()

print("PRUEBA - REPRODUCIR VIDEO ")

try:
    ## Abrir YouTube
    print("abriendo YouTube")
    driver.get("https://www.youtube.com")
    driver.maximize_window()
    time.sleep(3)
    
    ## Buscar
    print("Buscando 'Selenium WebDriver'...")
    search_box = driver.find_element(By.NAME, "search_query")
    search_box.send_keys("Selenium WebDriver")
    search_box.send_keys(Keys.RETURN)
    time.sleep(4)
    
    ## hacer clic en el primer video
    print("3. Abriendo primer video...")
    primer_video = driver.find_element(By.ID, "video-title")
    titulo = primer_video.get_attribute("title")
    print(f"   Video: {titulo}")
    primer_video.click()
    time.sleep(5)
    
    ## ver que haya cargado
    print("verificando")
    reproductor = driver.find_element(By.CLASS_NAME, "html5-video-player")
    
    if reproductor:
        print("Video cargado correctamente")
        print(f"   URL: {driver.current_url}")
    else:
        print("ERROR")
    
    time.sleep(5)

except Exception as e:
    print(f"Error: {e}")

finally:
    driver.quit()
    print("terminado")