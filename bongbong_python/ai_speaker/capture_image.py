import cv2

# Image output path
image_output = "captured_image.png"

# Open the camera
cap = cv2.VideoCapture(0)  # 0 is typically the default camera

# Capture a single frame
ret, frame = cap.read()
if ret:
    # Save the frame as a PNG file
    cv2.imwrite(image_output, frame)
    print(f"Image saved to {image_output}")
else:
    print("Failed to capture image.")

# Release the camera
cap.release()
cv2.destroyAllWindows()
