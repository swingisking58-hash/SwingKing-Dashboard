def load_css():

    return """
    <style>

    /* ----------------------------
       Main Background
    ---------------------------- */

    .stApp{
        background-color:#F5F7FA;
        color:#000000;
    }

    /* ----------------------------
       Sidebar
    ---------------------------- */

    section[data-testid="stSidebar"]{
        background:#FFFFFF;
        border-right:1px solid #DDDDDD;
    }

    /* ----------------------------
       Header
    ---------------------------- */

    h1,h2,h3,h4,h5,h6{
        color:#222222;
        font-weight:bold;
    }

    /* ----------------------------
       Metric Cards
    ---------------------------- */

    div[data-testid="metric-container"]{

        background:#FFFFFF;

        border:1px solid #E5E5E5;

        padding:18px;

        border-radius:12px;

        box-shadow:0px 2px 8px rgba(0,0,0,0.08);

    }

    /* ----------------------------
       Buttons
    ---------------------------- */

    .stButton>button{

        width:100%;

        height:50px;

        background:#1976D2;

        color:white;

        border:none;

        border-radius:10px;

        font-size:17px;

        font-weight:bold;

    }

    .stButton>button:hover{

        background:#1565C0;

        color:white;

    }

    /* ----------------------------
       Text Input
    ---------------------------- */

    input{

        background:white !important;

        color:black !important;

        border-radius:10px !important;

        border:1px solid #CCCCCC !important;

    }

    /* ----------------------------
       Select Box
    ---------------------------- */

    div[data-baseweb="select"]{

        background:white;

        color:black;

        border-radius:10px;

    }

    /* ----------------------------
       Slider
    ---------------------------- */

    .stSlider{

        padding-top:15px;

    }

    /* ----------------------------
       DataFrame
    ---------------------------- */

    .stDataFrame{

        background:white;

        border-radius:10px;

    }

    /* ----------------------------
       Table
    ---------------------------- */

    table{

        background:white;

        color:black;

        border-radius:10px;

    }

    /* ----------------------------
       Success Box
    ---------------------------- */

    div[data-baseweb="notification"]{

        border-radius:10px;

    }

    /* ----------------------------
       Footer Hide
    ---------------------------- */

    footer{

        visibility:hidden;

    }

    #MainMenu{

        visibility:hidden;

    }

    </style>
    """