#PUBTRACKER
#ESC 1920
#CS Rep Partosa
#PRTHECHAMPIONS

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
import time
import csv
import xlsxwriter


#list of all current ESC members
ESC = ['Anton Paul Dumagpi', 'Ivan Joseph Gonzales', 'Aaron Gutierrez Aquino', 'Al Christian Regorgo Gobres', 'Andrew Ong', 'Cai Venturina' , 'Charmaine Coleta', 'Cheeny Velasco', 'Daryl Lim', 'David Cua', 'Derick Gabriel Stein', 'Francesca Louis Salazar', 'Gamaliel Paul Olano', 'Ichan Delos Santos', 'Janet Martin', 'Jonas Angelo Abadilla', 'Kinn S. Villaluna', 'Larry Garriz', 'Luis Pugne Guevarra', 'Marco Yap', 'Mary Joyce Tan', 'Menard Ysrael Cruz', 'Nica Diaz de Rivera', 'Nicole Mendiola', 'Patrick Nota', 'Paul Redillas', 'Rafa Partosa', 'Raphael Morallo', 'Rev-Ysaid Nisay', 'Robin Banta', 'Shane Managuelod']
shares = []


#user credentials
user = 'username or email goes here'
password = 'password goes here'

#browser options
options = Options()
options.add_argument('--disable-infobars')
options.add_argument("start-maximized")
options.add_argument('--disable-extensions')
options.add_experimental_option('prefs', {'profile.default_content_setting_values.notifications':1})

#open browser
driver = webdriver.Chrome(chrome_options=options)
driver.get('http://www.facebook.com')

def login():
	time.sleep(5)
	email_element = driver.find_element(By.XPATH,'.//*[@id="email"]')
	pass_element = driver.find_element(By.XPATH,'.//*[@id="pass"]')

	email_element.send_keys(user)
	pass_element.send_keys(password)

	login_element = driver.find_element(By.XPATH,'.//*[@id="loginbutton"]')
	login_element.click()


def scrape(link):
	time.sleep(5)
	driver.get(link)
	time.sleep(10)

	pubshares = []

	try:
		share_element = driver.find_element(By.XPATH,'.//a[@class="_3rwx _42ft"]');
		driver.execute_script("arguments[0].click();", share_element)
		time.sleep(5)

		#SCROLL TO BOTTOM
		sharer_elements = driver.find_elements(By.XPATH, './/span[@class="fwb fcg"]')
		old_sharers = len(sharer_elements)

		while True:
				driver.find_element_by_tag_name('body').send_keys(Keys.END)
				time.sleep(2.5)
				sharer_elements = driver.find_elements(By.XPATH, './/span[@class="fwb fcg"]')
				new_sharers = len(sharer_elements)

				if new_sharers == old_sharers:
					break
				else:
					old_sharers = new_sharers	


		sharers = []
		for element in sharer_elements:
			sharers.append(element.text)

		
		for i in range(len(ESC)):
			if ESC[i] in sharers:
				pubshares.append(1)
			else:
				pubshares.append(0)

	except Exception:
		print("-->You are the only EXCEPTION.")
		for i in range(len(ESC)):
			pubshares.append(-1)


	shares.append(pubshares)

#write data to excel sheet
def write(names, dates):

	#change output filename here
	outWorkbook = xlsxwriter.Workbook('filename.xlsx')
	outSheet = outWorkbook.add_worksheet()

	for i in range(len(names)):
		outSheet.write(0, 1+i, names[i])
		outSheet.write(1, 1+i, dates[i])

	for i in range(len(ESC)):
		outSheet.write(2+i, 0, ESC[i])

	for i in range(len(shares)):
		for j in range(len(shares[i])):
			outSheet.write(2+j, 1+i, shares[i][j])

	outWorkbook.close()


def main():

	login()

	#open csv file containing pub metadata
	csv_file = open('filename.csv')
	csv_reader = csv.reader(csv_file)

	#scrape all pub links in csv file, write data to shares
	names = []
	dates = []
	for line in csv_reader:
		print("Scraping " + line[1] + '.')
		scrape(line[0])
		names.append(line[1])
		dates.append(line[2])

	print("Done scraping all links.")
	driver.quit()

	#write to excel file
	write(names, dates)

	driver.quit()


main()