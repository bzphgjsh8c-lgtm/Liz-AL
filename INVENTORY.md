# Kiểm kê Liz-AL

13 skill · 45 công cụ · 601 gói (183 Python, 418 npm) · 35 tài liệu (22 nội bộ, 13 Remotion)

[Danh sách skill](skills/README.md) · [Tài liệu](docs/README.md) · [Mã nguồn và cách chạy](tools/README.md) · [Kiểm thử](tests/README.md)

## Công cụ theo chức năng

Các mục của REPORT.md trừ skill Remotion, cộng sáu công cụ toán và PDF. FFmpeg và FFprobe tính chung. Không cộng lại SciPy, Pillow hay pytest. Trình chạy, trình cài, trình duyệt và phụ thuộc hỗ trợ không tính riêng. Phiên bản và ví dụ lấy từ lần kiểm chứng từng nhóm trong báo cáo gốc.

| Công cụ | Phiên bản | Ví dụ hoặc kết quả đã ghi nhận |
|---|---|---|
| [Remotion](https://www.npmjs.com/package/remotion) | 4.0.550 | CLI, renderer và thư viện cùng phiên bản. Đã xuất ảnh bìa và 480 khung hình H.264 bằng Chromium. |
| [FFmpeg và FFprobe](https://packages.debian.org/trixie/ffmpeg) | 7.1.5 | Gói Debian có sẵn. Ghép nhạc, đọc thông số, giải mã hình và tiếng, kiểm tra số khung. |
| [Blender](https://packages.debian.org/trixie/blender) | 4.3.2 | Gói Debian có sẵn. Dựng nút ba lá trong Cycles bằng CPU, xuất PNG 960 × 540. |
| [Three.js](https://www.npmjs.com/package/three) | 0.187.0 | Vẽ mô hình 8.640 tam giác bằng WebGL 2, không có lỗi WebGL. Dùng phép quay và phép chiếu 3D cho phim chính. |
| [GSAP](https://www.npmjs.com/package/gsap) | 3.15.1 | Tua đến giữa chuyển động xoay 1,6 radian. Góc đo được 0,8 radian, ảnh sau khác ảnh trước. |
| [Manim Community](https://pypi.org/project/manim/0.22.1/) | 0.22.1 | Đã cài trong .venv, kiểm tra tương thích 32 gói Python, render cảnh Orbit 2,4 giây gồm 144 khung 1920 × 1080 ở 60 fps. |
| [PptxGenJS](https://www.npmjs.com/package/pptxgenjs) | 4.0.1 | Xuất ba trang 16∶9. Đã kiểm tra CRC, XML, chữ và dữ liệu ảnh nhúng, mở bằng LibreOffice và xem bản PDF. |
| [Playwright](https://www.npmjs.com/package/playwright) | 1.66.1 | Chạy Chromium 156.0.8078.79 của Debian ở chế độ headless. Nạp Three.js và GSAP từ đĩa, kiểm tra cảnh và lưu ảnh chụp. |
| [OpenCV Contrib](https://pypi.org/project/opencv-contrib-python/) | 5.1.0.95 | Tìm 24 điểm đặc trưng trên bản đồ biên, giải mã đủ 120 khung hình của video. |
| [MediaPipe](https://pypi.org/project/mediapipe/) | 1.5.0 | Đọc PNG bằng Image, kiểm tra dữ liệu RGB trùng với Pillow và vẽ các điểm OpenCV cung cấp. |
| [PyTorch CPU](https://download.pytorch.org/whl/cpu/torch/) | 2.16.0+cpu | Tính hai thành phần gradient bằng tích chập 3 × 3 trên ảnh Blender. |
| [ONNX Runtime](https://pypi.org/project/onnxruntime/) | 1.32.0 | Chạy bộ lọc 371 byte tạo bằng ONNX 1.24.0. Sai số tuyệt đối lớn nhất so với PyTorch là 9,54 × 10⁻⁷, dưới giới hạn 10⁻⁵. |
| [Pillow](https://pypi.org/project/pillow/) | 13.0.0 | Chuyển ảnh Blender thành RGB 960 × 540, ghi và đọc lại ảnh đánh dấu, khớp từng giá trị pixel. |
| MoviePy | 2.2.1 | Cắt đoạn 1 giây từ clip hai màu, thu nhỏ và đối chiếu pixel ở hai phía điểm cắt. |
| PySceneDetect | 0.7.4 | Phát hiện khung cắt 24 của clip thử. Tìm đúng giây 3 và 6 trên MP4 cuối. |
| OpenColorIO | 2.6.0 | Dùng CDL điều chỉnh màu ảnh từ Blender, kiểm tra giá trị hữu hạn và thay đổi đo được rồi dùng ảnh trong phim. |
| Inkscape | 1.4 | Xuất hình SVG gốc thành PDF vector và nhúng vào tài liệu XeLaTeX. |
| Krita | 5.2.9 | Đổi PNG Blender → KRA → PNG. Kiểm tra lớp, CRC và từng giá trị RGB khớp nguồn. |
| CairoSVG | 2.9.1 | Kết xuất hình SVG thành PNG 1500 × 560 cho bản Word. |
| Open3D CPU | 0.20.0 | Đọc lưới PLY, kiểm tra kín, thể tích và giảm mật độ đám mây 4.096 điểm. |
| Trimesh | 5.2.5 | Tạo đồng xu từ mặt cắt xoay, kiểm tra thể tích, đặc trưng Euler và xuất STL. |
| PyVista | 0.49.3 | Cắt xuyên lưới, kiểm tra hai đường bao và thể tích. Xuất PLY 2.048 mặt để nhập vào Blender. |
| Librosa | 1.0.1 | Đo RMS theo thời gian, kiểm tra nhạc nhỏ dần ở hai đầu. |
| SoundFile | 0.14.0 | Ghi và đọc lại WAV 24 bit, hai kênh, 480.000 mẫu mỗi kênh. |
| SciPy | 1.18.1 | Lọc nhiễu bằng Butterworth để tạo tiếng mưa và tiếng đường ray trong nhạc phim. |
| pysubs2 | 1.9.1 | Xuất SRT tiếng Việt, đối chiếu lời và thời gian sau khi trích từ MP4. |
| Transformers | 5.27.1 | Mã hóa câu Việt–Hàn qua BERT 2.496 tham số khởi tạo ngẫu nhiên. Kiểm tra kích thước tensor. |
| Diffusers | 0.43.0 | Thêm nhiễu đã biết vào ma trận 64 × 64 rồi kiểm tra DDIM khôi phục với sai số tối đa 0,000001. |
| Accelerate | 1.16.0 | Đưa BERT thu nhỏ lên CPU và kiểm tra gradient của lớp nhúng sau lan truyền ngược. |
| OpenAI Whisper | 20250625 | Tính phổ log-Mel kích thước 80 × 100 từ âm chuông 1 giây, mã hóa và giải mã tựa phim Việt–Hàn bằng tokenizer. |
| Piper | 1.9.2 | Chuyển một câu tiếng Việt thành âm vị bằng phần xử lý văn bản của Piper và eSpeak NG. |
| Next.js | 16.5.3 | Dựng bản production của bảng phân cảnh, phục vụ trên loopback, thao tác bằng Playwright. |
| Tailwind CSS | 4.3.5 | Kiểm tra CSS sau biên dịch và bố cục ở chiều rộng 1.240 và 375 px. |
| FastAPI | 0.168.3 | Dùng TestClient gọi /timing, kiểm tra 10 giây × 24 fps và lỗi HTTP 422 khi fps bằng 0. |
| Pandoc | 3.1.11.1 | Chuyển bản phân cảnh Markdown thành DOCX có minh họa. |
| LaTeX | XeLaTeX, TeX Live 2025 | Xuất một trang A4, trích văn bản kiểm tra chữ Hàn, kiểm tra nhật ký tràn dòng và thiếu ký tự. |
| python-docx | 1.2.0 | Đặt kiểu chữ, màu, khổ giấy, kích thước ảnh, mở lại kiểm tra tiêu đề và ảnh nhúng. |
| Pytest | 9.2.0 | 11 bài thử đạt, gồm 2 hình học và in ấn, 5 đa phương tiện và API, 4 AI và tiếng nói. |
| Vitest | 5.1.2 | 5 bài thử đạt cho mốc khung, thay đổi thời lượng và đầu vào không hợp lệ. |
| SymPy | 1.14.0 | Biến đổi ký hiệu và thế nghiệm |
| NumPy | 2.5.5 | Ma trận và mô phỏng |
| mpmath | 1.3.0 | So sánh hai mức chính xác |
| itertools | Python 3.12.14 | Liệt kê hữu hạn |
| Matplotlib | 3.11.2 | Đồ thị và hình học |
| Poppler | 26.05.0 | Đọc và kết xuất từng trang PDF |

## Thư viện và gói theo môi trường

Mỗi tên gói trong từng hệ sinh thái tính một lần, kể cả phụ thuộc gián tiếp, tùy chọn và nền tảng khác. Các phiên bản được giữ theo môi trường. Đây là số gói trong khóa, không phải số gói đã cài trên máy. Thư viện chuẩn Python và gói hệ điều hành nằm ngoài phép đếm. Công cụ có thể đồng thời là thư viện nên không cộng các nhóm thành một tổng.

| Hệ | Tên gói | Phiên bản và phạm vi |
|---|---|---|
| Python | absl-py | 2.5.1 (vision) |
| Python | accelerate | 1.16.0 (studio) |
| Python | annotated-doc | 0.0.7 (studio) |
| Python | annotated-types | 0.8.0 (studio) |
| Python | anyio | 4.16.0 (studio) |
| Python | asttokens | 3.0.2 (studio) |
| Python | attrs | 26.1.0 (studio) |
| Python | av | 19.1.0 (Manim) |
| Python | beautifulsoup4 | 4.15.0 (Manim) |
| Python | blinker | 1.9.0 (studio) |
| Python | cairocffi | 1.7.1 (studio) |
| Python | cairosvg | 2.9.1 (studio) |
| Python | certifi | 2026.11.20 (studio, vision) |
| Python | cffi | 2.1.1 (studio, vision) |
| Python | charset-normalizer | 3.5.3 (studio) |
| Python | click | 8.5.1 (Manim, studio) |
| Python | cloudpickle | 3.1.3 (studio) |
| Python | cloup | 4.1.0 (Manim) |
| Python | colorama | 0.4.6 (mathkit) |
| Python | comm | 0.2.3 (studio) |
| Python | configargparse | 1.10.2 (studio) |
| Python | contourpy | 1.4.0 (mathkit, studio, vision) |
| Python | cssselect2 | 0.10.1 (studio) |
| Python | cycler | 0.12.1 (mathkit, studio, vision) |
| Python | cyclopts | 5.8.1 (studio) |
| Python | dash | 4.5.2 (studio) |
| Python | decorator | 5.3.2 (Manim, studio) |
| Python | defusedxml | 0.7.1 (studio) |
| Python | diffusers | 0.43.0 (studio) |
| Python | docstring-parser | 0.18.0 (studio) |
| Python | executing | 2.3.0 (studio) |
| Python | fastapi | 0.168.3 (studio) |
| Python | fastjsonschema | 2.22.3 (studio) |
| Python | filelock | 4.7.0 (studio, vision) |
| Python | flask | 3.1.3 (studio) |
| Python | flatbuffers | 25.12.19 (vision) · 26.12.11 (studio) |
| Python | fonttools | 4.69.1 (mathkit, studio, vision) |
| Python | fsspec | 2026.9.0 (studio, vision) |
| Python | glcontext | 3.3.0 (Manim) |
| Python | h11 | 0.16.0 (studio) |
| Python | hf-xet | 1.8.2 (studio) |
| Python | httpcore | 1.0.9 (studio) |
| Python | httpcore2 | 2.18.1 (studio) |
| Python | httpx | 0.29.0 (studio) |
| Python | httpx2 | 2.18.1 (studio) |
| Python | huggingface-hub | 2.8.0 (studio) |
| Python | idna | 3.22 (studio) |
| Python | imageio | 2.38.2 (studio) |
| Python | imageio-ffmpeg | 0.8.2 (studio) |
| Python | importlib-metadata | 10.2.0 (studio) |
| Python | iniconfig | 2.3.1 (mathkit, studio) |
| Python | ipython | 9.19.1 (studio) |
| Python | ipython-pygments-lexers | 1.2.0 (studio) |
| Python | ipywidgets | 8.1.9 (studio) |
| Python | isosurfaces | 0.1.2 (Manim) |
| Python | itsdangerous | 2.2.0 (studio) |
| Python | janus | 2.1.1 (studio) |
| Python | jedi | 0.20.2 (studio) |
| Python | jinja2 | 3.1.6 (studio, vision) |
| Python | joblib | 1.6.0 (studio) |
| Python | jsonschema | 4.26.0 (studio) |
| Python | jsonschema-specifications | 2025.9.1 (studio) |
| Python | jupyter-core | 5.9.1 (studio) |
| Python | jupyterlab-widgets | 3.0.17 (studio) |
| Python | kernels | 0.19.3 (studio) |
| Python | kiwisolver | 1.5.1 (mathkit, studio, vision) |
| Python | lazy-importer | 0.1.0 (studio) |
| Python | lazy-loader | 0.6 (studio) |
| Python | librosa | 1.0.1 (studio) |
| Python | llvmlite | 0.50.0 (studio) |
| Python | lxml | 6.2.1 (studio) |
| Python | manim | 0.22.1 (Manim) |
| Python | manimpango | 0.7.1 (Manim) |
| Python | mapbox-earcut | 2.1.0 (Manim) |
| Python | markdown-it-py | 4.4.0 (Manim, studio) |
| Python | markupsafe | 3.0.4 (studio, vision) |
| Python | matplotlib | 3.11.2 (mathkit, studio, vision) |
| Python | matplotlib-inline | 0.2.2 (studio) |
| Python | mdurl | 0.1.2 (Manim, studio) |
| Python | mediapipe | 1.5.0 (vision) |
| Python | ml-dtypes | 0.7.0 (vision) |
| Python | moderngl | 5.13.0 (Manim) |
| Python | moderngl-window | 3.1.1 (Manim) |
| Python | more-itertools | 11.2.1 (studio) |
| Python | moviepy | 2.2.1 (studio) |
| Python | mpmath | 1.3.0 (mathkit, studio, vision) |
| Python | msgpack | 1.2.4 (studio) |
| Python | narwhals | 2.31.0 (studio) |
| Python | nbformat | 5.11.1 (studio) |
| Python | nest-asyncio | 1.6.0 (studio) |
| Python | networkx | 3.7 (Manim, studio, vision) |
| Python | numba | 0.68.1 (studio) |
| Python | numpy | 2.5.5 (Manim, mathkit, studio, vision) |
| Python | onnx | 1.24.0 (vision) |
| Python | onnxruntime | 1.32.0 (studio, vision) |
| Python | open3d-cpu | 0.20.0 (studio) |
| Python | openai-whisper | 20250625 (studio) |
| Python | opencolorio | 2.6.0 (studio) |
| Python | opencv-contrib-python | 5.1.0.95 (vision) |
| Python | opencv-python | 5.1.0.95 (studio) |
| Python | opentelemetry-api | 1.46.2 (studio) |
| Python | packaging | 26.4 (mathkit, studio, vision) |
| Python | parso | 0.8.8 (studio) |
| Python | pathvalidate | 3.3.1 (studio) |
| Python | pexpect | 4.9.0 (studio) |
| Python | pillow | 11.3.0 (studio) · 13.0.0 (Manim, mathkit, vision) |
| Python | piper-tts | 1.9.2 (studio) |
| Python | platformdirs | 4.16.0 (studio) |
| Python | plotly | 7.2.0 (studio) |
| Python | pluggy | 1.7.0 (mathkit, studio) |
| Python | pooch | 1.9.0 (studio) |
| Python | proglog | 0.1.12 (studio) |
| Python | prompt-toolkit | 3.0.53 (studio) |
| Python | protobuf | 7.37.1 (studio, vision) |
| Python | psutil | 7.2.2 (studio) |
| Python | ptyprocess | 0.7.0 (studio) |
| Python | pure-eval | 0.2.4 (studio) |
| Python | pycairo | 1.29.2 (Manim) |
| Python | pycparser | 3.12 (studio, vision) |
| Python | pydantic | 2.14.4 (studio) |
| Python | pydantic-core | 2.50.5 (studio) |
| Python | pydub | 0.25.1 (Manim) |
| Python | pyglet | 2.1.19 (Manim) |
| Python | pyglm | 2.8.5 (Manim) |
| Python | pygments | 2.21.0 (Manim, mathkit, studio) |
| Python | pyparsing | 3.3.4 (mathkit, studio, vision) |
| Python | pysubs2 | 1.9.1 (studio) |
| Python | pytest | 9.2.0 (mathkit, studio) |
| Python | python-dateutil | 4.0.0 (mathkit, studio, vision) |
| Python | python-docx | 1.2.0 (studio) |
| Python | python-dotenv | 1.2.4 (studio) |
| Python | pyvista | 0.49.3 (studio) |
| Python | pyvista-validation | 0.2.2 (studio) |
| Python | pyyaml | 6.0.5 (studio) |
| Python | referencing | 0.37.0 (studio) |
| Python | regex | 2026.12.19 (studio) |
| Python | requests | 2.34.2 (studio) |
| Python | retrying | 1.4.2 (studio) |
| Python | rich | 15.0.0 (Manim, studio) |
| Python | rich-rst | 2.2.0 (studio) |
| Python | rpds-py | 2026.9.1 (studio) |
| Python | safetensors | 0.8.0 (studio) |
| Python | scenedetect | 0.7.4 (studio) |
| Python | scikit-learn | 1.10.0 (studio) |
| Python | scipy | 1.18.1 (Manim, mathkit, studio) |
| Python | scooby | 0.12.1 (studio) |
| Python | screeninfo | 0.9.0 (Manim) |
| Python | setuptools | 84.2.1 (studio, vision) |
| Python | shellingham | 1.5.4 (studio) |
| Python | skia-pathops | 0.9.2 (Manim) |
| Python | sounddevice | 0.5.6 (vision) |
| Python | soundfile | 0.14.0 (studio) |
| Python | soupsieve | 4.1.5 (Manim) |
| Python | soxr | 1.2.0 (studio) |
| Python | srt | 3.5.3 (Manim) |
| Python | stack-data | 0.6.3 (studio) |
| Python | starlette | 1.11.1 (studio) |
| Python | svgelements | 1.9.6 (Manim) |
| Python | sympy | 1.14.0 (mathkit, studio, vision) |
| Python | threadpoolctl | 3.8.0 (studio) |
| Python | tiktoken | 0.14.0 (studio) |
| Python | tinycss2 | 1.5.1 (studio) |
| Python | tokenizers | 0.23.3 (studio) |
| Python | tomlkit | 0.15.3 (studio) |
| Python | torch | 2.16.0+cpu (studio, vision) |
| Python | tqdm | 4.70.2 (Manim, studio) |
| Python | traitlets | 5.16.1 (studio) |
| Python | transformers | 5.27.1 (studio) |
| Python | trimesh | 5.2.5 (studio) |
| Python | triton | 3.9.0 (studio) |
| Python | truststore | 0.10.5 (studio) |
| Python | typer | 0.29.5 (studio) |
| Python | typing-extensions | 4.16.0 (Manim, studio, vision) |
| Python | typing-inspection | 0.4.5 (studio) |
| Python | tzdata | 2026.6 (mathkit, studio, vision) |
| Python | urllib3 | 2.8.1 (studio) |
| Python | vtk | 9.7.2 (studio) |
| Python | watchdog | 7.1.1 (Manim) |
| Python | wcwidth | 0.9.6 (studio) |
| Python | webencodings | 0.6.1 (studio) |
| Python | werkzeug | 3.1.9 (studio) |
| Python | widgetsnbextension | 4.0.16 (studio) |
| Python | zipp | 4.1.2 (studio) |
| npm | @alloc/quick-lru | 5.3.0 (studio/web) |
| npm | @babel/code-frame | 7.29.20 (gốc) |
| npm | @babel/compat-data | 7.29.17 (gốc) |
| npm | @babel/core | 7.29.20 (gốc) |
| npm | @babel/generator | 7.29.20 (gốc) |
| npm | @babel/helper-compilation-targets | 7.29.17 (gốc) |
| npm | @babel/helper-globals | 7.29.17 (gốc) |
| npm | @babel/helper-module-imports | 7.29.17 (gốc) |
| npm | @babel/helper-module-transforms | 7.29.20 (gốc) |
| npm | @babel/helper-string-parser | 7.29.20 (gốc) |
| npm | @babel/helper-validator-identifier | 7.29.20 (gốc) |
| npm | @babel/helper-validator-option | 7.29.17 (gốc) |
| npm | @babel/helpers | 7.29.20 (gốc) |
| npm | @babel/parser | 7.24.1 (gốc) · 7.29.20 (gốc) |
| npm | @babel/template | 7.29.17 (gốc) |
| npm | @babel/traverse | 7.29.20 (gốc) |
| npm | @babel/types | 7.24.0 (gốc) · 7.29.20 (gốc) |
| npm | @emnapi/core | 1.11.3 (gốc, studio/web) |
| npm | @emnapi/runtime | 1.11.3 (gốc, studio/web) |
| npm | @emnapi/wasi-threads | 1.2.3 (gốc, studio/web) |
| npm | @esbuild/aix-ppc64 | 0.28.1 (gốc) |
| npm | @esbuild/android-arm | 0.28.1 (gốc) |
| npm | @esbuild/android-arm64 | 0.28.1 (gốc) |
| npm | @esbuild/android-x64 | 0.28.1 (gốc) |
| npm | @esbuild/darwin-arm64 | 0.28.1 (gốc) |
| npm | @esbuild/darwin-x64 | 0.28.1 (gốc) |
| npm | @esbuild/freebsd-arm64 | 0.28.1 (gốc) |
| npm | @esbuild/freebsd-x64 | 0.28.1 (gốc) |
| npm | @esbuild/linux-arm | 0.28.1 (gốc) |
| npm | @esbuild/linux-arm64 | 0.28.1 (gốc) |
| npm | @esbuild/linux-ia32 | 0.28.1 (gốc) |
| npm | @esbuild/linux-loong64 | 0.28.1 (gốc) |
| npm | @esbuild/linux-mips64el | 0.28.1 (gốc) |
| npm | @esbuild/linux-ppc64 | 0.28.1 (gốc) |
| npm | @esbuild/linux-riscv64 | 0.28.1 (gốc) |
| npm | @esbuild/linux-s390x | 0.28.1 (gốc) |
| npm | @esbuild/linux-x64 | 0.28.1 (gốc) |
| npm | @esbuild/netbsd-arm64 | 0.28.1 (gốc) |
| npm | @esbuild/netbsd-x64 | 0.28.1 (gốc) |
| npm | @esbuild/openbsd-arm64 | 0.28.1 (gốc) |
| npm | @esbuild/openbsd-x64 | 0.28.1 (gốc) |
| npm | @esbuild/openharmony-arm64 | 0.28.1 (gốc) |
| npm | @esbuild/sunos-x64 | 0.28.1 (gốc) |
| npm | @esbuild/win32-arm64 | 0.28.1 (gốc) |
| npm | @esbuild/win32-ia32 | 0.28.1 (gốc) |
| npm | @esbuild/win32-x64 | 0.28.1 (gốc) |
| npm | @fontsource/be-vietnam-pro | 5.3.1 (gốc) |
| npm | @fontsource/ibm-plex-mono | 5.3.2 (gốc) |
| npm | @img/colour | 1.1.0 (studio/web) |
| npm | @img/sharp-darwin-arm64 | 0.35.6 (studio/web) |
| npm | @img/sharp-darwin-x64 | 0.35.6 (studio/web) |
| npm | @img/sharp-freebsd-wasm32 | 0.35.6 (studio/web) |
| npm | @img/sharp-libvips-darwin-arm64 | 1.3.5 (studio/web) |
| npm | @img/sharp-libvips-darwin-x64 | 1.3.5 (studio/web) |
| npm | @img/sharp-libvips-linux-arm | 1.3.5 (studio/web) |
| npm | @img/sharp-libvips-linux-arm64 | 1.3.5 (studio/web) |
| npm | @img/sharp-libvips-linux-ppc64 | 1.3.5 (studio/web) |
| npm | @img/sharp-libvips-linux-riscv64 | 1.3.5 (studio/web) |
| npm | @img/sharp-libvips-linux-s390x | 1.3.5 (studio/web) |
| npm | @img/sharp-libvips-linux-x64 | 1.3.5 (studio/web) |
| npm | @img/sharp-libvips-linuxmusl-arm64 | 1.3.5 (studio/web) |
| npm | @img/sharp-libvips-linuxmusl-x64 | 1.3.5 (studio/web) |
| npm | @img/sharp-linux-arm | 0.35.6 (studio/web) |
| npm | @img/sharp-linux-arm64 | 0.35.6 (studio/web) |
| npm | @img/sharp-linux-ppc64 | 0.35.6 (studio/web) |
| npm | @img/sharp-linux-riscv64 | 0.35.6 (studio/web) |
| npm | @img/sharp-linux-s390x | 0.35.6 (studio/web) |
| npm | @img/sharp-linux-x64 | 0.35.6 (studio/web) |
| npm | @img/sharp-linuxmusl-arm64 | 0.35.6 (studio/web) |
| npm | @img/sharp-linuxmusl-x64 | 0.35.6 (studio/web) |
| npm | @img/sharp-wasm32 | 0.35.6 (studio/web) |
| npm | @img/sharp-webcontainers-wasm32 | 0.35.6 (studio/web) |
| npm | @img/sharp-win32-arm64 | 0.35.6 (studio/web) |
| npm | @img/sharp-win32-ia32 | 0.35.6 (studio/web) |
| npm | @img/sharp-win32-x64 | 0.35.6 (studio/web) |
| npm | @jridgewell/gen-mapping | 0.3.13 (gốc, studio/web) |
| npm | @jridgewell/remapping | 2.3.5 (gốc, studio/web) |
| npm | @jridgewell/resolve-uri | 3.1.3 (gốc, studio/web) |
| npm | @jridgewell/source-map | 0.3.11 (gốc) |
| npm | @jridgewell/sourcemap-codec | 1.6.0 (gốc, studio/web) |
| npm | @jridgewell/trace-mapping | 0.3.31 (gốc, studio/web) |
| npm | @mediabunny/aac-encoder | 1.66.0 (gốc) |
| npm | @mediabunny/flac-encoder | 1.66.0 (gốc) |
| npm | @mediabunny/mp3-encoder | 1.66.0 (gốc) |
| npm | @napi-rs/wasm-runtime | 1.1.6 (gốc) · 1.2.2 (studio/web) |
| npm | @next/env | 16.5.3 (studio/web) |
| npm | @next/safe-image-optimization | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-darwin-arm64 | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-darwin-x64 | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-freebsd-wasm | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-linux-arm64-gnu | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-linux-arm64-musl | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-linux-riscv64-gnu | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-linux-x64-gnu | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-linux-x64-musl | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-webcontainers-wasm | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-win32-arm64-msvc | 0.0.5 (studio/web) |
| npm | @next/safe-image-optimization-win32-x64-msvc | 0.0.5 (studio/web) |
| npm | @next/swc-darwin-arm64 | 16.5.3 (studio/web) |
| npm | @next/swc-darwin-x64 | 16.5.3 (studio/web) |
| npm | @next/swc-linux-arm64-gnu | 16.5.3 (studio/web) |
| npm | @next/swc-linux-arm64-musl | 16.5.3 (studio/web) |
| npm | @next/swc-linux-x64-gnu | 16.5.3 (studio/web) |
| npm | @next/swc-linux-x64-musl | 16.5.3 (studio/web) |
| npm | @next/swc-win32-arm64-msvc | 16.5.3 (studio/web) |
| npm | @next/swc-win32-x64-msvc | 16.5.3 (studio/web) |
| npm | @oxc-project/types | 0.163.0 (studio/web) |
| npm | @remotion/bundler | 4.0.550 (gốc) |
| npm | @remotion/captions | 4.0.550 (gốc) |
| npm | @remotion/cli | 4.0.550 (gốc) |
| npm | @remotion/codemods | 4.0.550 (gốc) |
| npm | @remotion/compositor-darwin-arm64 | 4.0.550 (gốc) |
| npm | @remotion/compositor-darwin-x64 | 4.0.550 (gốc) |
| npm | @remotion/compositor-linux-arm64-gnu | 4.0.550 (gốc) |
| npm | @remotion/compositor-linux-arm64-musl | 4.0.550 (gốc) |
| npm | @remotion/compositor-linux-x64-gnu | 4.0.550 (gốc) |
| npm | @remotion/compositor-linux-x64-musl | 4.0.550 (gốc) |
| npm | @remotion/compositor-win32-x64-msvc | 4.0.550 (gốc) |
| npm | @remotion/effects | 4.0.550 (gốc) |
| npm | @remotion/elevenlabs | 4.0.550 (gốc) |
| npm | @remotion/licensing | 4.0.550 (gốc) |
| npm | @remotion/media | 4.0.550 (gốc) |
| npm | @remotion/media-utils | 4.0.550 (gốc) |
| npm | @remotion/openai-whisper | 4.0.550 (gốc) |
| npm | @remotion/paths | 4.0.550 (gốc) |
| npm | @remotion/player | 4.0.550 (gốc) |
| npm | @remotion/renderer | 4.0.550 (gốc) |
| npm | @remotion/sdk | 4.0.550 (gốc) |
| npm | @remotion/streaming | 4.0.550 (gốc) |
| npm | @remotion/studio | 4.0.550 (gốc) |
| npm | @remotion/studio-protocol | 4.0.550 (gốc) |
| npm | @remotion/studio-server | 4.0.550 (gốc) |
| npm | @remotion/studio-shared | 4.0.550 (gốc) |
| npm | @remotion/timeline-utils | 4.0.550 (gốc) |
| npm | @remotion/web-renderer | 4.0.550 (gốc) |
| npm | @remotion/zod-types | 4.0.550 (gốc) |
| npm | @rolldown/binding-android-arm-eabi | 1.5.1 (studio/web) |
| npm | @rolldown/binding-android-arm64 | 1.5.1 (studio/web) |
| npm | @rolldown/binding-darwin-arm64 | 1.5.1 (studio/web) |
| npm | @rolldown/binding-darwin-x64 | 1.5.1 (studio/web) |
| npm | @rolldown/binding-freebsd-x64 | 1.5.1 (studio/web) |
| npm | @rolldown/binding-linux-arm-gnueabihf | 1.5.1 (studio/web) |
| npm | @rolldown/binding-linux-arm64-gnu | 1.5.1 (studio/web) |
| npm | @rolldown/binding-linux-arm64-musl | 1.5.1 (studio/web) |
| npm | @rolldown/binding-linux-ppc64-gnu | 1.5.1 (studio/web) |
| npm | @rolldown/binding-linux-s390x-gnu | 1.5.1 (studio/web) |
| npm | @rolldown/binding-linux-x64-gnu | 1.5.1 (studio/web) |
| npm | @rolldown/binding-linux-x64-musl | 1.5.1 (studio/web) |
| npm | @rolldown/binding-openharmony-arm64 | 1.5.1 (studio/web) |
| npm | @rolldown/binding-wasm32-wasi | 1.5.1 (studio/web) |
| npm | @rolldown/binding-win32-arm64-msvc | 1.5.1 (studio/web) |
| npm | @rolldown/binding-win32-x64-msvc | 1.5.1 (studio/web) |
| npm | @rolldown/pluginutils | 1.1.2 (studio/web) |
| npm | @rspack/binding | 2.3.0 (gốc) |
| npm | @rspack/binding-darwin-arm64 | 2.3.0 (gốc) |
| npm | @rspack/binding-darwin-x64 | 2.3.0 (gốc) |
| npm | @rspack/binding-linux-arm64-gnu | 2.3.0 (gốc) |
| npm | @rspack/binding-linux-arm64-musl | 2.3.0 (gốc) |
| npm | @rspack/binding-linux-ppc64-gnu | 2.3.0 (gốc) |
| npm | @rspack/binding-linux-riscv64-gnu | 2.3.0 (gốc) |
| npm | @rspack/binding-linux-riscv64-musl | 2.3.0 (gốc) |
| npm | @rspack/binding-linux-s390x-gnu | 2.3.0 (gốc) |
| npm | @rspack/binding-linux-x64-gnu | 2.3.0 (gốc) |
| npm | @rspack/binding-linux-x64-musl | 2.3.0 (gốc) |
| npm | @rspack/binding-wasm32-wasi | 2.3.0 (gốc) |
| npm | @rspack/binding-win32-arm64-msvc | 2.3.0 (gốc) |
| npm | @rspack/binding-win32-ia32-msvc | 2.3.0 (gốc) |
| npm | @rspack/binding-win32-x64-msvc | 2.3.0 (gốc) |
| npm | @rspack/core | 2.3.0 (gốc) |
| npm | @rspack/plugin-react-refresh | 2.0.2 (gốc) |
| npm | @svgr/babel-plugin-add-jsx-attribute | 8.0.0 (gốc) |
| npm | @svgr/babel-plugin-remove-jsx-attribute | 8.0.0 (gốc) |
| npm | @svgr/babel-plugin-remove-jsx-empty-expression | 8.0.0 (gốc) |
| npm | @svgr/babel-plugin-replace-jsx-attribute-value | 8.0.0 (gốc) |
| npm | @svgr/babel-plugin-svg-dynamic-title | 8.0.0 (gốc) |
| npm | @svgr/babel-plugin-svg-em-dimensions | 8.0.0 (gốc) |
| npm | @svgr/babel-plugin-transform-react-native-svg | 8.1.0 (gốc) |
| npm | @svgr/babel-plugin-transform-svg-component | 8.0.0 (gốc) |
| npm | @svgr/babel-preset | 8.1.0 (gốc) |
| npm | @svgr/core | 8.1.0 (gốc) |
| npm | @svgr/hast-util-to-babel-ast | 8.0.0 (gốc) |
| npm | @svgr/plugin-jsx | 8.1.0 (gốc) |
| npm | @swc/helpers | 0.5.24 (studio/web) |
| npm | @tailwindcss/node | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-android-arm64 | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-darwin-arm64 | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-darwin-x64 | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-freebsd-x64 | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-linux-arm-gnueabihf | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-linux-arm64-gnu | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-linux-arm64-musl | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-linux-x64-gnu | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-linux-x64-musl | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-wasm32-wasi | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-win32-arm64-msvc | 4.3.5 (studio/web) |
| npm | @tailwindcss/oxide-win32-x64-msvc | 4.3.5 (studio/web) |
| npm | @tailwindcss/postcss | 4.3.5 (studio/web) |
| npm | @tanstack/react-virtual | 3.14.9 (gốc) |
| npm | @tanstack/virtual-core | 3.17.7 (gốc) |
| npm | @tybys/wasm-util | 0.10.3 (studio/web) · 0.10.5 (gốc) |
| npm | @types/chai | 5.2.3 (studio/web) |
| npm | @types/deep-eql | 4.0.2 (studio/web) |
| npm | @types/dom-mediacapture-transform | 0.1.12 (gốc) |
| npm | @types/dom-webcodecs | 0.1.13 (gốc) |
| npm | @types/eslint | 9.6.1 (gốc) |
| npm | @types/eslint-scope | 3.7.7 (gốc) |
| npm | @types/estree | 1.0.11 (gốc, studio/web) |
| npm | @types/json-schema | 7.0.15 (gốc) |
| npm | @types/node | 22.20.8 (gốc) |
| npm | @vitest/mocker | 5.1.2 (studio/web) |
| npm | @vitest/spy | 5.1.2 (studio/web) |
| npm | @webassemblyjs/ast | 1.14.1 (gốc) |
| npm | @webassemblyjs/floating-point-hex-parser | 1.13.2 (gốc) |
| npm | @webassemblyjs/helper-api-error | 1.13.2 (gốc) |
| npm | @webassemblyjs/helper-buffer | 1.14.1 (gốc) |
| npm | @webassemblyjs/helper-numbers | 1.13.2 (gốc) |
| npm | @webassemblyjs/helper-wasm-bytecode | 1.13.2 (gốc) |
| npm | @webassemblyjs/helper-wasm-section | 1.14.1 (gốc) |
| npm | @webassemblyjs/ieee754 | 1.13.2 (gốc) |
| npm | @webassemblyjs/leb128 | 1.13.2 (gốc) |
| npm | @webassemblyjs/utf8 | 1.13.2 (gốc) |
| npm | @webassemblyjs/wasm-edit | 1.14.1 (gốc) |
| npm | @webassemblyjs/wasm-gen | 1.14.1 (gốc) |
| npm | @webassemblyjs/wasm-opt | 1.14.1 (gốc) |
| npm | @webassemblyjs/wasm-parser | 1.14.1 (gốc) |
| npm | @webassemblyjs/wast-printer | 1.14.1 (gốc) |
| npm | @xtuc/ieee754 | 1.2.0 (gốc) |
| npm | @xtuc/long | 4.2.2 (gốc) |
| npm | acorn | 8.19.2 (gốc) |
| npm | acorn-import-phases | 1.0.4 (gốc) |
| npm | ajv | 8.20.0 (gốc) |
| npm | ajv-formats | 3.0.1 (gốc) |
| npm | ajv-keywords | 5.1.0 (gốc) |
| npm | argparse | 2.0.1 (gốc) |
| npm | assertion-error | 2.0.1 (studio/web) |
| npm | ast-types | 0.16.1 (gốc) |
| npm | baseline-browser-mapping | 2.11.45 (gốc, studio/web) |
| npm | browserslist | 4.29.6 (gốc) |
| npm | buffer-from | 1.1.2 (gốc) |
| npm | callsites | 3.1.0 (gốc) |
| npm | camelcase | 6.3.0 (gốc) |
| npm | caniuse-lite | 1.0.30001835 (gốc, studio/web) |
| npm | chai | 6.3.0 (studio/web) |
| npm | chrome-trace-event | 1.0.4 (gốc) |
| npm | client-only | 0.0.1 (studio/web) |
| npm | client-zip | 2.5.1 (gốc) |
| npm | commander | 2.20.3 (gốc) |
| npm | convert-source-map | 2.0.0 (gốc) |
| npm | core-util-is | 1.0.3 (gốc) |
| npm | cosmiconfig | 8.3.6 (gốc) |
| npm | cross-spawn | 7.1.2 (gốc) |
| npm | css-loader | 7.1.4 (gốc) |
| npm | debug | 4.4.3 (gốc) |
| npm | define-lazy-prop | 2.0.0 (gốc) |
| npm | detect-libc | 2.1.2 (studio/web) |
| npm | dot-case | 3.0.4 (gốc) |
| npm | dotenv | 17.3.1 (gốc) |
| npm | electron-to-chromium | 1.5.513 (gốc) |
| npm | enhanced-resolve | 5.27.3 (gốc, studio/web) |
| npm | entities | 4.5.0 (gốc) |
| npm | error-ex | 1.3.4 (gốc) |
| npm | es-module-lexer | 2.3.2 (gốc, studio/web) |
| npm | esbuild | 0.28.1 (gốc) |
| npm | escalade | 3.2.0 (gốc) |
| npm | eslint-scope | 5.1.1 (gốc) |
| npm | esprima | 4.0.1 (gốc) |
| npm | esrecurse | 4.3.0 (gốc) |
| npm | estraverse | 4.3.0 (gốc) · 5.3.0 (gốc) |
| npm | estree-walker | 3.0.3 (studio/web) |
| npm | events | 3.3.0 (gốc) |
| npm | execa | 5.1.1 (gốc) |
| npm | expect-type | 1.4.0 (studio/web) |
| npm | fast-deep-equal | 3.1.3 (gốc) |
| npm | fast-uri | 3.1.9 (gốc) |
| npm | fdir | 6.5.0 (studio/web) |
| npm | fs-monkey | 1.0.3 (gốc) |
| npm | fsevents | 2.3.3 (studio/web) |
| npm | gensync | 1.0.0-beta.2 (gốc) |
| npm | get-stream | 6.0.1 (gốc) |
| npm | glob-to-regexp | 0.4.1 (gốc) |
| npm | graceful-fs | 4.2.12 (gốc, studio/web) |
| npm | gsap | 3.15.1 (gốc) |
| npm | has-flag | 4.0.0 (gốc) |
| npm | https | 1.0.0 (gốc) |
| npm | human-signals | 2.1.0 (gốc) |
| npm | icss-utils | 5.1.0 (gốc) |
| npm | image-size | 1.2.1 (gốc) |
| npm | immediate | 3.0.6 (gốc) |
| npm | import-fresh | 3.3.1 (gốc) |
| npm | inherits | 2.0.4 (gốc) |
| npm | is-arrayish | 0.2.1 (gốc) |
| npm | is-docker | 2.2.1 (gốc) |
| npm | is-stream | 2.0.1 (gốc) |
| npm | is-wsl | 2.2.0 (gốc) |
| npm | isarray | 1.0.0 (gốc) |
| npm | isexe | 2.0.0 (gốc) |
| npm | jest-worker | 27.5.1 (gốc) |
| npm | jiti | 2.7.0 (studio/web) |
| npm | js-tokens | 4.0.0 (gốc) |
| npm | js-yaml | 4.3.3 (gốc) |
| npm | jsesc | 3.1.0 (gốc) |
| npm | json-parse-even-better-errors | 2.3.1 (gốc) |
| npm | json-schema-traverse | 1.0.0 (gốc) |
| npm | json5 | 2.2.3 (gốc) |
| npm | jszip | 3.10.2 (gốc) |
| npm | kiwi-schema | 0.5.0 (gốc) |
| npm | kleur | 3.0.3 (gốc) |
| npm | lie | 3.3.0 (gốc) |
| npm | lightningcss | 1.33.0 (studio/web) |
| npm | lightningcss-android-arm64 | 1.33.0 (studio/web) |
| npm | lightningcss-darwin-arm64 | 1.33.0 (studio/web) |
| npm | lightningcss-darwin-x64 | 1.33.0 (studio/web) |
| npm | lightningcss-freebsd-x64 | 1.33.0 (studio/web) |
| npm | lightningcss-linux-arm-gnueabihf | 1.33.0 (studio/web) |
| npm | lightningcss-linux-arm64-gnu | 1.33.0 (studio/web) |
| npm | lightningcss-linux-arm64-musl | 1.33.0 (studio/web) |
| npm | lightningcss-linux-x64-gnu | 1.33.0 (studio/web) |
| npm | lightningcss-linux-x64-musl | 1.33.0 (studio/web) |
| npm | lightningcss-win32-arm64-msvc | 1.33.0 (studio/web) |
| npm | lightningcss-win32-x64-msvc | 1.33.0 (studio/web) |
| npm | lines-and-columns | 1.2.4 (gốc) |
| npm | loader-runner | 4.3.2 (gốc) |
| npm | lower-case | 2.0.2 (gốc) |
| npm | lru-cache | 5.1.1 (gốc) · 6.0.0 (gốc) |
| npm | magic-string | 1.5.1 (studio/web) |
| npm | mediabunny | 1.66.0 (gốc) |
| npm | memfs | 3.4.3 (gốc) |
| npm | merge-stream | 2.0.0 (gốc) |
| npm | mime-db | 1.52.0 (gốc) |
| npm | mime-types | 2.1.35 (gốc) |
| npm | mimic-fn | 2.1.0 (gốc) |
| npm | ms | 2.1.3 (gốc) |
| npm | nanoid | 3.3.20 (gốc, studio/web) |
| npm | napi-windows-process-start-time | 0.1.0 (studio/web) |
| npm | neo-async | 2.6.2 (gốc) |
| npm | next | 16.5.3 (studio/web) |
| npm | no-case | 3.0.4 (gốc) |
| npm | node-releases | 2.0.70 (gốc) |
| npm | npm-run-path | 4.0.1 (gốc) |
| npm | obug | 3.0.0 (studio/web) |
| npm | onetime | 5.1.2 (gốc) |
| npm | open | 8.4.2 (gốc) |
| npm | pako | 1.0.11 (gốc) |
| npm | parent-module | 1.0.1 (gốc) |
| npm | parse-json | 5.2.0 (gốc) |
| npm | path-key | 3.1.1 (gốc) |
| npm | path-type | 4.0.0 (gốc) |
| npm | picocolors | 1.1.1 (gốc, studio/web) |
| npm | picomatch | 4.0.7 (studio/web) |
| npm | playwright | 1.66.1 (gốc) |
| npm | playwright-core | 1.66.1 (gốc) |
| npm | postcss | 8.5.23 (studio/web) · 8.5.35 (gốc, studio/web) |
| npm | postcss-modules-extract-imports | 3.1.0 (gốc) |
| npm | postcss-modules-local-by-default | 4.2.0 (gốc) |
| npm | postcss-modules-scope | 3.2.1 (gốc) |
| npm | postcss-modules-values | 4.0.0 (gốc) |
| npm | postcss-selector-parser | 7.2.1 (gốc) |
| npm | postcss-value-parser | 4.2.0 (gốc) |
| npm | pptxgenjs | 4.0.1 (gốc) |
| npm | prismjs | 1.30.0 (gốc) |
| npm | process-nextick-args | 2.0.1 (gốc) |
| npm | prompts | 2.4.2 (gốc) |
| npm | queue | 6.0.2 (gốc) |
| npm | react | 19.3.1 (gốc, studio/web) |
| npm | react-dom | 19.3.1 (gốc, studio/web) |
| npm | react-refresh | 0.18.0 (gốc) |
| npm | readable-stream | 2.3.8 (gốc) |
| npm | recast | 0.23.21 (gốc) |
| npm | remotion | 4.0.550 (gốc) |
| npm | require-from-string | 2.0.2 (gốc) |
| npm | resolve-from | 4.0.0 (gốc) |
| npm | rolldown | 1.5.1 (studio/web) |
| npm | safe-buffer | 5.1.2 (gốc) |
| npm | scheduler | 0.28.0 (gốc, studio/web) |
| npm | schema-utils | 4.8.7 (gốc) |
| npm | semver | 6.3.2 (gốc) · 7.5.3 (gốc) · 7.8.6 (gốc, studio/web) |
| npm | setimmediate | 1.0.5 (gốc) |
| npm | sharp | 0.35.6 (studio/web) |
| npm | shebang-command | 2.0.0 (gốc) |
| npm | shebang-regex | 3.0.0 (gốc) |
| npm | signal-exit | 3.0.7 (gốc) |
| npm | sisteransi | 1.0.5 (gốc) |
| npm | snake-case | 3.0.4 (gốc) |
| npm | source-map | 0.6.1 (gốc) · 0.8.0 (gốc) |
| npm | source-map-js | 1.3.0 (gốc, studio/web) |
| npm | source-map-support | 0.5.21 (gốc) |
| npm | std-env | 4.3.0 (studio/web) |
| npm | string_decoder | 1.1.1 (gốc) |
| npm | strip-final-newline | 2.0.0 (gốc) |
| npm | style-loader | 4.0.0 (gốc) |
| npm | styled-jsx | 5.1.6 (studio/web) |
| npm | supports-color | 8.1.1 (gốc) |
| npm | svg-parser | 2.1.0 (gốc) |
| npm | tailwindcss | 4.3.5 (studio/web) |
| npm | tapable | 2.3.6 (gốc, studio/web) |
| npm | terser | 5.51.4 (gốc) |
| npm | terser-webpack-plugin | 5.6.1 (gốc) |
| npm | three | 0.187.0 (gốc) |
| npm | tiny-invariant | 1.3.3 (gốc) |
| npm | tinybench | 6.2.5 (studio/web) |
| npm | tinyexec | 1.5.1 (studio/web) |
| npm | tinyglobby | 0.2.17 (studio/web) |
| npm | to-fast-properties | 2.0.0 (gốc) |
| npm | tslib | 2.8.1 (studio/web) · 2.9.1 (gốc, studio/web) |
| npm | undici-types | 6.21.0 (gốc) |
| npm | update-browserslist-db | 1.4.0 (gốc) |
| npm | util-deprecate | 1.0.2 (gốc) |
| npm | vite | 8.4.4 (studio/web) |
| npm | vitest | 5.1.2 (studio/web) |
| npm | watchpack | 2.8.1 (gốc) |
| npm | webpack | 5.105.0 (gốc) |
| npm | webpack-sources | 3.8.0 (gốc) |
| npm | which | 2.0.2 (gốc) |
| npm | why-is-node-running | 3.2.1 (studio/web) |
| npm | ws | 8.23.0 (gốc) |
| npm | yallist | 3.1.1 (gốc) · 4.0.0 (gốc) |
| npm | zod | 4.6.7 (gốc) |
