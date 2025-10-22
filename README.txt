

Hello ESC member!

I made this pubtracker bot to greatly streamline that way we track pubsharing activity from the council.
Believe it or not, before this bot, you would have had to do this tracking manually (OMG).
Now instead of spending hours on mind-numbing scrolling (and potentially making some mistakes), you have a bot that can do the scrolling for you while you work on something else.

To use this bot, you will need to install the following:

	Python (https://www.python.org/downloads/)
	Chromedriver (https://chromedriver.chromium.org/downloads)

You will also need the following Python packages:
	
	Selenium
	CSV
	Xlsxwriter

Before starting, make sure that the CSV file entries are in the format <link>, <description>, <date>.
Also make sure that all links are SIMPLIFIED as much as possible. 
A good simple link would look like https://www.facebook.com/esc.upd/posts/2622821224417138.
No m.facebook.com links please. Theater links are okay most of the time.

The program will iterate over each link in the CSV file and check if each ESC member has shared the post in said link.
In the excel, 1 indicates that the corresponding ESC member has shared, 0 means that they have not.
If an error occurs, either with the link or with the program, all entries for that link will be -1. Don't worry, this will almost never happen.
Kung ganun, manual check nalang sorry sizt. Better to check one in a hundred than to check the hundred right?

FInally, make sure the names in list "ESC" (line 18) match the FACEBOOK NAMES of each current ESC member, in whatever order you prefer.


STEPS:

1) Save the CSV file in the same folder as PUBTRACKER.py.
2) Change user credentials in line 22 of PUBTRACKER.py to your Facebook credentials.
3) Change filename in line 122 to the name of the CSV file in step 1.
4) Change name of output excel file in line 100.
5) Run PUBTRACKER.py.
6) Relax, watch Netflix, matulog, do whatever you want. Si PUBTRACKER.py na bahala. Check back when it's done to find the excel file in the same folder.


If you have any questions or error messages, feel free to contact me. Goodluck! :)



Regards, 

Former CS Rep Partosa