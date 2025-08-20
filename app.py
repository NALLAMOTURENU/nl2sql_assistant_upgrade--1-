import streamlit as st
import os
from dotenv import load_dotenv
from langchain.agents.agent_toolkits import create_sql_agent
from langchain.agents.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_openai import ChatOpenAI
import pandas as pd
import time
from datetime import datetime

from db_manager import DBManager, COMMON_DB_TEMPLATES

# Page configuration
st.set_page_config(
    page_title="🤖 NL to SQL Assistant",
    page_icon="🗃️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    /* Dark theme styling */
    .stApp {
        background-color: #1a1a1a;
        color: #ffffff;
    }
    
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #6366f1;
        text-align: center;
        margin-bottom: 1rem;
    }
    
    .sub-header {
        font-size: 1rem;
        color: #9ca3af;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .stats-card {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .stats-card h3 {
        margin: 0;
        font-size: 2rem;
        font-weight: bold;
    }
    
    .stats-card p {
        margin: 5px 0 0 0;
        font-size: 0.9rem;
        opacity: 0.9;
    }
    
    .sql-output {
        background: #0f172a;
        color: #e2e8f0;
        padding: 20px;
        border-radius: 10px;
        font-family: 'Courier New', monospace;
        border: 1px solid #334155;
        margin: 10px 0;
    }
    
    .sidebar-content {
        background: #2d3748;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        border: 1px solid #4a5568;
    }
    
    .example-button {
        background: #374151;
        color: #f9fafb;
        border: 1px solid #6b7280;
        border-radius: 8px;
        padding: 10px 15px;
        margin: 5px;
        cursor: pointer;
        transition: all 0.2s;
    }
    
    .example-button:hover {
        background: #4b5563;
        border-color: #6366f1;
    }
    
    .query-input {
        background: #374151;
        color: #f9fafb;
        border: 1px solid #6b7280;
        border-radius: 8px;
        padding: 15px;
        font-size: 16px;
        min-height: 120px;
        resize: vertical;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #1f2937;
    }
    
    .css-1d391kg .stSelectbox > div > div {
        background-color: #374151;
        color: #f9fafb;
    }
    
    .css-1d391kg .stTextInput > div > div > input {
        background-color: #374151;
        color: #f9fafb;
        border: 1px solid #6b7280;
    }
    
    /* Main content area */
    .main .block-container {
        padding-top: 2rem;
        max-width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'query_history' not in st.session_state:
    st.session_state.query_history = []
if 'db_manager' not in st.session_state:
    st.session_state.db_manager = DBManager()
if 'agent' not in st.session_state:
    st.session_state.agent = None

def initialize_database():
    """Initialize database connection and agent"""
    try:
        load_dotenv()
        OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
        
        if not OPENAI_API_KEY:
            st.error("⚠️ OpenAI API Key not found. Please set it in your .env file.")
            return False
            
        # Get database URL from sidebar
        database_url = st.session_state.get('database_url', '')
        
        if not database_url:
            st.error("Please enter a database URL.")
            return False

        success, message = st.session_state.db_manager.connect_database(database_url)
        if not success:
            st.error(f"❌ {message}")
            return False
        
        # Initialize LLM
        llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0, openai_api_key=OPENAI_API_KEY)
        
        # Create toolkit and agent
        db_langchain = st.session_state.db_manager.db
        toolkit = SQLDatabaseToolkit(db=db_langchain, llm=llm)
        agent = create_sql_agent(llm=llm, toolkit=toolkit, agent_type="openai-tools", verbose=True)
        
        st.session_state.agent = agent
        
        return True
    except Exception as e:
        st.error(f"❌ An unexpected error occurred during initialization: {str(e)}")
        return False

