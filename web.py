import streamlit as st
import functions

todos = functions.get_todos()

def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions.write_todos(todos)


st.title("Mi aplicación de tareas pendientes")
st.subheader("Esta es mi aplicacion de tareas")
st.write("Esta app es para aumentar su productividad de nuevo")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todo)
        del st.session_state[todo]
        st.rerun()

st.text_input(
     "Nueva tarea",
    placeholder= "Agregar nueva tarea...",
    label_visibility="collapsed",
    on_change=add_todo,
    key="new_todo"
)



