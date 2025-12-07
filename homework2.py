import random
girls =["zahra","fateme","ana","leyla","neda","parisa","asal","nazanin","aida","sana"]
boys = ["arash","kian","sina","reza","behnam","ramin","david","mohammad","arvin","abtin"]
random.shuffle(girls)
random.shuffle(boys)
for i in range(len(girls)):
    print(f"{girls[i]},{boys[i]}")