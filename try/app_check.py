from streamlit.testing.v1 import AppTest
page = AppTest.from_file("app.py", default_timeout=90).run()
for q in ("How many beds are there?", "And how many rooms are they in?"):
    page.chat_input[0].set_value(q).run()
    print("errors:", [e.value for e in page.exception], len(page.chat_message), page.sidebar.markdown[0].value)
