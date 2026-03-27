import cv2
import mediapipe as mp

# Load gambar
image = cv2.imread("images.jpeg")  # ganti sesuai nama file lo
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

mp_face_mesh = mp.solutions.face_mesh

with mp_face_mesh.FaceMesh(
        static_image_mode=True,
        refine_landmarks=True  # ganti False kalau mau cek 468
) as face_mesh:

    results = face_mesh.process(image_rgb)

    if results.multi_face_landmarks:
        face_landmarks = results.multi_face_landmarks[0]
        print("Jumlah landmark terdeteksi:", len(face_landmarks.landmark))
    else:
        print("Wajah tidak terdeteksi")
