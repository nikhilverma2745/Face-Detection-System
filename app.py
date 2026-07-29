import streamlit as st
from PIL import Image
from face_detection import detect_faces


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="AI Face Detection",
    page_icon="👤",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# --------------------------------------------------
# Custom CSS - Modern UI
# --------------------------------------------------

st.markdown(
    """
    <style>

    /* Main Background */
    .stApp {
        background: linear-gradient(
            135deg,
            #0f172a 0%,
            #1e293b 50%,
            #111827 100%
        );
        color: white;
    }

    /* Hide Streamlit Header */
    header {
        visibility: hidden;
    }

    /* Main Title */
    .main-title {
        text-align: center;
        font-size: 52px;
        font-weight: 800;
        margin-top: 20px;
        margin-bottom: 5px;
        background: linear-gradient(
            90deg,
            #60a5fa,
            #a78bfa,
            #f472b6
        );
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #cbd5e1;
        font-size: 19px;
        margin-bottom: 40px;
    }

    /* Cards */
    .card {
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.15);
        border-radius: 20px;
        padding: 25px;
        backdrop-filter: blur(12px);
        margin-bottom: 20px;
    }

    /* Metric Card */
    .metric-card {
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.15);
        border-radius: 18px;
        padding: 25px;
        text-align: center;
    }

    .metric-number {
        font-size: 42px;
        font-weight: 800;
        color: #60a5fa;
    }

    .metric-label {
        font-size: 16px;
        color: #cbd5e1;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #94a3b8;
        margin-top: 50px;
        padding: 20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# Header
# --------------------------------------------------

st.markdown(
    '<div class="main-title">👤 AI FACE DETECTION</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Detect human faces instantly using Computer Vision and OpenCV'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# Information Cards
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="card">
        <h3>🤖 AI Powered</h3>
        <p>Uses OpenCV computer vision technology.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
        <div class="card">
        <h3>⚡ Fast Detection</h3>
        <p>Detect faces quickly in uploaded images.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
        <div class="card">
        <h3>🎯 Accurate</h3>
        <p>Uses a pre-trained Haar Cascade classifier.</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# Upload Section
# --------------------------------------------------

st.markdown(
    '<div class="card">',
    unsafe_allow_html=True
)

st.subheader("📤 Upload Your Image")

uploaded_file = st.file_uploader(
    "Choose a JPG, JPEG, or PNG image",
    type=["jpg", "jpeg", "png"]
)

st.markdown(
    "</div>",
    unsafe_allow_html=True
)


# --------------------------------------------------
# Face Detection
# --------------------------------------------------

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.markdown(
        "<h3>🔍 Detection Results</h3>",
        unsafe_allow_html=True
    )

    # Detect faces
    detected_image, face_count = detect_faces(image)

    # Display images side by side
    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            "### 🖼️ Original Image"
        )

        st.image(
            image,
            use_container_width=True
        )

    with col2:

        st.markdown(
            "### 🎯 Detected Faces"
        )

        st.image(
            detected_image,
            use_container_width=True
        )


    # --------------------------------------------------
    # Result Metrics
    # --------------------------------------------------

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-number">
                    {face_count}
                </div>
                <div class="metric-label">
                    👥 Faces Detected
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        if face_count > 0:
            status = "Detected"
        else:
            status = "Not Found"

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-number">
                    {status}
                </div>
                <div class="metric-label">
                    🔎 Detection Status
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:

        st.markdown(
            """
            <div class="metric-card">
                <div class="metric-number">
                    AI
                </div>
                <div class="metric-label">
                    🤖 Detection Engine
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    # --------------------------------------------------
    # Success / Warning Message
    # --------------------------------------------------

    if face_count > 0:

        st.success(
            f"✅ Successfully detected {face_count} face(s) in the image!"
        )

    else:

        st.warning(
            "⚠️ No faces were detected. Try uploading a clearer image."
        )


# --------------------------------------------------
# Empty State
# --------------------------------------------------

else:

    st.info(
        "👆 Upload an image above to start face detection."
    )


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown(
    """
    <div class="footer">
        🤖 AI Face Detection System
        <br>
        Built with Python • OpenCV • Streamlit
    </div>
    """,
    unsafe_allow_html=True
)