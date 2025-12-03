#import moudle teahreds
import threading

#creates variable named counter
counter=0

#increase global variable named counter by one for one hundred thousand times
def increase_100000():
    global counter
    for item in range (100000):
        counter+=1

#decrease global variable named counter by one for one hundred thousand times
def decrease_100000():
    global counter
    for item in range(100000):
        counter-=1

#creates two teahreds
teahred1=threading.Thread(target=increase_100000)
teahred2=threading.Thread(target=decrease_100000)

#start the threads
teahred1.start()
teahred2.start()

#wait for the threads to finish their work
teahred1.join()
teahred2.join()

#prints the final value of counter
print("final counter value={}".format(counter))