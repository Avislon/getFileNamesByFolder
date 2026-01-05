The code reads all the possible paths under the given main folder or list of main folders

-------------------------------------------------------------------------------------------------
	Replace the "PATH" and "csvFile" name variable with the list of folder(always use list even it has one folder) you want to look into 
and the name along with the path of the file that you want the name to store into.

	Mode : 0, 1
	mode 0 will not consider is the file is removed from the folder from the previous scanned list, it will just check for new file and add it to the list
	mode 1 will update the list to it's current files by removing the missing files and adding the new files to the list
-------------------------------------------------------------------------------------------------

It reads the name of the file down to last sub-folder
Then, stores the name of the file along with it's path and the folder path is the folder is empty
It can store in a CSV file or TXT file 


mode 0
	The first time it runs it stores all the file names in the given file
	And each time it runs again it will only add the new file into the list
	it does not check if the file is removed since the last code run

mode 1 
	it will compare both the old list and the currently available files
	it removes the missing files and adds the new files to the list


In CSV file the folder tree is separated using "|" instead of "\"




