# FaceLens

FaceLens is a local-first face recognition and expression lens. Its single-page UI, descriptor extraction, matching, expression inference, and photo processing run in the browser. The small Python app only serves static files on localhost.

## Run on Windows

From the project folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
cd backend
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open [http://localhost:8000](http://localhost:8000). No account, token, API key, or cloud service is used. The face-api.js library and all model weights are served from `frontend/`.

## Use

- **Import a folder dataset:** choose a directory such as `dataset/`. Each immediate subfolder name (for example `HOD`) becomes its primary Folder Label. Images with no face or multiple faces are skipped and included in the progress summary. Re-importing a label appends its samples.
- **Edit folder cards:** set a full name/title and role/details; the card shows the folder label, thumbnail, and indexed photo count. Delete removes that folder’s local record.
- **Quick manual add / append:** create a Folder Label or choose an existing label, add one or more face photos, and confirm enrollment permission.
- **Compare or use the camera:** choose a photo or start the camera. The overlay displays the folder label and predicted expression. Adjust Match Sensitivity from 0.40 to 0.72; higher values accept more distant matches and can also increase false matches.
- **Phone-screen matching:** hold the phone photo steady, face-on, and well lit in front of the webcam. Reflections, glare, moiré, and screen brightness can reduce recognition quality; sensitivity cannot correct poor image quality.

## Privacy and limitations

- Photos are processed in browser memory and are not uploaded or saved.
- Face descriptors, folder labels, names, notes, roles, and small cropped thumbnails are saved in this browser's local storage. Delete folders here or clear browser site data to remove them.
- Expression outputs are uncertain visual predictions, not a measure of mood or intent. The “AI-generated vibe” is an expression-matched template, not a factual statement. Similarity is an estimate, not proof of identity. There is no liveness detection.
- The bundled face-api.js library is distributed under the MIT license; see `frontend/vendor/LICENSE.face-api.txt`. Check the model and library terms for your intended use.

