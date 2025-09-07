import cv2
import numpy as np
import time

# Inicializar captura da webcam
cap = cv2.VideoCapture(0)

# Inicializar background
ret, frame = cap.read()
if not ret:
    print("Não foi possível acessar a webcam")
    exit()

gray_bg = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
gray_bg = cv2.GaussianBlur(gray_bg, (21, 21), 0)

# Contador de imagens salvas
photo_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)
    
    diff = cv2.absdiff(gray_bg, gray)
    _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
    thresh = cv2.dilate(thresh, None, iterations=2)
    
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    movement_detected = False
    
    for contour in contours:
        if cv2.contourArea(contour) < 500:
            continue
        (x, y, w, h) = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        movement_detected = True
    
    # Salvar foto se houver movimento
    if movement_detected:
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        filename = f"movimento_{timestamp}.jpg"
        cv2.imwrite(filename, frame)
        print(f"Movimento detectado! Foto salva: {filename}")
    
    cv2.imshow("Movimento Detectado", frame)
    
    gray_bg = gray.copy()  # Atualizar background
    
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