def natural_language_to_sql(question: str) -> dict:
    """Convert natural language to SQL"""
    try:
        start_time = time.time()
        response = st.session_state.agent.invoke({"input": question})
        end_time = time.time()
        
        return {
            "success": True,
            "sql_query": response["output"],
            "execution_time": round(end_time - start_time, 2),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

def get_table_info():
    """Get database table information"""
    try:
        if st.session_state.db_manager.db:
            return st.session_state.db_manager.get_table_info()
        return "No database connection"
    except Exception as e:
        return f"Error: {str(e)}"

# Sidebar
st.sidebar.title("🔧 Configuration")

with st.sidebar:
    st.markdown('<div class="sidebar-content">', unsafe_allow_html=True)
    
    # Database Configuration
    st.subheader("📊 Database Setup")
    
    db_type = st.selectbox(
        "Select Database Type",
        options=list(COMMON_DB_TEMPLATES.keys()),
        index=list(COMMON_DB_TEMPLATES.keys()).index("SQLite (File)") # Default to SQLite (File)
    )
    default_url = COMMON_DB_TEMPLATES[db_type]
    database_url = st.text_input(
        "Database URL",
        value=default_url,
        help="Enter your database connection string"
    )
    st.session_state.database_url = database_url
    
    if st.button("🔌 Connect to Database", type="primary"):
        with st.spinner("Connecting to database..."):
            if initialize_database():
                st.success("✅ Connected successfully!")
            else:
                st.error("❌ Connection failed!")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Database Info
    if st.session_state.db_manager.db:
        st.subheader("📋 Database Schema")
        
        # Get table names
        table_names = st.session_state.db_manager.get_table_names()
        
        if table_names:
            # Create a tree-like structure for tables
            selected_table = st.selectbox(
                "View Tables",
                options=["Select a table..."] + table_names,
                key="table_selector"
            )
            
            if selected_table and selected_table != "Select a table...":
                # Show table info
                with st.expander(f"📊 {selected_table} Schema", expanded=True):
                    table_info = st.session_state.db_manager.get_table_info([selected_table])
                    st.code(table_info, language="sql")
                
                # Show sample rows
                with st.expander(f"🔍 Sample Data (5 rows)", expanded=False):
                    success, sample_data = st.session_state.db_manager.get_sample_rows(selected_table, 5)
                    if success:
                        st.dataframe(sample_data, use_container_width=True)
                    else:
                        st.error(sample_data)
        else:
            st.info("No tables found in the database.")
    else:
        st.info("Connect to a database to view schema.")
    
    # Query History
    st.subheader("📜 Query History")
    if st.session_state.query_history:
        for i, query in enumerate(reversed(st.session_state.query_history[-5:])):
            query_num = len(st.session_state.query_history) - i
            with st.expander(f"Query {query_num} - {query['timestamp']}", expanded=False):
                st.write(f"**Question:** {query['question']}")
                if query['success']:
                    st.code(query['sql_query'], language="sql")
                    
                    # Add copy and re-run buttons
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button(f"📋 Copy SQL", key=f"copy_{query_num}"):
                            st.success("SQL copied!")
                    with col2:
                        if st.button(f"🔄 Re-run", key=f"rerun_{query_num}"):
                            st.session_state.rerun_query = query['question']
                            st.rerun()
                else:
                    st.error(f"Error: {query['error']}")
    else:
        st.info("No queries yet!")

# Main content
st.markdown('<h1 class="main-header">🤖 Natural Language to SQL Assistant</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Transform your questions into powerful SQL queries using AI</p>', unsafe_allow_html=True)

# Connection status
col1, col2, col3 = st.columns(3)
with col1:
    if st.session_state.db_manager.db:
        st.markdown('<div class="stats-card"><h3>🟢 Connected</h3><p>Database Ready</p></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="stats-card" style="background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);"><h3>🔴 Disconnected</h3><p>Connect Database</p></div>', unsafe_allow_html=True)

with col2:
    total_queries = len(st.session_state.query_history)
    st.markdown(f'<div class="stats-card"><h3>{total_queries}</h3><p>Total Queries</p></div>', unsafe_allow_html=True)

with col3:
    successful_queries = sum(1 for q in st.session_state.query_history if q['success'])
    success_rate = f"{(successful_queries/total_queries*100):.1f}%" if total_queries > 0 else "100.0%"
    st.markdown(f'<div class="stats-card"><h3>{success_rate}</h3><p>Success Rate</p></div>', unsafe_allow_html=True)

st.markdown("---")

# Main query interface
st.subheader("💬 Ask Your Question")

# Query input with examples
if 'rerun_query' in st.session_state:
    question = st.text_area(
        "What would you like to know about your data?",
        value=st.session_state.rerun_query,
        placeholder="Find the orders placed by customers in Mumbai",
        height=120,
        key="query_input"
    )
    del st.session_state.rerun_query
else:
    question = st.text_area(
        "What would you like to know about your data?",
        placeholder="Find the orders placed by customers in Mumbai",
        height=120,
        key="query_input"
    )

# Example queries
st.subheader("💡 Example Queries")
examples = [
    "Count new customers who joined last month",
    "What is the male to female customer ratio?",
    "Show total sales for each month in 2023",
    "Which products are most frequently purchased together?",
    "Find orders placed by customers in Mumbai",
    "Show top 10 customers by total purchase amount",
    "What are the most popular products this year?",
    "Display monthly revenue trends"
]

# Create example buttons in a grid
cols = st.columns(2)
for i, example in enumerate(examples):
    with cols[i % 2]:
        if st.button(f"📝 {example}", key=f"example_{i}"):
            question = example
            st.rerun()

# Process query
if st.button("🚀 Generate SQL Query", type="primary", disabled=not st.session_state.agent):
    if question.strip():
        with st.spinner("🤖 Processing your question..."):
            result = natural_language_to_sql(question)
            
            # Add to history
            query_record = {
                "question": question,
                "success": result["success"],
                "timestamp": result["timestamp"]
            }
            
            if result["success"]:
                query_record["sql_query"] = result["sql_query"]
                query_record["execution_time"] = result["execution_time"]
            else:
                query_record["error"] = result["error"]
            
            st.session_state.query_history.append(query_record)
            
            # Display results
            st.markdown("---")
            st.subheader("📊 Results")
            
            if result["success"]:
                st.success(f"✅ Query generated successfully in {result['execution_time']}s")
                
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.markdown("**Generated SQL Query:**")
                    st.markdown(f'<div class="sql-output">{result["sql_query"]}</div>', unsafe_allow_html=True)
                with col2:
                    if st.button("📋 Copy SQL"):
                        st.write("SQL copied to clipboard!")
                        
                # Option to execute query (if connected)
                if st.button("▶️ Execute Query", type="secondary"):
                    try:
                        # This would execute the query and show results
                        st.info("Query execution feature can be implemented based on your specific needs!")
                    except Exception as e:
                        st.error(f"Execution error: {str(e)}")
                        
            else:
                st.error(f"❌ Error: {result['error']}")
    else:
        st.warning("⚠️ Please enter a question!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; margin-top: 50px;">
    <p>🤖 Powered by OpenAI GPT-3.5 & LangChain | Built with ❤️ using Streamlit</p>
    <p><small>Tip: Make sure your database is connected and your OpenAI API key is configured!</small></p>
</div>
""", unsafe_allow_html=True)

# Instructions for first-time users
if not st.session_state.query_history:
    st.info("""
    **🚀 Getting Started:**
    1. Configure your database URL in the sidebar
    2. Click "Connect to Database" 
    3. Ask your question in natural language
    4. Get instant SQL queries!
    """)

