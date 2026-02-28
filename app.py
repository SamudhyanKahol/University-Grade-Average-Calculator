import streamlit as st
import database
import calculations
import pandas as pd
import plotly.express as px

def main():
    # ensure database exists
    database.init_db()

    st.title("Grade Average Calculator")

    st.subheader("Add a Module or a component of a Module")

    st.text("Beware you can't delete a module/component once added, but you can make the credits 0")

    with st.form("module_form", clear_on_submit=True):
        name = st.text_input("Name")

        credits = st.number_input(
            "Credits",
            min_value=0.0,
            max_value=60.0,
            value=0.0,
            step=2.5
        )

        score = st.number_input(
            "Score (%)",
            min_value=0.0,
            max_value=100.0,
            value=0.0,
            step=0.5
        )

        prediction = st.checkbox("Is this a predicted score?")

        submitted = st.form_submit_button("Add")

        if submitted:
            if name and credits > 0:
                database.add_module(name, credits, score, prediction)
                st.success("Added successfully!")
            else:
                st.warning("Something wrong. Please call the support team.")

    st.divider()

    st.subheader("Your Modules")

    # get all modules/module components from database
    modules = database.get_all_modules()

    if modules:
        df = pd.DataFrame(modules, columns=["ID", "Name", "Credits", "Score", "Prediction"])

        rows = len(df)
        row_heights = 35
        header_height = 40
        editor_height = (rows * row_heights) + header_height

        edited_df = st.data_editor(
            df,
            width="stretch",
            column_config={
                "ID": None,
                "Prediction": st.column_config.CheckboxColumn("Prediction")
            },
            hide_index=True,
            height=editor_height)

        if st.button("Save Changes"):

            original_ids = set(df["ID"])
            edited_ids = set(edited_df["ID"])

            deleted_ids = original_ids - edited_ids
            for id in deleted_ids:
                database.delete_module(id)

            for _, row in edited_df.iterrows():
                database.update_module(
                    row["ID"],
                    row["Name"],
                    row["Credits"],
                    row["Score"],
                    row["Prediction"]
                )
            st.session_state.saved = True
            #st.success("Changes saved!")
            st.rerun()

        avg = calculations.grade_average(modules)
        total_credits = calculations.total_credits(modules)

        avg_so_far = calculations.grade_avg_so_far(modules)
        credits_so_far = calculations.credits_so_far(modules)

        st.subheader(f"Grade Average for {credits_so_far} Credits So Far (Real Scores)")
        st.metric("Grade So Far", f"{avg_so_far:.2f}%")

        pred_avg = calculations.grade_avg_prediction(modules)
        pred_credits = calculations.predicted_credits(modules)

        st.subheader(f"Predicted Grade Average for {pred_credits} Predicted Credits")
        st.metric("Predicted Grade", f"{pred_avg:.2f}%")

        st.subheader(f"Predicted Final Grade Average for {total_credits} Credits")
        st.metric("Overall Predicted Grade", f"{avg:.2f}%")

    else:
        st.info("No modules added yet.")


if __name__ == "__main__":
    main()