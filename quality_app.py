import streamlit as st
import cv2
import numpy as np

from quality_assessment import quality_gate

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Fingerprint Quality Control",
    page_icon="📱",
    layout="wide"
)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("⚙ Quality Thresholds")

blur_threshold = st.sidebar.slider(
    "Blur Threshold", 10, 300, 100
)

brightness_min = st.sidebar.slider(
    "Minimum Brightness", 0, 100, 40
)

brightness_max = st.sidebar.slider(
    "Maximum Brightness", 150, 255, 210
)

glare_threshold = st.sidebar.slider(
    "Glare Threshold", 0.01, 0.20, 0.05
)

roi_threshold = st.sidebar.slider(
    "ROI Threshold", 0.05, 0.50, 0.15
)

ridge_threshold = st.sidebar.slider(
    "Ridge Threshold", 5, 30, 15

)

# --------------------------------------------------
# Main Page
# --------------------------------------------------

st.title("📱 Fingerprint Quality Control")

st.markdown(
    "### Contactless Fingerprint Image Quality Assessment"
)

uploaded_file = st.file_uploader(
    "📤 Upload Fingerprint Image",
    type=["png", "jpg", "jpeg"]
)

# --------------------------------------------------
# Run Assessment
# --------------------------------------------------

if uploaded_file is not None:

    file_bytes = np.asarray(
        bytearray(uploaded_file.read()),
        dtype=np.uint8
    )

    image = cv2.imdecode(
        file_bytes,
        cv2.IMREAD_COLOR
    )

    result = quality_gate(
    image,
    blur_threshold=blur_threshold,
    brightness_min=brightness_min,
    brightness_max=brightness_max,
    glare_threshold=glare_threshold,
    roi_threshold=roi_threshold,
    ridge_threshold=ridge_threshold
    )

    left_col, right_col = st.columns([1, 1.2])

    # ==========================================
    # LEFT COLUMN
    # ==========================================

    with left_col:

        st.subheader("Uploaded Fingerprint")

        st.image(
            cv2.cvtColor(image, cv2.COLOR_BGR2RGB),
            use_container_width=True
        )

    # ==========================================
    # RIGHT COLUMN
    # ==========================================

    with right_col:

        st.subheader("Overall Quality")

        if result["passed"]:

            st.success(
                f"✅ PASSED\n\nComposite Score: {result['composite_score']} / 100"
            )

        else:

            st.error(
                f"❌ REJECTED\n\nComposite Score: {result['composite_score']} / 100"
            )

        st.divider()

        st.subheader("Quality Checks")

        blur = "❌ FAIL" if result["blur"]["is_blurry"] else "✅ PASS"

        bright = (
            "❌ FAIL"
            if (
                result["brightness"]["too_dark"]
                or result["brightness"]["too_bright"]
            )
            else "✅ PASS"
        )

        glare = (
            "❌ FAIL"
            if result["glare"]["has_glare"]
            else "✅ PASS"
        )

        roi = (
            "✅ PASS"
            if result["roi"]["roi_complete"]
            else "❌ FAIL"
        )

        ridge = (
            "✅ PASS"
            if result["ridge"]["ridges_clear"]
            else "❌ FAIL"
        )

        st.write(
            f"**Blur:** {blur} "
            f"(Score: {result['blur']['blur_score']:.2f})"
        )

        st.write(
            f"**Brightness:** {bright} "
            f"(Value: {result['brightness']['brightness']:.2f})"
        )

        st.write(
            f"**Glare:** {glare} "
            f"(Ratio: {result['glare']['glare_fraction']:.4f})"
        )

        st.write(
            f"**ROI Completeness:** {roi} "
            f"(Coverage: {result['roi']['roi_fraction']:.4f})"
        )

        st.write(
            f"**Ridge Clarity:** {ridge} "
            f"(Score: {result['ridge']['ridge_score']:.2f})"
        )

        st.divider()
        
        st.subheader("Quality Scores")
        
        st.write("### Blur Score")
        st.progress(min(result["blur"]["blur_score"] / 200, 1.0))
        st.write(f'{result["blur"]["blur_score"]:.2f}')

        st.write("### Brightness")
        st.progress(min(result["brightness"]["brightness"] / 255, 1.0))
        st.write(f'{result["brightness"]["brightness"]:.2f}')

        st.write("### Glare")
        st.progress(max(0.0, 1.0 - result["glare"]["glare_fraction"] / 0.05))
        st.write(f'{result["glare"]["glare_fraction"]:.4f}')

        st.write("### ROI Completeness")
        st.progress(min(result["roi"]["roi_fraction"] / 0.30, 1.0))
        st.write(f'{result["roi"]["roi_fraction"]:.4f}')

        st.write("### Ridge Clarity")
        st.progress(min(result["ridge"]["ridge_score"] / 1500, 1.0))
        st.write(f'{result["ridge"]["ridge_score"]:.2f}')
        

        st.download_button(
            "📄 Download Quality Report",
            data=str(result),
            file_name="quality_report.txt",
            mime="text/plain"
        )

        st.subheader("Guidance")

        st.info(result["guidance"])
        
        st.markdown("---")

        st.caption(
            "Contactless Fingerprint Quality Control System | "
            "Computer Vision | OpenCV | Streamlit"
        )