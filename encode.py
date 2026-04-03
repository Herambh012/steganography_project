import cv2

img = cv2.imread("input.png")

msg = input("Enter secret message: ")
password = input("Enter password: ")

data = msg + "|" + password + "###"

index = 0

for i in range(img.shape[0]):
    for j in range(img.shape[1]):
        for k in range(3):
            if index < len(data):
                img[i][j][k] = ord(data[index])
                index += 1

cv2.imwrite("output.png", img)

print("Message hidden successfully in output.png")