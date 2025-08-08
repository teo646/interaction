# input/head_pose.py

import cv2
import numpy as np
import mediapipe as mp
import threading

class HeadPoseEstimator(threading.Thread):
    def __init__(self):
        super().__init__()
        self.daemon = True
        self.lock = threading.Lock()
        self.yaw = 0.0
        self.pitch = 0.0
        self.running = True

        self.cap = cv2.VideoCapture(0)
        self.face_mesh = mp.solutions.face_mesh.FaceMesh(max_num_faces=1)
        self.landmark_ids = [1, 152, 33, 263, 61, 291]
        self.model_points = np.array([
            (0.0, 0.0, 0.0),
            (0.0, -330.0, -65.0),
            (-225.0, 170.0, -135.0),
            (225.0, 170.0, -135.0),
            (-150.0, -150.0, -125.0),
            (150.0, -150.0, -125.0)
        ], dtype=np.float64)

    def run(self):
        while self.running:
            ret, frame = self.cap.read()
            if not ret:
                continue

            h, w, _ = frame.shape
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.face_mesh.process(frame_rgb)

            if results.multi_face_landmarks:
                landmarks = results.multi_face_landmarks[0].landmark
                image_points = np.array([
                    (int(landmarks[idx].x * w), int(landmarks[idx].y * h))
                    for idx in self.landmark_ids
                ], dtype=np.float64)

                focal_length = w
                center = (w / 2, h / 2)
                camera_matrix = np.array([
                    [focal_length, 0, center[0]],
                    [0, focal_length, center[1]],
                    [0, 0, 1]
                ], dtype="double")
                dist_coeffs = np.zeros((4, 1))

                success, rot_vec, trans_vec = cv2.solvePnP(
                    self.model_points, image_points, camera_matrix, dist_coeffs
                )

                rmat, _ = cv2.Rodrigues(rot_vec)
                pose_mat = cv2.hconcat((rmat, trans_vec))
                _, _, _, _, _, _, euler_angles = cv2.decomposeProjectionMatrix(pose_mat)

                with self.lock:
                    self.pitch, self.yaw, _ = [angle[0] for angle in euler_angles]

    def get_yaw_pitch(self):
        yaw = 0
        pitch = 0
        with self.lock:
            if self.pitch > 0:
                pitch = 180 - self.pitch
            else:
                pitch = -self.pitch - 180
            yaw = self.yaw
            if(abs(yaw) < 20):
                yaw = 0
            if(abs(pitch) < 10):
                pitch = 0

            return yaw, pitch
    def stop(self):
        self.running = False
        self.cap.release()
        cv2.destroyAllWindows()

