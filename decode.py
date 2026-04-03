import cv2

img = cv2.imread("output.png")

data = ""

for i in range(img.shape[0]):
    for j in range(img.shape[1]):
        for k in range(3):
            data += chr(img[i][j][k])

            if "###" in data:
                data = data.replace("###", "")
                message, password = data.split("|")
                
                user_pass = input("Enter password to decode: ")
                
                if user_pass == password:
                    print("Hidden message:", message)
                else:
                    print("Wrong password!")
                    
                exit()