import glob # by this we can access all the files
import collections
import os


for file in glob.glob("*.txt")+ glob.glob("*.pdf")+ glob.glob("*.docx")+ glob.glob("*.pptx"): 
   if file=="result.txt":#* means everthing like all the files in this case
     continue
   if not os.path.isfile(file):
    continue
   with open(file, "r", encoding="utf-8", errors="ignore") as f:
     read= f.read()
#    print(read)
   lines=read.split("\n")#split after a line
   len_lines=len(lines)
# print(lines)
# print(len(lines))
   words=read.split()#split after every space 
   len_words=len(words)
   characters=len(read)#every single character 
# print(characters)
   if words: # if there are repeated words  {words : 8}
    repeated_word=collections.Counter(words).most_common(1)[0] #from module collection we are using function counter to count the words and 1 common will be written at the end and when it find repeated words it will look like this {word,6} so in the tuple we want o index only 
   else:
    repeated_word=("none",0)
   with open("result.txt",  "a") as f:
     result= f.write(f"""
            . "File:{file}        
            . Total Lines:{len_lines}\n
            . Total Words:{len_words}\n
            . Total Characters:{characters}
            .  Most Repeated Word:{repeated_word[0]} ({repeated_word[1]} times)   """)
      


