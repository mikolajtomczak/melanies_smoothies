# Import python packages
import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark.functions import col

# Write directly to the app
st.title(f"Customize Your Smoothie! :+1: :cup_with_straw:")
st.write(
  """Choose the fruits you want in your custmo Smoothie!
  """
)


import streamlit as st

name_on_order = st.text_input("Name your Smoothie", "Sample name")
st.write("Your smoothie name is", name_on_order)


##import streamlit as st

#option = st.selectbox(
#'What is your faivourite fruit?',
#('Banana', 'Strawberries', 'Peaches'))

#st.write('You fav fruit is:', option)


session = get_active_session()

my_dataframe = session.table("smoothies.public.fruit_options").select(col('fruit_name'))
#st.dataframe(data=my_dataframe, use_container_width=True)


ingredients_list = st.multiselect(
'Choose up to 5 ingredients:'
, my_dataframe
, max_selections=5
)
if ingredients_list:
    st.write(ingredients_list)
    st.text(ingredients_list)
    
    ingredients_string=''

    for fruit_chosen in  ingredients_list:
        ingredients_string += fruit_chosen + ' '

    st.write(ingredients_string)



    my_insert_stmt = """ insert into smoothies.public.orders(ingredients,name_on_order)
                    values ('""" + ingredients_string + """','"""+name_on_order+"""')"""
    time_to_insert = st.button ('Submit order')

    st.write(my_insert_stmt)

    if time_to_insert:
        session.sql(my_insert_stmt).collect()
        st.success('Your Smoothie is ordered!', icon="✅")
