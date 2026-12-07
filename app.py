
import os
import io
import uuid
import numpy as np
import onnxruntime as ort

from PIL import Image
from flask import Flask, request, jsonify, send_file, render_template_string

# ---------------- CONFIG ----------------

MODEL_DIR = "/storage/emulated/0/Download/Conv-ERT/models"
OUTPUT_DIR = "outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 30 * 1024 * 1024

sessions = {}

# ---------------- MODEL ENGINE ----------------

def get_models():
    if not os.path.isdir(MODEL_DIR):
        return []

    return sorted([
        f for f in os.listdir(MODEL_DIR)
        if f.lower().endswith(".onnx")
    ])


def load_model(filename):
    if filename not in get_models():
        raise ValueError("Invalid model")

    if filename not in sessions:
        path = os.path.join(MODEL_DIR, filename)

        options = ort.SessionOptions()
        options.intra_op_num_threads = 4
        options.inter_op_num_threads = 1
        options.graph_optimization_level = (
            ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        )

        sessions[filename] = ort.InferenceSession(
            path,
            sess_options=options,
            providers=["CPUExecutionProvider"]
        )

    return sessions[filename]


def upscale(image, filename):
    session = load_model(filename)

    input_info = session.get_inputs()[0]
    output_info = session.get_outputs()[0]

    # RGB image
    image = image.convert("RGB")
    original = np.asarray(image, dtype=np.float32)

    # ONNX super-resolution models commonly use NCHW RGB floats.
    tensor = original / 255.0
    tensor = np.transpose(tensor, (2, 0, 1))
    tensor = np.expand_dims(tensor, axis=0)

    if "float16" in input_info.type:
        tensor = tensor.astype(np.float16)
    elif "uint8" in input_info.type:
        tensor = np.transpose(
            np.asarray(image, dtype=np.uint8), (2, 0, 1)
        )[None, ...]
    else:
        tensor = tensor.astype(np.float32)

    result = session.run(
        [output_info.name],
        {input_info.name: tensor}
    )[0]

    result = np.asarray(result)

    # Convert NCHW to HWC
    if result.ndim == 4:
        result = result[0]

    if result.ndim == 3 and result.shape[0] in (1, 3, 4):
        result = np.transpose(result, (1, 2, 0))

    result = np.squeeze(result)

    # Convert model output into displayable RGB.
    if result.dtype == np.uint8:
        result = result.astype(np.float32)
    else:
        result = result.astype(np.float32)

        if np.nanmin(result) < -0.05:
            result = (result + 1.0) * 127.5
        elif np.nanmax(result) <= 1.5:
            result *= 255.0

    result = np.nan_to_num(
        result, nan=0, posinf=255, neginf=0
    )
    result = np.clip(result, 0, 255).astype(np.uint8)

    if result.ndim == 2:
        result = np.stack([result] * 3, axis=-1)

    if result.shape[-1] == 1:
        result = np.repeat(result, 3, axis=-1)

    return Image.fromarray(result[:, :, :3])


# ---------------- API ----------------

@app.get("/api/models")
def models_api():
    return jsonify(get_models())


@app.post("/api/upscale")
def upscale_api():
    try:
        if "image" not in request.files:
            return jsonify(error="Please select an image"), 400

        filename = request.form.get("model", "")

        if not filename:
            return jsonify(error="Select a model"), 400

        uploaded = request.files["image"]

        image = Image.open(uploaded.stream).convert("RGB")

        result = upscale(image, filename)

        output_name = str(uuid.uuid4()) + ".png"
        output_path = os.path.join(OUTPUT_DIR, output_name)

        result.save(output_path, format="PNG")

        return jsonify(
            success=True,
            url="/outputs/" + output_name,
            width=result.width,
            height=result.height
        )

    except Exception as e:
        return jsonify(error=str(e)), 500


@app.get("/outputs/<filename>")
def output_file(filename):
    if ".." in filename or "/" in filename:
        return "Invalid filename", 400

    path = os.path.join(OUTPUT_DIR, filename)

    if not os.path.isfile(path):
        return "Not found", 404

    return send_file(path, mimetype="image/png")


# ---------------- WEB INTERFACE ----------------

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">

<title>Conv-ERT AI Upscaler</title>

