import streamlit as st
from ultralytics import YOLO
from PIL import Image
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Helmet Detection",
    page_icon="🪖",
    layout="wide",
)

MODEL_PATH = Path(__file__).parent / "models" / "best.pt"


@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        st.error(
            "The trained model was not found. Please make sure "
            "`models/best.pt` exists in the GitHub repository."
        )
        st.stop()

    return YOLO(str(MODEL_PATH))


st.title("🪖 Helmet Detection")
st.write(
    "Upload a workplace image to detect helmets, no-helmets, people, and vests."
)

confidence = st.slider(
    "Confidence threshold",
    min_value=0.05,
    max_value=0.95,
    value=0.25,
    step=0.05,
)

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"],
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original image")
        st.image(image, use_container_width=True)

    model = load_model()

    with st.spinner("Running detection..."):
        result = model.predict(
            source=image,
            conf=confidence,
            verbose=False,
        )[0]

    # Ultralytics returns plotted images in BGR order.
    annotated = result.plot()[:, :, ::-1]

    with col2:
        st.subheader("Detection result")
        st.image(annotated, use_container_width=True)

    detections = []

    for box in result.boxes:
        class_id = int(box.cls[0])
        score = float(box.conf[0])

        detections.append(
            {
                "Object": model.names[class_id],
                "Confidence": round(score, 3),
            }
        )

    st.subheader("Detected objects")

    if detections:
        df = pd.DataFrame(detections)
        st.dataframe(df, use_container_width=True, hide_index=True)

        c1, c2 = st.columns(2)
        with c1:
            st.metric("Total detections", len(detections))
        with c2:
            st.metric("Confidence threshold", f"{confidence:.2f}")
    else:
        st.info("No objects detected at the selected confidence threshold.")
