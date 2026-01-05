import os

PATH = ["Provide the list of folder or parent folder you want"]

csvFile = "give the path of the file with file name (c:/filename.csv)"

mode = 0   # mode : 0  =>  Only adds the new file, does not change the existing entries
           # mode : 1  =>  deletes all the old entry and add the filenames that are present at the time of code running

fileNames = list()

def getExcistingFileName(filePath):

    if not (os.path.exists(filePath) and os.path.isfile(filePath)):
        return []

    fileNames = list()
    with open(filePath ,"+r", encoding="utf-8") as file:
        for line in file:
            fileNames.append(line.strip())

    return fileNames


def getFileName(path):

    if os.path.isfile(path):
        return [path]
    
    elif os.listdir(path) == []:
        return [path]

    result = list()
    for i in os.listdir(path):
        wpath = os.path.join(path, i)

        for j in getFileName(wpath):
            result.append(j)

    
    return result 

finalFileName = []
for paths in PATH:
    final = getFileName(paths)
    finalFileName.extend(final)

checkFileNames = getExcistingFileName(csvFile)


def writeFile(finalFileName, file, checkFileNames = None, mode = 0):
    newFileNames = list()    

    
    for line in finalFileName:
        line = line.replace("/","|").replace("\\","|").strip()
        newFileNames.append(line)

    newFileNameSet, oldFileNamesSet = set(newFileNames), set(checkFileNames)
    addedNames = newFileNameSet.difference(oldFileNamesSet)

    if mode == 0:
        for line in addedNames:
            line = line + "\n"
            file.writelines(line)
            print("Added - ", line, end = "")

    if mode ==1:
        removeNames = oldFileNamesSet.difference(newFileNameSet)
        file.truncate(0)
        file.seek(0)
        for line in newFileNames:
            line = line + "\n"
            file.writelines(line)

        print("--------------------Removed Files------------------")
        for i in removeNames:
            print(i)
        print("---------------------Added File--------------------")
        for i in addedNames:
            print(i)
        


with open(csvFile,"+a", encoding="utf-8") as file:
        writeFile(finalFileName, file, checkFileNames, mode = mode)