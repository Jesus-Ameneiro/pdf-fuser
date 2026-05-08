import streamlit as st
from pypdf import PdfWriter, PdfReader
import io

st.set_page_config(page_title="PDF Merger", page_icon="📄", layout="centered")

st.title("📄 PDF Merger")
st.write("Upload two or more PDF files and merge them into a single document.")

uploaded_files = st.file_uploader(
    "Upload PDF files",
    type=["pdf"],
    accept_multiple_files=True,
    help="You can upload as many PDFs as you need. Drag to reorder before merging."
)

if uploaded_files:
    st.subheader("📋 File Order")
    st.caption("Files will be merged in the order listed below.")

    for i, f in enumerate(uploaded_files, 1):
        reader = PdfReader(f)
        page_count = len(reader.pages)
        st.markdown(f"**{i}.** `{f.name}` — {page_count} page{'s' if page_count != 1 else ''}")

    output_name = st.text_input("Output filename", value="merged_document.pdf")
    if not output_name.endswith(".pdf"):
        output_name += ".pdf"

    if st.button("🔀 Merge PDFs", type="primary", use_container_width=True):
        try:
            writer = PdfWriter()
            total_pages = 0

            for f in uploaded_files:
                f.seek(0)
                reader = PdfReader(f)
                for page in reader.pages:
                    writer.add_page(page)
                    total_pages += 1

            buffer = io.BytesIO()
            writer.write(buffer)
            buffer.seek(0)

            st.success(f"✅ Merged successfully — {total_pages} total pages from {len(uploaded_files)} files.")
            st.download_button(
                label=f"⬇️ Download {output_name}",
                data=buffer,
                file_name=output_name,
                mime="application/pdf",
                use_container_width=True
            )
        except Exception as e:
            st.error(f"Something went wrong: {e}")
else:
    st.info("👆 Upload at least 2 PDF files to get started.")
