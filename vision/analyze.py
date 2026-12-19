"""Convert a Blender render into a landmark overlay with a tiny CPU edge filter."""
from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np
import onnx
from onnx import TensorProto, helper, numpy_helper
import onnxruntime as ort
from PIL import Image
import torch

ROOT = Path(__file__).resolve().parents[1] / "out" / "vision"
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
torch.set_num_threads(1)
cv2.setNumThreads(1)
ort.disable_telemetry_events()


def edges(rgb):
    # Rec. 709 luminance and two Sobel derivatives as one convolution.
    dx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.float32)
    luma = np.array([.2126, .7152, .0722], dtype=np.float32)
    weights = np.stack([dx, dx.T])[:, None] * luma[None, :, None, None]
    x = np.ascontiguousarray(rgb.transpose(2, 0, 1)[None], dtype=np.float32) / 255
    with torch.inference_mode():
        reference = torch.nn.functional.conv2d(
            torch.from_numpy(x), torch.from_numpy(weights), padding=1
        ).numpy()

    # Share the same kernels without installing a separate ML exporter.
    graph = helper.make_graph(
        [helper.make_node("Conv", ["rgb", "kernel"], ["grad"], pads=[1]*4)],
        "Sobel",
        [helper.make_tensor_value_info("rgb", TensorProto.FLOAT, [1, 3, "h", "w"])],
        [helper.make_tensor_value_info("grad", TensorProto.FLOAT, [1, 2, "h", "w"])],
        [numpy_helper.from_array(weights, "kernel")],
    )
    model = helper.make_model(graph, ir_version=9, opset_imports=[helper.make_opsetid("", 17)])
    onnx.checker.check_model(model)
    path = ROOT / "sobel.onnx"
    onnx.save(model, path)
    opts = ort.SessionOptions()
    opts.intra_op_num_threads = opts.inter_op_num_threads = 1
    session = ort.InferenceSession(str(path), opts, providers=["CPUExecutionProvider"])
    result = session.run(None, {"rgb": x})[0]
    np.testing.assert_allclose(result, reference, atol=1e-5, rtol=0)
    print("PyTorch / ONNX Runtime", torch.__version__, ort.__version__,
          path.stat().st_size, "bytes, max error", np.abs(result-reference).max())
    return np.hypot(*result[0])


def analyze():
    with Image.open(ROOT / "blender.png") as source:
        image = source.convert("RGB")
    image.thumbnail((960, 540), Image.Resampling.LANCZOS)
    image.save(ASSETS / "base.png")
    frame = mp.Image.create_from_file(str(ASSETS / "base.png"))
    rgb = frame.numpy_view()
    np.testing.assert_array_equal(rgb, np.asarray(image))
    magnitude = edges(rgb)
    heat = np.clip(magnitude * 240, 0, 255).astype(np.uint8)
    points = cv2.goodFeaturesToTrack(heat, 24, .08, 45)
    assert points is not None and len(points) >= 5, "Too few features"
    height, width = heat.shape
    marks = [mp.tasks.components.containers.NormalizedLandmark(
        x=float(x / width), y=float(y / height), z=0.) for x, y in points[:, 0]]
    canvas = np.zeros_like(rgb)
    canvas[:] = (29, 16, 7)
    canvas += (heat[..., None] * np.array([.87, .84, .37])).astype(np.uint8)
    before = canvas.copy()
    drawing = mp.tasks.vision.drawing_utils
    drawing.draw_landmarks(canvas, marks, landmark_drawing_spec=drawing.DrawingSpec(
        color=(95, 158, 255), thickness=2, circle_radius=4))
    assert np.any(canvas != before)
    overlay = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB))
    overlay.save(ASSETS / "scan.png")
    with Image.open(ASSETS / "scan.png") as saved:
        np.testing.assert_array_equal(np.asarray(saved), np.asarray(overlay))
    print("Pillow", Image.__version__, image.size, "OpenCV", cv2.__version__,
          "MediaPipe", mp.__version__, len(marks), "landmarks")


if __name__ == "__main__":
    analyze()
