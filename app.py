import streamlit as st
import pandas as pd
import plotly.graph_objects as go
<<<<<<< HEAD
<<<<<<< HEAD
=======
import os
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
=======
import os
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f

# --- Page Config ---
st.set_page_config(
    page_title="BADD Projects",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Dark Theme Styling ---
st.markdown(
    """
    <style>
        /* Dark background */
        .stApp {
            background-color: #0e1117;
            color: #fafafa;
        }

        /* Sidebar style */
        section[data-testid="stSidebar"] {
            background-color: #1c1f26;
        }

        /* Headers - Centered */
        h1, h2, h3, h4, h5, h6 {
            color: #ff4b4b;
            text-align: center;
        }

        /* Links & Buttons */
        .stButton>button {
            background-color: #ff4b4b;
            color: white;
            border-radius: 8px;
            border: none;
        }
        .stButton>button:hover {
            background-color: #ff7878;
            color: white;
        }

        /* Math section formatting */
        .math-header {
            text-align: center;
            font-weight: bold;
            text-decoration: underline;
            font-size: 22px;
        }
        .math-subheader {
            font-style: italic;
            font-weight: bold;
            font-size: 18px;
        }
        .math-text {
            text-align: left;
            font-size: 16px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# --- Sidebar Navigation ---
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", ["Home", "Nowcasters"])

# --- Home Page ---
if page == "Home":
    st.title("BADD Projects")
    st.markdown(
        """
        Welcome to **BADD Projects** 🚀  

        This site is designed to **educate people curious about quantitative projects** while also 
        showcasing some of the **live quant research and applications** I’ve been working on.  
        From real-time inflation nowcasting to data-driven experiments, the goal is to make complex 
        methods accessible, transparent, and engaging.  

        If you’d like to connect or follow my work more closely, here’s my 
        [LinkedIn profile](https://www.linkedin.com/in/aditya-baddela/).  

        👉 Use the sidebar to explore different projects.  
        For now, you can check out the *Nowcasters* page.
        """
    )

# --- Nowcasters Page ---
elif page == "Nowcasters":
    # Page title and subtitle
    st.title("A Dummy’s Guide to Inflation Nowcasting")
    st.subheader("Tracking inflation in real-time using data, economics, and a bit of Python.")

    # Heading: Introduction
    st.header("Introduction")

    # Load the saved data (adjust path if needed)
<<<<<<< HEAD
<<<<<<< HEAD
    df = pd.read_csv(
        r'/Users/Adi/Desktop/BADD Projects/Nowcaster/A.csv',
        parse_dates=[0],
        index_col=0
    )

=======
    df = pd.read_csv("data/A.csv", parse_dates=[0], index_col=0)
    
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
=======
    df = pd.read_csv("data/A.csv", parse_dates=[0], index_col=0)
    
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
    # --- Plotly Chart (First Attempt) ---
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df.index, y=df["Nowcaster"],
        mode="lines", name="Nowcaster",
        line=dict(color="#ff4b4b", width=2)
    ))
    fig.add_trace(go.Scatter(
        x=df.index, y=df["Inflation"],
        mode="lines", name="Inflation",
        line=dict(color="#1f77b4", width=2)
    ))
    fig.add_hline(y=0, line_dash="dash", line_color="white")
    fig.update_layout(
        title="Nowcaster vs Actual Inflation (Standardised)",
        xaxis_title="Date",
        yaxis_title="Z-scores (30m rolling)",
        template="plotly_dark",
        font=dict(color="white"),
        paper_bgcolor="#0e1117",
        plot_bgcolor="#0e1117",
        legend=dict(bgcolor="rgba(0,0,0,0)")
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("A simple, transparent model that tracks inflation in real time: no waiting for the official data!")

    st.markdown(
        """
        Inflation is one of those numbers everyone talks about, but hardly anyone enjoys waiting for.  

        Official reports like the Consumer Price Index (CPI) are only released once a month, and often revised after the fact.  
        By the time the data arrives, markets have already moved, policymakers are already reacting, and ordinary people are already feeling the effects.  

        **That’s where nowcasting comes in!**  

        Nowcasting is about estimating the present, in real-time, using whatever data is available right now.  
        Instead of waiting for the official release, we combine signals from related indicators like producer prices, import costs, and even consumer sentiment to build a live gauge of inflation pressures.  

        Imagine being able to peek into the future of inflation a few weeks before the “official” numbers land.  
        That’s the idea behind this project, and in the chart above, you can see my attempt to do just that.
        """
    )

    st.header("The Idea")
    st.subheader("The Problem:")
    st.markdown(
        """
        Economic data never arrives in one neat package.  

        - **CPI** (the “headline” number) is monthly and lagged by weeks.  
        - **PPI, import prices, oil** can move violently from month to month.  
        - **Sentiment** adds color but is noisy.  

        Each tells part of the story, but looking at them one by one is like trying to understand a movie from random scenes.  

        What I needed was a way to pull these scattered signals together into a single, continuously updating picture of inflation.
        """
    )

    st.subheader("The Inputs:")
    st.markdown(
        """
        Indicators used (all from ALFRED):  

        - 🏭 PPI (PPIACO).  
        - 🌍 Import Prices (IR).  
<<<<<<< HEAD
<<<<<<< HEAD
=======
        - 🛒 CPI (CPIAUCNS).  
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
=======
        - 🛒 CPI (CPIAUCNS).  
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
        - 💳 PCE Durables (NA000346Q) and Nondurables (NA000348Q).  
        - 🛢️ Oil Prices (MCOILWTICO).  
        - 😀 Consumer Sentiment (UMCSENT).  

        Each input was standardised (rolling z-scores) so they could be compared on the same scale.
        """
    )

    st.subheader("The Combining Machine:")
    st.markdown(
        """
        Think of the model as a statistical blender:  

        - It looks at all the series simultaneously.  
        - It searches for the common trend they share, ignoring idiosyncratic noise.  
        - That shared movement is treated as the “inflation pressure factor.”  
        """
    )

    # --- Math Explanation ---
    st.subheader("The Math Behind It (Optional Deep Dive)")
    with st.expander("Click to expand the mathematical explanation"):
<<<<<<< HEAD
<<<<<<< HEAD

        # Small helper for symbol–description rows
=======
=======
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
        # Section 1: State-Space Model
        st.markdown('<div class="math-header">1. State-Space Formulation</div>', unsafe_allow_html=True)
        st.write(r"We assume there is an unobserved *inflation pressure* factor $f_t$ that drives observed indicators.")

        st.markdown('<div class="math-subheader">State (transition) equation:</div>', unsafe_allow_html=True)
        st.latex(r"f_t = \phi f_{t-1} + \eta_t, \quad \eta_t \sim N(0, Q)")

        st.markdown('<div class="math-subheader">Measurement equation:</div>', unsafe_allow_html=True)
        st.latex(r"x_t = \Lambda f_t + \epsilon_t, \quad \epsilon_t \sim N(0, R)")

        # Definitions as symbol-description rows (no inline LaTeX inside HTML)
        st.markdown('<div class="math-subheader">Definitions</div>', unsafe_allow_html=True)
<<<<<<< HEAD
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
=======
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
        def def_row(symbol_tex: str, text: str):
            c1, c2 = st.columns([1, 6])
            with c1:
                st.latex(symbol_tex)
            with c2:
                st.markdown(text)
<<<<<<< HEAD
<<<<<<< HEAD
    
        # ================================
        # 1. DATA & NOTATION
        # ================================
        st.markdown('<div class="math-header">1. Data & Notation</div>', unsafe_allow_html=True)
    
        st.markdown(
            r"""
            We work with **monthly macroeconomic indicators** such as PPI, import prices, 
            consumption measures, oil prices, and sentiment indices.  
    
            Time is indexed by  
            - $t = 1, 2, \ldots, T$ (months),  
    
            and we have  
            - $N$ indicators (e.g. PPI, imports, PCE durables, PCE nondurables, oil, sentiment).
            """,
            unsafe_allow_html=True,
        )
    
        st.markdown(
            r"""
            Let $y_{i,t}$ be the **raw value** of indicator $i$ at time $t$.  
            Each series is transformed into a **30-month rolling z-score**:
            """,
            unsafe_allow_html=True,
        )
    
        st.latex(r"x_{i,t} = \frac{y_{i,t} - \mu_{i,t}^{(30)}}{\sigma_{i,t}^{(30)}}")
    
        st.markdown(
            r"""
            where:
            """,
            unsafe_allow_html=True,
        )
        def_row(r"\mu_{i,t}^{(30)}", "30-month rolling mean of series $i$ up to time $t$")
        def_row(r"\sigma_{i,t}^{(30)}", "30-month rolling standard deviation of series $i$ up to time $t$")
    
        st.markdown(
            r"""
            We then **stack** these standardised indicators into a vector:
            """,
            unsafe_allow_html=True,
        )
    
        st.latex(
            r"""
            x_t =
            \begin{bmatrix}
            x_{1,t} \\
            x_{2,t} \\
            \vdots \\
            x_{N,t}
            \end{bmatrix}
            \in \mathbb{R}^N
            """
        )
    
        st.markdown(
            r"""
            This $x_t$ is the data the model actually sees at each time $t$.
            """,
            unsafe_allow_html=True,
        )
    
        # ================================
        # 2. THE LATENT FACTOR IDEA
        # ================================
        st.markdown('<div class="math-header">2. The Latent Inflation Factor</div>', unsafe_allow_html=True)
    
        st.markdown(
            r"""
            We assume there is a **single unobserved factor** driving the common movement in all indicators:  
    
            - $f_t$: the latent **inflation pressure factor** at time $t$.
    
            It is **not directly observed**, but it leaves a footprint in all the $x_{i,t}$.  
            The goal of the model is to **recover $f_t$ in real time**, and use it as the Nowcaster.
            """,
            unsafe_allow_html=True,
        )
    
        # ================================
        # 3. DYNAMIC FACTOR MODEL (STATE-SPACE FORM)
        # ================================
        st.markdown('<div class="math-header">3. Dynamic Factor Model (State-Space Form)</div>', unsafe_allow_html=True)
    
        st.markdown(
            r"""
            The Dynamic Factor Model is written in **state-space form**, with:
            - a **state (transition) equation** describing how the latent factor evolves over time, and  
            - a **measurement equation** linking the factor to the observed indicators.
            """,
            unsafe_allow_html=True,
        )
    
        # --- 3.1 State Equation ---
        st.markdown('<div class="math-subheader">3.1 State (Transition) Equation</div>', unsafe_allow_html=True)
    
        st.latex(r"f_t = \phi f_{t-1} + \eta_t")
    
        st.markdown(
            r"""
            where:
            """,
            unsafe_allow_html=True,
        )
        def_row(r"f_t", "latent inflation pressure factor at time $t$")
        def_row(r"\phi", "persistence parameter (how much $f_t$ depends on $f_{t-1}$)")
        def_row(r"\eta_t", "process noise, with $\\eta_t \\sim \\mathcal{N}(0, Q)$")
        def_row(r"Q", "variance of shocks to the factor (scalar, since $f_t$ is 1-dimensional)")
    
        st.markdown(
            r"""
            Intuition:  
            - If $|\phi|$ is close to 1, the factor is **persistent** and evolves smoothly.  
            - Larger $Q$ means the factor is more **volatile** and can jump more in response to shocks.
            """,
            unsafe_allow_html=True,
        )
    
        # --- 3.2 Measurement Equation ---
        st.markdown('<div class="math-subheader">3.2 Measurement Equation</div>', unsafe_allow_html=True)
    
        st.latex(r"x_t = \Lambda f_t + \epsilon_t")
    
        st.markdown(
            r"""
            We assume each standardised indicator is a noisy linear function of the common factor:
            """,
            unsafe_allow_html=True,
        )
    
        def_row(r"x_t", r"vector of standardised indicators at time $t$ ($x_t \in \mathbb{R}^N$)")
        def_row(
            r"\Lambda",
            r"loading vector of size $N \times 1$: $\Lambda = [\lambda_1, \lambda_2, \ldots, \lambda_N]'$"
        )

        def_row(r"\lambda_i", "loading of indicator $i$ on the common factor")
        def_row(r"\epsilon_t", r"idiosyncratic noise, with $\epsilon_t \sim \mathcal{N}(0, R)$")
        def_row(
            r"R",
            r"measurement error covariance matrix, usually diagonal: "
            r"$R = \text{diag}(\sigma_1^2, \ldots, \sigma_N^2)$"
        )
    
        st.markdown(
            r"""
            Interpretation:
            - Large $|\lambda_i|$ means indicator $i$ comoves strongly with the common factor.  
            - Large $\sigma_i^2$ means indicator $i$ is **noisy** and therefore less informative about $f_t$.
            """,
            unsafe_allow_html=True,
        )
    
        # ================================
        # 4. ESTIMATION VIA THE KALMAN FILTER
        # ================================
        st.markdown('<div class="math-header">4. Estimation via the Kalman Filter</div>', unsafe_allow_html=True)
    
        st.markdown(
            r"""
            The state-space representation allows us to use the **Kalman filter** to estimate $f_t$ in real time.  
    
            At each time $t$ we maintain:
            """,
            unsafe_allow_html=True,
        )
    
        def_row(r"\hat f_{t|t-1}", "prediction of the factor at time $t$ given data up to $t-1$")
        def_row(r"\hat f_{t|t}", "updated estimate of the factor at time $t$ after seeing $x_t$")
        def_row(r"P_{t|t-1}", "variance of the prediction error for $\hat f_{t|t-1}$")
        def_row(r"P_{t|t}", "variance of the estimation error for $\hat f_{t|t}$")
    
        # --- 4.1 Prediction Step ---
        st.markdown('<div class="math-subheader">4.1 Prediction Step</div>', unsafe_allow_html=True)
    
        st.markdown(
            r"""
            Given $\hat f_{t-1|t-1}$ and $P_{t-1|t-1}$, we first **predict** the factor forward using the state equation:
            """,
            unsafe_allow_html=True,
        )
    
        st.latex(r"\hat f_{t|t-1} = \phi \hat f_{t-1|t-1}")
        st.latex(r"P_{t|t-1} = \phi^2 P_{t-1|t-1} + Q")
    
        st.markdown(
            r"""
            This gives a **prior** for inflation pressure at time $t$ before seeing the new data $x_t$.
            """,
            unsafe_allow_html=True,
        )
    
        # --- 4.2 Update Step ---
        st.markdown('<div class="math-subheader">4.2 Update Step</div>', unsafe_allow_html=True)
    
        st.markdown(
            r"""
            Once the new indicators $x_t$ are released, we **update** the prediction using the measurement equation.
            """,
            unsafe_allow_html=True,
        )
    
        st.latex(r"\hat x_{t|t-1} = \Lambda \hat f_{t|t-1}")
        st.latex(r"S_t = \Lambda P_{t|t-1} \Lambda' + R")
        st.latex(r"K_t = P_{t|t-1} \Lambda' S_t^{-1}")
        st.latex(r"\hat f_{t|t} = \hat f_{t|t-1} + K_t \big( x_t - \hat x_{t|t-1} \big)")
        st.latex(r"P_{t|t} = (1 - K_t \Lambda) P_{t|t-1}")
    
        st.markdown(
            r"""
            where:
            """,
            unsafe_allow_html=True,
        )
        def_row(r"\hat x_{t|t-1}", "model's forecast of the indicators before seeing $x_t$")
        def_row(r"S_t", "covariance matrix of the forecast error in $x_t$")
        def_row(r"K_t", "Kalman gain: how strongly we adjust the factor in response to new data")
    
        st.markdown(
            r"""
            Intuition:
            - $x_t - \hat x_{t|t-1}$ is the **surprise** in the data release at time $t$.  
            - If indicators are precise (small $R$), the Kalman gain $K_t$ is large and the factor reacts strongly.  
            - If indicators are noisy, $K_t$ is small and the factor moves more cautiously.  
    
            In practice, the red “Nowcaster” line in the chart is just the sequence of filtered estimates:
            """,
            unsafe_allow_html=True,
        )
    
        st.latex(r"\hat f_{1|1},\ \hat f_{2|2},\ \ldots,\ \hat f_{T|T}")

=======
=======
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f

        def_row(r"f_t", "latent (unobserved) inflation pressure")
        def_row(r"x_t", "vector of standardised indicators (PPI, imports, oil, sentiment, etc.)")
        def_row(r"\Lambda", "loadings linking the factor to each observable series")
        def_row(r"\eta_t,\ \epsilon_t", "shocks (process & measurement noise)")

        # Section 2: Kalman Filtering
        st.markdown('<div class="math-header">2. Kalman Filtering</div>', unsafe_allow_html=True)
        st.write(r"Since $f_t$ is unobserved, we estimate it recursively:")

        st.markdown('<div class="math-subheader">Prediction step</div>', unsafe_allow_html=True)
        st.latex(r"\hat f_{t|t-1} = \phi \hat f_{t-1|t-1}, \quad P_{t|t-1} = \phi P_{t-1|t-1}\phi' + Q")

        st.markdown('<div class="math-subheader">Update step (with new data $x_t$)</div>', unsafe_allow_html=True)
        st.latex(r"K_t = P_{t|t-1} \Lambda' (\Lambda P_{t|t-1} \Lambda' + R)^{-1}")
        st.latex(r"\hat f_{t|t} = \hat f_{t|t-1} + K_t (x_t - \Lambda \hat f_{t|t-1})")
        st.latex(r"P_{t|t} = (I - K_t \Lambda) P_{t|t-1}")

        st.write(r"The Kalman gain $K_t$ tells us how much weight to put on new data vs the prior estimate.")

        # Section 3: Why This Matters
        st.markdown('<div class="math-header">3. Why This Matters for Nowcasting</div>', unsafe_allow_html=True)
        st.markdown(
            """
            - The **latent factor** smooths out noise across many indicators.  
            - The **Kalman filter** ensures updates happen immediately when new data is released.  
            - The model is **transparent**: we can see which inputs load most heavily on the factor.  
            """,
            unsafe_allow_html=False
        )
        st.write(r"In practice, the red line (“Nowcaster”) is just the sequence of $\hat f_{t|t}$ values, our best real-time estimate of inflation pressure.")
<<<<<<< HEAD
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
=======
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f


    st.subheader("The Output:")
    st.markdown(
        """
        The model gives me:  

        - 📈 A single factor series = my Inflation Nowcaster.  
        - 🎯 Confidence bands = how uncertain the estimate is.  
        - 🕒 Timeliness: updates immediately when new input data is released.  
        """
    )

    # --- Results and evaluation (rest of your original code) ---
    st.header("My Results")

<<<<<<< HEAD
<<<<<<< HEAD
    df_flipped = pd.read_csv(
        r'/Users/Adi/Desktop/BADD Projects/Nowcaster/B.csv',
        parse_dates=[0],
        index_col=0
    )
=======
    df_flipped = pd.read_csv("data/B.csv", parse_dates=[0], index_col=0)
    
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
=======
    df_flipped = pd.read_csv("data/B.csv", parse_dates=[0], index_col=0)
    
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=df_flipped.index, y=df_flipped["Nowcaster"],
        mode="lines", name="Nowcaster",
        line=dict(color="#ff4b4b", width=2)
    ))
    fig2.add_trace(go.Scatter(
        x=df_flipped.index, y=df_flipped["Inflation"],
        mode="lines", name="Inflation",
        line=dict(color="#1f77b4", width=2)
    ))
    fig2.add_hline(y=0, line_dash="dash", line_color="white")
    fig2.update_layout(
        title="Nowcaster vs Actual Inflation (Standardised, Flipped)",
        xaxis_title="Date",
        yaxis_title="Z-scores (30m rolling)",
        template="plotly_dark",
        font=dict(color="white"),
        paper_bgcolor="#0e1117",
        plot_bgcolor="#0e1117",
        legend=dict(bgcolor="rgba(0,0,0,0)")
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("My first attempt: the nowcaster moves in the wrong direction.")
    st.markdown(
        """
        - **RMSE**: 4.072  
        - **MAE**: 3.359  
        - **R²**: -8.642  
        - **Correlation**: -0.856  
        - **Directional Accuracy**: 21.05%  
        """
    )
    st.markdown(
        """
        On the surface, these results are terrible.  
        But the correlation tells a more interesting story: the nowcaster was actually tracking inflation closely, just with the wrong sign.  
        """
    )

    # --- Flipped Attempt ---
<<<<<<< HEAD
<<<<<<< HEAD
    df_attempt = pd.read_csv(
        r'/Users/Adi/Desktop/BADD Projects/Nowcaster/A.csv',
        parse_dates=[0],
        index_col=0
    )
=======
    df_attempt = pd.read_csv("data/A.csv", parse_dates=[0], index_col=0)
    
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
=======
    df_attempt = pd.read_csv("data/A.csv", parse_dates=[0], index_col=0)
    
>>>>>>> 0f8e4977236812cfd6d56aef30745c4613851e5f
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(
        x=df_attempt.index, y=df_attempt["Nowcaster"],
        mode="lines", name="Nowcaster",
        line=dict(color="#ff4b4b", width=2)
    ))
    fig1.add_trace(go.Scatter(
        x=df_attempt.index, y=df_attempt["Inflation"],
        mode="lines", name="Inflation",
        line=dict(color="#1f77b4", width=2)
    ))
    fig1.add_hline(y=0, line_dash="dash", line_color="white")
    fig1.update_layout(
        title="Nowcaster vs Actual Inflation (Standardised, First Attempt)",
        xaxis_title="Date",
        yaxis_title="Z-scores (30m rolling)",
        template="plotly_dark",
        font=dict(color="white"),
        paper_bgcolor="#0e1117",
        plot_bgcolor="#0e1117",
        legend=dict(bgcolor="rgba(0,0,0,0)")
    )
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("After flipping the sign: much better correlation and directional accuracy.")
    st.markdown(
        """
        - **RMSE**: 1.900  
        - **MAE**: 1.526  
        - **R²**: -1.100  
        - **Correlation**: 0.856  
        - **Directional Accuracy**: 78.62%  
        """
    )
    st.markdown(
        """
        The raw error metrics still don’t look great, but the correlation (0.86) and directional accuracy (nearly 80%)  
        show the model is very good at capturing the *shape* of inflation, especially turning points.
        """
    )
    # --- Feature Importance Section ---
    st.header("Feature Importance")
    
    # Hard-coded results from your model
    importance_data = {
        "PPIACO": 0.999999,
        "IR": 0.958142,
        "NA000348Q": 0.386757,
        "NA000346Q": 0.348557,
        "MCOILWTICO": 0.020895,
        "UMCSENT": 0.001839
    }
    
    importance_df = pd.DataFrame(list(importance_data.items()), columns=["Feature", "R² with Factor"])
    importance_df = importance_df.sort_values(by="R² with Factor", ascending=True)
    
    # Plotly bar chart
    import plotly.express as px
    fig_imp = px.bar(
        importance_df,
        x="R² with Factor",
        y="Feature",
        orientation="h",
        text=importance_df["R² with Factor"].round(3),
        color="R² with Factor",
        color_continuous_scale="Reds",
        title=" "
    )
    
    fig_imp.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0e1117",
        plot_bgcolor="#0e1117",
        font=dict(color="white"),
        title_x=0.5
    )
    
    st.plotly_chart(fig_imp, use_container_width=True)
    
    # Expanded commentary
    st.markdown(
        """
        The feature importance chart highlights **how much each indicator moves with the common inflation factor** 
        extracted by the Dynamic Factor Model.  
    
        🔎 **Key Insights:**  
    
        - **Producer Prices (PPIACO)** dominate the model with an almost perfect $R^2 \\approx 1.0$.  
          This suggests the latent inflation factor is essentially capturing producer price movements.  
          Since producer prices are upstream in the supply chain, this makes sense: they’re often the earliest, cleanest signal of inflation pressure.  
    
        - **Import Prices (IR)** are the **second most important driver** with $R^2 \\approx 0.96$.  
          This reflects how global cost shocks (like exchange rates, shipping, and commodity prices) directly influence domestic inflation.  
          It also shows the model is heavily supply-driven, not just demand-driven.  
    
        - **Consumer Spending: PCE Nondurables (NA000348Q) & Durables (NA000346Q)** contribute moderately ($R^2$ around 0.35–0.39).  
          These reflect domestic demand channels. Their presence indicates the factor is not purely cost-push, but demand effects are secondary to supply-side shocks.  
    
        - **Oil Prices (MCOILWTICO)**, somewhat surprisingly, show **very low importance** ($R^2 \\approx 0.02$).  
          Despite oil being a classic inflation driver, its high volatility and short-term swings make it less correlated with the smoother, persistent factor the Kalman filter extracts.  
          In other words, oil matters, but not in a way that lines up neatly with the common inflation trend.  
    
        - **Consumer Sentiment (UMCSENT)** adds **virtually no explanatory power** ($R^2 \\approx 0.002$).  
          This makes sense: sentiment is noisy, can be influenced by many non-inflation factors, and often leads or lags actual price dynamics in inconsistent ways.  
    
        ⚖️ **Overall Message:**  
        The Nowcaster is primarily a **cost-push inflation tracker**, with producer prices and import prices driving the show.  
        Domestic demand indicators add some depth, but softer signals like sentiment and volatile series like oil play a very minor role.  
    
        This transparency is powerful: it tells us the model isn’t a black box.  
        Instead, it clearly leans on hard, upstream price data to anticipate where inflation is heading, while treating noisy or less informative signals with much lower weight.
        """
    )
    
    st.header("Conclusion")

    st.markdown(
        """
        Building this nowcaster has been a journey in learning how messy, noisy economic data can be shaped 
        into something coherent. At first, the model seemed completely wrong, it moved in the opposite 
        direction of inflation. But that mistake turned into a lesson: once I flipped the sign, the factor 
        tracked inflation’s ups and downs with surprising accuracy, showing that the underlying logic was sound.  
    
        Along the way, I learnt how powerful state-space models and the Kalman filter can be for real-time 
        tracking, and how important it is to respect the timing of data releases. The feature importance 
        analysis was especially revealing: the model leaned almost entirely on **producer prices and import prices**, 
        making clear that this version of the nowcaster is mostly a story of **cost-push inflation**. Other 
        signals, like consumer spending or sentiment, added little, a reminder that not every indicator carries 
        the same weight once the math does its work.  
    
        Of course, not everything worked perfectly. Oil prices, usually a star in inflation narratives, barely 
        registered in the model, and the error metrics looked poor when judged against magnitudes rather than 
        directions. Still, these shortcomings highlight where the model could be pushed further: exploring 
        multiple factors to separate supply and demand forces, experimenting with alternative data 
        transformations, or even blending in market-based expectations.  
    
        In the end, this first attempt showed me that a simple, transparent nowcaster can capture the **shape 
        and turning points of inflation** in real time. It isn’t perfect, but it lays a foundation for a 
        stronger, more nuanced approach, one that can evolve into a genuinely useful tool for understanding 
        inflation as it happens.
        """
    )
