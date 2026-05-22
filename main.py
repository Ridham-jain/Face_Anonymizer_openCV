import cv2
import argparse
import mediapipe as mp
import tkinter as tk
from tkinter import filedialog
import time
import os

def get_file_path(filetypes):
    root = tk.Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(filetypes = filetypes)
    root.destroy()
    return file_path

def process_img(img,face_detection):
    H,W,_ = img.shape

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    out = face_detection.process(img_rgb)
    if out.detections is not None:
        for detection in out.detections:
            location_data = detection.location_data
            bbox = location_data.relative_bounding_box

            x1,y1,w,h = bbox.xmin,bbox.ymin,bbox.width,bbox.height

            x1=int(x1*W)
            y1= int(y1*H)
            w= int(w*W)
            h= int(h*H)

            x1 = max(0, x1)
            y1 = max(0, y1)

            x2 = min(W, x1 + w)
            y2 = min(H, y1 + h)

            if x2 <= x1 or y2 <= y1:
                continue

            img[y1:y1+h,x1:x1+w,:] = cv2.blur(img[y1:y1+h,x1:x1+w,:],(40,40))

    return img
        
args = argparse.ArgumentParser()

args.add_argument("--mode",default='webcam')
args.add_argument("--filePath",default=None)
args = args.parse_args()

output_dir = './output'

if not os.path.exists(output_dir):
    os.makedirs(output_dir)



mp_face_detection = mp.solutions.face_detection

with mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5) as face_detection:
    if args.mode in ['image']:
        if not args.filePath:
            args.filePath = get_file_path([("Image files", "*.jpg *.jpeg *.png *.bmp")])
        img = cv2.imread(args.filePath)

        img = process_img(img,face_detection)

        cv2.imwrite(os.path.join(output_dir,'output.jpg'),img)

    elif args.mode in['video']:
        if not args.filePath:
            args.filePath = get_file_path([("Video files", "*.mp4 *.avi *.mov *.mkv")])
        cap = cv2.VideoCapture(args.filePath)
        ret,frame = cap.read()

        fps = cap.get(cv2.CAP_PROP_FPS)
        if fps <= 0:
            fps = 25

        output_video = cv2.VideoWriter(os.path.join(output_dir,'output.mp4'),cv2.VideoWriter_fourcc(*'MP4V'),fps,(frame.shape[1],frame.shape[0]))

        while ret:
            frame = process_img(frame,face_detection)
            output_video.write(frame)
            ret,frame = cap.read()

        cap.release()
        output_video.release()

    elif args.mode in ['webcam']:
        cap = cv2.VideoCapture(0)
        fps = cap.get(cv2.CAP_PROP_FPS)
        if not fps or fps <= 0 or fps != fps:  
            sample_count = 30
            t0 = time.perf_counter()
            for _ in range(sample_count):
                ret,_ = cap.read()
                if not ret:
                    break
            t1 = time.perf_counter()
            fps = sample_count / (t1 - t0)
        target_frame_ms = 1000.0 / fps

        try:
            while True:
                t_start = time.perf_counter()
                ret, frame = cap.read()
                if not ret or frame is None:
                    break
                frame = process_img(frame,face_detection)
                cv2.imshow("webcam",frame)
                proc_ms = (time.perf_counter() - t_start) * 1000.0
                wait_ms = max(1, int(round(target_frame_ms - proc_ms)))

                if cv2.waitKey(wait_ms) & 0xFF == ord('q'):
                    break
        finally:
            cap.release()
            cv2.destroyAllWindows()


cv2.destroyAllWindows()