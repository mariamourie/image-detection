from ultralytics import YOLO
import cv2
import math
import time
# start webcam
cap = cv2.VideoCapture(0)
cap.set(3, 1280)  # width
cap.set(4, 720)   # height
# model
model = YOLO("yolo-Weights/yolov8n.pt")
# object classes
classNames = ["pessoa", "bicicleta", "carro", "motocicleta", "avião", "ônibus", "trem", "caminhão", "barco", "semáforo", "hidrante", "placa de pare", "parquímetro", "banco", "pássaro", "gato", "cachorro", "cavalo", "ovelha", "vaca", "elefante", "urso", "zebra", "girafa", "mochila", "guarda-chuva", "bolsa", "gravata", "mala", "frisbee", "esquis", "prancha de neve", "bola esportiva", "pipa", "taco de beisebol", "luva de beisebol", "skate", "prancha de surf", "raquete de tênis", "garrafa", "taça de vinho", "xícara", "garfo", "faca", "colher", "tigela", "banana", "maçã", "sanduíche", "laranja", "brócolis", "cenoura", "cachorro-quente", "pizza", "rosquinha", "bolo", "cadeira", "sofá", "planta em vaso", "cama", "mesa de jantar", "banheiro", "monitor de TV", "laptop", "mouse", "controle remoto", "teclado", "celular", "micro-ondas", "forno", "torradeira", "pia", "geladeira", "livro", "relógio", "vaso", "tesoura", "ursinho de pelúcia", "secador de cabelo", "escova de dentes"]

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)  # inverte horizontalmente a imagem
    # results= model(img, stream=True)
    results = model.predict(img, stream=True)
    # coordinates
    for r in results:
        boxes = r.boxes
        for box in boxes:
            # bounding box
            x1, y1, x2, y2 = box.xyxy[0]
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2) # convert to int values
            # put box in cam
            cv2.rectangle(img, (x1, y1), (x2, y2), (255, 0, 255), 3)
            # confidence
            confidence = math.ceil((box.conf[0]*100))/100
            print("Confiança: {:.0f}%".format(confidence * 100))
            # class name
            cls = int(box.cls[0])
            print("Classe: {}".format(classNames[cls].capitalize()))
            # object details
            org = [x1, y1]
            font = cv2.FONT_HERSHEY_SIMPLEX
            fontScale = 1
            color = (255, 0, 0)
            thickness = 2
            cv2.putText(img, classNames[cls], org, font, fontScale, color, thickness)
    cv2.imshow('Webcam', img)
    if cv2.waitKey(1) == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()