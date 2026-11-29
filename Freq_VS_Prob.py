import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import streamlit as st
from itertools import combinations
from streamlit_option_menu import option_menu

with st.sidebar:
        selected= option_menu(menu_title="Main",
        options=["Frequency_distribution Probability_distribution"]
                  ,icons=["house"],menu_icon="cast",default_index=0)
        
if selected=="Frequency_distribution Probability_distribution":
    st.text(" ")

st.subheader("Frequency_distribution Probability_distribution")
Frequency_distribution   =["Oragnize raw data into table form",
    "Are Jumpstart to graphs",
    "Show what actually happend(REALITY)"]
Probability_distribution =["Describe what will probability happedn based on assigned probability for every possible outcome.",
    """All probabilities are between impossible to certain
   <span style="color:cyan">0-1 inclusive</span>. 
    <br><span style="color:yellow">Sum up to 1</span> 
    <br>
    | area under curve is 1<br><hr>
    eg: roll a die$\\frac{
    \\textcolor{red}{\\overbrace{\\boxed{\\Huge \\text{1 + 1 + 1 + 1 + 1 + 1}}}^{\\Huge 1 , 2, 3 ,4 ,5 ,6}}}{\\Huge \\textcolor{cyan}{6}}=1$
    <hr>
    <table><th>X</th><th>Probability Distribution<br>P(X)-Roll once</th><th>Frequency-Distribution<br>-Counts Roll 30Times</th>
    <th>Why do we need it and what's the use case?</th>
        <tr><td>1</td><td>$\\frac{1}{6}$</td><td>7</td><td>Business|sales</td></tr>
        <tr><td>2</td><td>$\\frac{1}{6}$</td><td>5</td><td>Insurance</td></tr>
        <tr><td>3</td><td>$\\frac{1}{6}$</td><td>6</td><td>Medical</td></tr>
        <tr><td>4</td><td>$\\frac{1}{6}$</td><td>5</td><td>Weather|Stocks</td></tr>
        <tr><td>5</td><td>$\\frac{1}{6}$</td><td>4</td><td>Daily life</td></tr>
        <tr><td>6</td><td>$\\frac{1}{6}$</td><td>3</td><td>Risk|engineering</td></tr>
    <tr><td>Die <br>6_Sides</td>
            <td style="color:cyan;background-color:indigo">Theoretically <br>equal probability<br>prep work done</td>
            <td style="color:black;background-color:cyan">Actually happen  <br>unless scaled up 1m</td>
            <td style="color:yellow;background-color:black">descion | prediction</td></tr>
    </table>
    """,
                           "Can be in table form,graph,or even a formula"]
df_style=pd.DataFrame({"Frequency_distribution":Frequency_distribution,"Probability_distribution":Probability_distribution}).style.\
set_table_styles([{"selector":"th","props":"border:solid yellow 2px"},
                  {"selector":"td","props":"border:dotted cyan 1.4px"},
                  {"selector":" ","props":"border:solid yellow 2px"}])

st.image("Frequency_Prob.png",output_format="PNG")

st.subheader("Discrete VS Continuous ")
st.image("Discrete_VS_Continuous.png",output_format="PNG")


st.subheader("General Discrete Distribution Mean Std Calculation Template ")
st.image("general.png",output_format="PNG")

st.subheader("Binomial Distribution-Overview ")
st.image("bindis.png",output_format="PNG")


st.subheader("Binomial Distribution-4 Conditions")
st.markdown(":red[Binomial Visualized Using Choice in Python]")
st.page_link("https://binomialformuladerivationapp-achrkiiqc3edxthcrgnmx6.streamlit.app/", label="Binomial Visualized", icon="🌎")
st.text("4 Conditions to meet")
st.image("4conditions.png",output_format="PNG")
st.text("Matrix Illustration")
st.image("PascalTri.png",output_format="PNG")
st.text("Matrix Check-Cross 2 out of 5 Illustration")
st.image("pasc1.png",output_format="PNG")
st.text("Formula Derivation- 5c3=4c2+4c3")
st.image("Pasc-two.png",output_format="PNG")
st.image("pasc-3.png",output_format="PNG")
st.text("Formula Solving Tricks")
st.image("combtricks.png",output_format="PNG")
st.text("Matrix Dice Roll 6*6=6^2")
st.image("die.png",output_format="PNG")

st.subheader("Uniform Distribution")
st.image("uniform.png",output_format="PNG")

st.subheader("Uniform Distribution-Variance Formula Derivation")
st.image("Univar1.png",output_format="PNG")
st.image("Univar2.png",output_format="PNG")
st.image("Univar3.png",output_format="PNG")
st.image("Univar4.png",output_format="PNG")



