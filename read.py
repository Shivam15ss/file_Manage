file = open('sample.txt','r')
context = file.read()
file.close()
print(f"Content of 'sample.txt':{context}")