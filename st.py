import streamlit as st

st.set_page_config(page_title="Library System")

st.title("📚 Mini Library Management System")

# Initialize library storage
if "library" not in st.session_state:
    st.session_state.library = []


# -------- Add Book --------
st.header("Add Book")

title = st.text_input("Book Title")
author = st.text_input("Author Name")

if st.button("Add Book"):
    if title and author:
        st.session_state.library.append({
            "title": title,
            "author": author,
            "available": True
        })
        st.success("Book added successfully!")


# -------- View Books --------
st.header("Library Books")

if st.session_state.library:

    for i, book in enumerate(st.session_state.library):

        status = "Available" if book["available"] else "Borrowed"

        col1, col2, col3 = st.columns([4,2,2])

        with col1:
            st.write(f"**{book['title']}** by {book['author']}")

        with col2:
            st.write(status)

        with col3:

            if book["available"]:
                if st.button("Borrow", key=f"borrow{i}"):
                    st.session_state.library[i]["available"] = False
                    st.rerun()

            else:
                if st.button("Return", key=f"return{i}"):
                    st.session_state.library[i]["available"] = True
                    st.rerun()

else:
    st.info("No books in library yet.")