<style>
*{box-sizing:border-box}
body{
    margin:0;
    background:#101116;
    color:#f4f4f5;
    font-family:Arial,sans-serif;
}
main{
    max-width:850px;
    margin:auto;
    padding:22px;
}
h1{font-size:26px}
.muted{color:#92939e;font-size:13px}
.panel{
    background:#191b23;
    border:1px solid #30313c;
    border-radius:14px;
    padding:18px;
    margin:15px 0;
}
input,select,button{
    width:100%;
    padding:13px;
    border-radius:9px;
    border:1px solid #383945;
    background:#242630;
    color:white;
    margin-top:9px;
}
button{
    background:#7458ef;
    border:0;
    font-weight:bold;
    cursor:pointer;
}
button:disabled{opacity:.5}
.preview{
    width:100%;
    max-height:450px;
    object-fit:contain;
    background:#08090c;
    border-radius:9px;
    margin-top:12px;
}
#result{display:none}
#status{margin-top:14px;color:#b9aaff}
a{color:#bbaaff}
</style>
</head>

<body>
<main>

<h1>Conv-ERT <span style="color:#a58cff">AI Upscaler</span></h1>
<p class="muted">Local ONNX image enhancement engine</p>

<div class="panel">
    <h3>01 / Input image</h3>
    <input type="file" id="file" accept="image/*">
    <img id="original" class="preview" style="display:none">
</div>

<div class="panel">
    <h3>02 / AI Model</h3>
    <select id="model">
        <option>Loading models...</option>
    </select>
    <p class="muted">Models are loaded from your Conv-ERT/models directory.</p>
</div>

<div class="panel">
    <h3>03 / Processing</h3>
    <button id="run">START UPSCALING</button>
    <p id="status">Ready.</p>
</div>

<div class="panel" id="result">
    <h3>04 / Enhanced image</h3>
    <img id="enhanced" class="preview">
    <p id="dimensions" class="muted"></p>
    <a id="download" download="Conv-ERT-enhanced.png">
        <button>DOWNLOAD RESULT</button>
    </a>
</div>

<p class="muted">Conv-ERT Local AI Engine · ONNX Runtime</p>

</main>

<script>
const file = document.getElementById("file");
const original = document.getElementById("original");
const model = document.getElementById("model");
const run = document.getElementById("run");
const status = document.getElementById("status");

fetch("/api/models")
.then(r=>r.json())
.then(models=>{
    model.innerHTML="";
    models.forEach(name=>{
        const option=document.createElement("option");
        option.value=name;
        option.textContent=name;
        model.appendChild(option);
    });
    if(!models.length){
        model.innerHTML="<option>No ONNX models found</option>";
    }
})
.catch(()=>status.textContent="Could not load models.");

file.onchange=()=>{
    const selected=file.files[0];
    if(!selected)return;

    original.src=URL.createObjectURL(selected);
    original.style.display="block";
    document.getElementById("result").style.display="none";
};

run.onclick=async()=>{
    if(!file.files.length){
        status.textContent="Select an image first.";
        return;
    }

    if(!model.value){
        status.textContent="Select an ONNX model.";
        return;
    }

    run.disabled=true;
    status.textContent="Loading model and processing image...";

    const data=new FormData();
    data.append("image",file.files[0]);
    data.append("model",model.value);

    try{
        const response=await fetch("/api/upscale",{
            method:"POST",
            body:data
        });

        const result=await response.json();

        if(!response.ok)throw new Error(result.error);

        const url=result.url+"?t="+Date.now();

        document.getElementById("enhanced").src=url;
        document.getElementById("download").href=result.url;

        document.getElementById("dimensions").textContent=
            result.width+" × "+result.height+" pixels";

        document.getElementById("result").style.display="block";

        status.textContent="Upscaling completed!";
    }catch(error){
        status.textContent="Error: "+error.message;
    }finally{
        run.disabled=false;
    }
};
</script>

</body>
</html>
"""


@app.get("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    print("\nConv-ERT AI Upscaler")
    print("Models:", MODEL_DIR)
    print("Open: http://127.0.0.1:5000\n")

    app.run(
        host="127.0.0.1",
        port=5000,
        threaded=False,
        debug=False
    )
