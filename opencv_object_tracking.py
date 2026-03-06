import cv2

# Подключаем камеру (0 — первая камера)
cap = cv2.VideoCapture(0)

# Проверка: подключилась ли камера
if not cap.isOpened():
    print(" Не удалось подключиться к камере")
    exit()

# Чтение первого кадра
ret, frame = cap.read()
if not ret:
    print("Не удалось прочитать кадр с камеры")
    exit()

# Выбор объекта вручную
bbox = cv2.selectROI("Выбери объект", frame, False)
cv2.destroyWindow("Выбери объект")

# Создаём трекер
tracker = cv2.legacy.TrackerKCF_create()
tracker.init(frame, bbox)

# Запускаем цикл отслеживания
while True:
    ret, frame = cap.read()
    if not ret:
        break

    success, bbox = tracker.update(frame)

    if success:
        # Отрисовка рамки вокруг объекта
        x, y, w, h = map(int, bbox)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, "Объект отслеживается", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Объект потерян", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    cv2.imshow("Отслеживание", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()