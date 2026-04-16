#program that takes sentence inputs and makes them into a song verse 
stop = ""
sentence = ""
count = 1
while stop.lower() != "no": 
    word = input("please enter your first sentence:")
    stop=input("Would you like to enter more lines? (yes/no)")
    if word.lower() == "no": 
        break #stops while the loop 
    sentence = sentence  + "line" + str(count) + ":"  + word + "\n"
    count= count +1 #increases ever line number 
   
##print(sentences) 
    
 
print ("verse " + "\n" + sentence)   
