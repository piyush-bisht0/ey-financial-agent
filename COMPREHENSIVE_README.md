# 🏦 AI-Powered Personal Loan Sales Assistant - Comprehensive Guide

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Technology Stack](#technology-stack)
4. [Prerequisites](#prerequisites)
5. [Installation & Setup](#installation--setup)
6. [Configuration](#configuration)
7. [Project Structure](#project-structure)
8. [Core Components](#core-components)
9. [Multi-Agent System](#multi-agent-system)
10. [Workflow & State Management](#workflow--state-management)
11. [Tools & Utilities](#tools--utilities)
12. [API Integration](#api-integration)
13. [UI/UX Layer](#uiux-layer)
14. [Testing & Validation](#testing--validation)
15. [Deployment](#deployment)
16. [Troubleshooting](#troubleshooting)
17. [Development Guidelines](#development-guidelines)

---

## Project Overview

### 🎯 Purpose

This is an **AI-powered multi-agent orchestration system** designed for NBFC (Non-Banking Financial Company) personal loan sales. The system uses **autonomous AI agents** to manage the complete loan application lifecycle, from initial customer contact through loan sanction and document generation.

### 🌟 Key Features

- **Multi-Agent Orchestration**: Master agent orchestrates specialized worker agents
- **Conversational Interface**: Natural language processing for human-like interactions
- **Real-time Credit Assessment**: Instant eligibility evaluation
- **Automated KYC**: Identity verification and compliance
- **Document Generation**: Automated sanction letter creation in PDF format
- **State Management**: LangGraph-based workflow with persistent state
- **Mock API Services**: Simulated credit bureau, CRM, and document services
- **Streamlit UI**: Interactive web interface for customer interaction

### 📊 Supported Customer Workflows

1. **Easy Approval** (CUST001): Instant approval for pre-qualified customers
2. **Conditional Approval** (CUST002): Approval pending salary verification
3. **Rejection** (CUST003): Educational workflow for declined applications

---

## Architecture

### 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    STREAMLIT UI LAYER                       │
│          (Customer Interaction & Chat Interface)            │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                  LANGGRAPH WORKFLOW ENGINE                  │
│   (State Management, Routing, Conversation Flow)            │
└──────────────────────┬──────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
┌───────▼────┐  ┌─────▼────┐  ┌─────▼────┐
│  MASTER    │  │ WORKER   │  │ WORKER   │
│  AGENT     │  │ AGENTS   │  │ AGENTS   │
│ (LLM)      │  │ (LLM)    │  │ (LLM)    │
└───────┬────┘  └─────┬────┘  └─────┬────┘
        │             │             │
        └─────────────┼─────────────┘
                      │
        ┌─────────────┼─────────────┐
        │             │             │
┌───────▼────┐ ┌─────▼────┐ ┌─────▼────┐
│   TOOLS    │ │   MOCK   │ │ EXTERNAL │
│ (Utilities)│ │   APIs   │ │  SERVICES│
└────────────┘ └──────────┘ └──────────┘
```

### 🔄 Agent Workflow Sequence

```
Customer Input
     │
     ▼
┌─────────────────┐
│ MASTER AGENT    │  ◄─── Greets, understands needs
│ (Orchestrator)  │
└────────┬────────┘
         │
    ┌────┴────┐
    │          │
    ▼          ▼
┌─────────┐  ┌──────────────┐
│ SALES   │  │VERIFICATION  │
│ AGENT   │  │ AGENT        │
└────┬────┘  └──────┬───────┘
     │              │
     ▼              ▼
┌─────────────┐  ┌──────────────┐
│ Loan Offers │  │ KYC/OTP      │
│ Negotiation │  │ Verification │
└────┬────────┘  └──────┬───────┘
     │                  │
     └──────────┬───────┘
                │
                ▼
        ┌──────────────┐
        │UNDERWRITING  │
        │ AGENT        │
        └──────┬───────┘
               │
               ▼
        ┌──────────────┐
        │Credit Check  │
        │Eligibility   │
        └──────┬───────┘
               │
        ┌──────┴──────┐
        │             │
    ┌───▼──┐      ┌───▼──┐
    │Reject│      │Approve
    └──────┘      └───┬──┘
                      │
                      ▼
                ┌──────────────┐
                │SANCTION AGENT│
                │              │
                └──────┬───────┘
                       │
                       ▼
                ┌──────────────┐
                │Document Gen  │
                │PDF Letter    │
                └──────┬───────┘
                       │
                       ▼
                ┌──────────────┐
                │Customer Gets │
                │Sanction Letter
                └──────────────┘
```

---

## Technology Stack

### 🔧 Core Technologies

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| **Orchestration** | LangGraph | 0.2.50 | Workflow state management and routing |
| **LLM Framework** | LangChain | 0.3.7 | LLM integration and tool chaining |
| **LLM Provider** | Google Gemini | 2.5-pro | Primary AI model (fallback: OpenAI, Anthropic) |
| **Web Framework** | Streamlit | 1.38.0 | Interactive UI for chat interface |
| **API Framework** | FastAPI | 0.115.4 | Mock service APIs |
| **Vector DB** | ChromaDB | 0.5.3 | Customer data embedding/retrieval |
| **PDF Generation** | ReportLab | 4.2.2 | Sanction letter PDF creation |
| **Data Processing** | Pandas/NumPy | Latest | Data manipulation and analysis |

### 📚 Python Dependencies

```
# Core AI/ML
langgraph==0.2.50          # State management & workflow
langchain==0.3.7           # LLM integration
langchain-core==0.3.19     # Core abstractions
langchain-openai==0.2.8    # OpenAI integration
langchain-community==0.3.7 # Community integrations
langchain-google-genai==2.0.5  # Google Gemini
phidata==2.4.25            # Agent framework

# LLM Providers
openai==1.54.0             # OpenAI API
anthropic==0.39.0          # Anthropic Claude
google-generativeai==0.8.3 # Google Gemini

# Infrastructure
fastapi==0.115.4           # API framework
uvicorn==0.32.0            # ASGI server
pydantic==2.10.0           # Data validation
chromadb==0.5.3            # Vector database

# UI
streamlit==1.38.0          # Web UI

# Document Generation
reportlab==4.2.2           # PDF creation
PyPDF2==3.0.1              # PDF manipulation

# Utilities
python-dotenv==1.0.1       # Environment variables
httpx==0.27.2              # HTTP client
pandas>=2.2.0              # Data processing
numpy>=1.26.0              # Numerical computing
```

---

## Prerequisites

### ✅ System Requirements

- **Python**: 3.10 or higher (tested on 3.13.5)
- **OS**: Windows, macOS, or Linux
- **Memory**: Minimum 4GB RAM, recommended 8GB+
- **Disk**: 2GB free space for dependencies

### 🔑 API Keys Required

You'll need at least ONE of the following:

1. **Google Gemini API**
   - Sign up: https://makersuite.google.com/app/apikey
   - Free tier: 60 requests/minute
   - Model: `gemini-2.5-pro`

2. **OpenAI API**
   - Sign up: https://platform.openai.com/api-keys
   - Free trial: $18 credit (expires after 3 months)
   - Model: `gpt-4` or `gpt-3.5-turbo`

3. **Anthropic API**
   - Sign up: https://console.anthropic.com/
   - Free trial: Available
   - Model: `claude-3-sonnet-20240229`

### 🛠️ Development Tools

```bash
# Required
git                    # Version control
python 3.10+          # Python interpreter
pip                   # Python package manager

# Recommended
venv or conda         # Virtual environments
VS Code or PyCharm    # IDE
Postman              # API testing
```

---

## Installation & Setup

### 📥 Step 1: Clone Repository

```bash
# Using HTTPS
git clone https://github.com/Onethybeing/financial-agent-.git
cd financial-agent-

# Using SSH (if configured)
git clone git@github.com:Onethybeing/financial-agent-.git
cd financial-agent-
```

### 🐍 Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 📦 Step 3: Install Dependencies

```bash
# Upgrade pip first
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt

# Alternative: Install specific packages
pip install langgraph langchain streamlit fastapi google-generativeai
```

### ⚙️ Step 4: Run Setup Script

```bash
# This creates .env file with default values
python setup.py
```

The setup script will:
- ✅ Check Python version compatibility
- ✅ Create virtual environment
- ✅ Upgrade pip
- ✅ Install all dependencies
- ✅ Create `.env` file with placeholders
- ✅ Create necessary directories

---

## Configuration

### 🔐 Environment Variables (.env)

Create `.env` file in project root:

```bash
# ============================================================
# LLM PROVIDER CONFIGURATION
# ============================================================

# Google Gemini (Primary - Recommended)
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_MODEL=gemini-2.5-pro

# OpenAI (Fallback Option)
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4

# Anthropic (Alternative Option)
ANTHROPIC_API_KEY=your_anthropic_api_key_here
ANTHROPIC_MODEL=claude-3-sonnet-20240229

# ============================================================
# APPLICATION SETTINGS
# ============================================================

ENVIRONMENT=development          # development or production
DEBUG=True                       # Enable debug mode

# ============================================================
# API CONFIGURATION
# ============================================================

API_HOST=0.0.0.0               # API server host
API_PORT=8000                  # API server port

# ============================================================
# STREAMLIT CONFIGURATION
# ============================================================

STREAMLIT_PORT=8501            # Streamlit UI port

# ============================================================
# MOCK API ENDPOINTS
# ============================================================

CRM_API_URL=http://localhost:8000/api/crm
CREDIT_BUREAU_API_URL=http://localhost:8000/api/credit-bureau
OFFER_MART_API_URL=http://localhost:8000/api/offers
DOCUMENT_API_URL=http://localhost:8000/api/documents
```

### 🔑 How to Get API Keys

#### Google Gemini

```
1. Go to: https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Select a project or create new
4. Copy the key to GOOGLE_API_KEY in .env
5. Enable generativeLanguage API in Google Cloud Console
```

#### OpenAI

```
1. Go to: https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Name it (optional)
4. Copy the key to OPENAI_API_KEY in .env
5. Set up billing if using paid tier
```

#### Anthropic

```
1. Go to: https://console.anthropic.com/
2. Navigate to API Keys
3. Create new API key
4. Copy to ANTHROPIC_API_KEY in .env
```

---

## Project Structure

### 📁 Directory Layout

```
financial-agent-/
│
├── 📄 README.md                    # Project overview
├── 📄 COMPREHENSIVE_README.md       # This file
├── 📄 SETUP_GUIDE.md               # Detailed setup instructions
├── 📄 COMMANDS.md                  # Common commands reference
├── 📄 requirements.txt              # Python dependencies
├── 📄 setup.py                      # Setup script
├── 📄 run.py                        # Main entry point
├── 📄 .env                          # Environment variables (local)
├── 📄 .gitignore                    # Git ignore rules
│
├── 📁 src/                          # Source code
│   │
│   ├── 📁 agents/                   # AI Agents
│   │   ├── master_agent.py          # Orchestrator agent
│   │   ├── sales_agent.py           # Sales specialist
│   │   ├── verification_agent.py    # KYC & OTP verification
│   │   ├── underwriting_agent.py    # Credit & eligibility assessment
│   │   ├── sanction_agent.py        # Document generation
│   │   └── __pycache__/
│   │
│   ├── 📁 workflow/                 # Workflow & State
│   │   ├── state.py                 # LoanApplicationState definition
│   │   ├── graph.py                 # LangGraph workflow composition
│   │   └── __pycache__/
│   │
│   ├── 📁 tools/                    # Utility Functions & Tools
│   │   ├── credit_tools.py          # Credit score, eligibility
│   │   ├── crm_tools.py             # Customer data, CRM integration
│   │   ├── calculation_tools.py     # EMI, loan calculations
│   │   ├── document_tools.py        # PDF generation, file handling
│   │   ├── otp_tools.py             # OTP generation & verification
│   │   └── __pycache__/
│   │
│   ├── 📁 api/                      # API Services
│   │   ├── mock_services.py         # FastAPI mock services
│   │   └── __pycache__/
│   │
│   ├── 📁 ui/                       # User Interface
│   │   ├── chatbot_app.py           # Streamlit chat interface
│   │   └── __pycache__/
│   │
│   └── 📁 utils/                    # Utilities
│       ├── llm_config.py            # LLM initialization & fallback
│       ├── mock_llm.py              # Mock LLM for testing
│       ├── __init__.py
│       └── __pycache__/
│
├── 📁 data/                         # Data Files
│   ├── customers.json               # Sample customer data
│   ├── output/                      # Generated documents
│   ├── uploads/                     # Uploaded files
│   └── templates/                   # Document templates
│
├── 📁 tests/                        # Test Suite
│   ├── test_scenarios.py            # Test workflows
│   └── __pycache__/
│
├── 📁 docs/                         # Documentation
│   ├── ARCHITECTURE.md              # Architecture deep-dive
│   ├── QUICKSTART.md                # Quick start guide
│   ├── PRESENTATION.md              # Presentation outline
│   └── VISUAL_GUIDE.md              # Visual walkthrough
│
└── 📁 scripts/                      # Utility Scripts
    ├── check_eligibility.py         # Eligibility checker
    ├── repro_workflow.py            # Workflow reproducer
    └── check_models_rest.py         # Available models checker
```

---

## Core Components

### 1️⃣ State Management (workflow/state.py)

The `LoanApplicationState` is the central hub for all application data:

```python
class LoanApplicationState:
    """Complete loan application state"""
    
    # Customer Information
    customer_id: str                 # Unique customer identifier
    customer_name: str              # Customer's full name
    phone: str                      # Contact number
    email: str                      # Email address
    
    # Loan Requirements
    requested_amount: float         # Amount customer requested
    approved_amount: float          # Amount approved by underwriting
    purpose: str                    # Purpose of loan
    tenure_months: int              # Loan tenure in months
    interest_rate: float            # Interest rate %
    monthly_emi: float              # Calculated EMI
    
    # Status & Stage
    current_stage: str              # Current workflow stage
    application_status: str         # Overall status
    
    # Verification Status
    kyc_verified: bool              # KYC complete
    phone_verified: bool            # Phone OTP verified
    address_verified: bool          # Address verified
    salary_slip_uploaded: bool      # Salary document uploaded
    
    # Conversation History
    messages: List[Dict]            # Chat messages
    conversation_context: str       # Context for LLM
    
    # Timestamps
    created_at: str                 # Application creation time
    updated_at: str                 # Last update time
```

**State Transitions**:

```
INITIAL → GREETING → NEEDS_ASSESSMENT → SALES_NEGOTIATION 
→ VERIFICATION → DOCUMENT_UPLOAD → UNDERWRITING → SANCTION_GENERATION → CLOSURE
```

### 2️⃣ LangGraph Workflow (workflow/graph.py)

Manages the orchestration and flow:

```python
class LoanWorkflow:
    """Manages workflow transitions and state updates"""
    
    def __init__(self):
        self.graph = StateGraph(LoanApplicationState)
        self._add_nodes()
        self._add_edges()
        self.workflow = self.graph.compile()
    
    def _add_nodes(self):
        """Add agent nodes to graph"""
        # Each node represents an agent's processing step
        graph.add_node("master_agent", master_process_message)
        graph.add_node("sales_agent", sales_process_offer)
        graph.add_node("verification_agent", verification_process)
        graph.add_node("underwriting_agent", underwriting_process)
        graph.add_node("sanction_agent", sanction_process)
    
    def _add_edges(self):
        """Define routing between nodes"""
        # Conditional routing based on workflow stage
        graph.add_edge("master", "sales_agent", condition="sales_needed")
        graph.add_edge("master", "verification_agent", condition="verify_needed")
        # etc...
```

---

## Multi-Agent System

### 🤖 Agent Architecture

Each agent follows this pattern:

```python
class Agent:
    def __init__(self, model_name: Optional[str] = None):
        self.llm = get_llm(temperature=0.X, model=model_name)
        self.system_prompt = self._create_system_prompt()
    
    def _create_system_prompt(self) -> str:
        """Define agent's role and behavior"""
        return """You are a [role] specialist...
        
        Your responsibilities:
        1. ...
        2. ...
        
        Key principles:
        - ...
        """
    
    def process(self, state: LoanApplicationState) -> Dict[str, Any]:
        """Main processing method"""
        # 1. Extract relevant data from state
        # 2. Build prompt with context
        # 3. Call LLM
        # 4. Process response
        # 5. Update state
        # 6. Return result
        pass
```

### 👨‍💼 Master Agent (src/agents/master_agent.py)

**Role**: Primary interface and orchestrator

**Responsibilities**:
- Greet customers warmly
- Understand their needs through conversation
- Route to appropriate specialized agents
- Manage conversation flow
- Handle stage transitions

**Temperature**: 0.7 (balanced creativity and consistency)

**Key Methods**:

```python
def process_message(state, user_message) -> Dict:
    """Process user input and determine next action"""
    # 1. Extract conversation context
    # 2. Build context-aware prompt
    # 3. Get LLM response
    # 4. Determine next action/stage
    # 5. Return response with routing

def _build_prompt(current_stage, user_message, context) -> str:
    """Build stage-specific prompt"""
    # Stage-specific instructions for each phase

def _determine_next_action(current_stage, response) -> tuple:
    """Determine routing and stage transition"""
    # Logic to advance workflow based on response
```

**Workflow Stages**:

```
1. GREETING        → Welcome and rapport building
2. NEEDS_ASSESSMENT → Understand loan requirements
3. SALES_NEGOTIATION → Delegate to Sales Agent
4. VERIFICATION     → Delegate to Verification Agent
5. DOCUMENT_UPLOAD  → Handle salary slip upload
6. UNDERWRITING     → Delegate to Underwriting Agent
7. SANCTION_GENERATION → Delegate to Sanction Agent
8. CLOSURE          → Thank you and next steps
```

### 💼 Sales Agent (src/agents/sales_agent.py)

**Role**: Loan product specialist and negotiator

**Responsibilities**:
- Generate personalized loan offers
- Present offers clearly
- Handle rate negotiations
- Address affordability concerns
- Build confidence in products

**Temperature**: 0.7 (persuasive but honest)

**Key Methods**:

```python
def process_sales(state, requested_amount, customer_needs) -> Dict:
    """Generate and present loan offers"""
    # 1. Get customer data
    # 2. Generate multiple offer scenarios
    # 3. Create sales presentation
    # 4. Recommend best option
    # 5. Return offers with messaging

def _create_sales_presentation(customer, requested_amount, offers) -> str:
    """Create compelling sales pitch"""
    # Format offers with EMI calculations
    # Show affordability analysis
    # Present benefits
    # Add recommendation

def handle_negotiation(state, negotiation_request, current_offer) -> Dict:
    """Handle rate/amount negotiation"""
    # Extract negotiation parameters
    # Apply discount logic within limits
    # Generate counter-offer
    # Show updated EMI and terms

def handle_objection(objection_type, offer, customer) -> str:
    """Address customer objections"""
    # EMI too high → Suggest longer tenure
    # Rate too high → Explain competitiveness
    # Fee concerns → Highlight value
    # Time pressure → Emphasize quick process
```

**Offer Generation Logic**:

```
For requested amount of ₹5,00,000:

Offer 1: 36 months @ 10.5%
├─ EMI: ₹15,639
├─ Total Interest: ₹63,000
└─ Status: Conservative

Offer 2: 60 months @ 11.0% (RECOMMENDED)
├─ EMI: ₹10,560
├─ Total Interest: ₹133,600
└─ Status: Balanced

Offer 3: 24 months @ 10.0%
├─ EMI: ₹22,047
├─ Total Interest: ₹29,128
└─ Status: Aggressive
```

### 🔐 Verification Agent (src/agents/verification_agent.py)

**Role**: KYC and identity verification specialist

**Responsibilities**:
- Collect and validate customer details
- Perform OTP-based phone verification
- Verify address information
- Ensure regulatory compliance
- Handle verification failures gracefully

**Temperature**: 0.3 (precise and consistent)

**Key Methods**:

```python
def start_verification(state) -> Dict:
    """Initiate KYC process"""
    # Check existing KYC status
    # Explain verification steps
    # Request required information
    # Return message with next steps

def send_otp(customer_id, phone) -> Dict:
    """Generate and send OTP"""
    # Generate 6-digit OTP
    # Store OTP temporarily
    # Return success message with OTP (for demo)
    # Note: In production, OTP via SMS

def verify_otp_input(customer_id, provided_otp) -> Dict:
    """Verify OTP provided by customer"""
    # Check OTP against stored value
    # Handle incorrect attempts
    # Mark phone as verified on success
    # Return verification result

def verify_address(customer_id, provided_address) -> Dict:
    """Validate customer address"""
    # Compare with CRM records
    # Flag discrepancies
    # Return verification status

def complete_verification(state) -> Dict:
    """Generate verification summary"""
    # Check all verification fields
    # Determine if complete
    # Generate summary message
    # Return completion status
```

**Verification Workflow**:

```
START
  ↓
Collect PAN, DOB, Email
  ↓
Send OTP to Phone
  ↓
Verify OTP (Max 3 attempts)
  ↓
Confirm Address
  ↓
All Verified? → Yes → Mark Complete
                ↓
                Return Success
```

### 📊 Underwriting Agent (src/agents/underwriting_agent.py)

**Role**: Credit risk assessor and eligibility evaluator

**Responsibilities**:
- Fetch and analyze credit scores
- Evaluate loan eligibility
- Calculate risk scores
- Make approval/rejection decisions
- Process salary verification documents

**Temperature**: 0.2 (precise and data-driven)

**Key Methods**:

```python
def process_underwriting(state) -> Dict:
    """Complete underwriting assessment"""
    # 1. Fetch credit score
    # 2. Get customer data
    # 3. Check eligibility
    # 4. Calculate risk score
    # 5. Generate decision message
    # 6. Return decision with details

def _generate_decision_message(...) -> str:
    """Generate appropriate message based on decision"""
    # APPROVED: Congratulate, share terms
    # REJECTED: Explain reason, offer improvements
    # CONDITIONAL: List requirements needed

def process_salary_slip(customer_id, file_path) -> Dict:
    """Analyze uploaded salary slip"""
    # Extract salary information
    # Update customer data
    # Re-run eligibility check
    # Return updated decision
```

**Eligibility Decision Logic**:

```python
if credit_score >= 750:
    if requested_amount <= pre_approved_limit:
        decision = "APPROVED"  # Instant
    else:
        decision = "NEEDS_DOCUMENTS"  # Salary slip needed
elif 700 <= credit_score < 750:
    decision = "NEEDS_DOCUMENTS"
else:
    decision = "REJECTED"

# Additional checks:
if monthly_emi > 0.5 * monthly_salary:
    decision = "REJECTED"  # Can't afford

if total_emi > 0.5 * income:
    decision = "REJECTED"  # Over-leveraged
```

### 🎊 Sanction Agent (src/agents/sanction_agent.py)

**Role**: Document generation specialist

**Responsibilities**:
- Generate official sanction letters
- Create PDF documents with loan details
- Send notification messages
- Handle document delivery

**Temperature**: 0.1 (precise and formal)

**Key Methods**:

```python
def generate_sanction(state) -> Dict:
    """Generate official sanction letter"""
    # 1. Validate all required information
    # 2. Generate PDF sanction letter
    # 3. Create reference number
    # 4. Generate congratulatory message
    # 5. Return download URL and details

def _create_sanction_message(...) -> str:
    """Create congratulatory sanction message"""
    # Format loan details professionally
    # Include reference number
    # Provide download link
    # Explain next steps
    # Add support information

def send_email_notification(customer, sanction_details) -> Dict:
    """Send email with sanction letter"""
    # Prepare email content
    # Attach PDF
    # Send email
    # Return confirmation
```

---

## Workflow & State Management

### 🔄 Complete Workflow Diagram

```
┌────────────────────────────────────────────────┐
│ 1. CUSTOMER INITIATES CONTACT                  │
│    User: "Hi, I want a personal loan"          │
└────────────┬─────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────┐
│ 2. MASTER AGENT (GREETING)                     │
│    Welcomes customer warmly                    │
│    Asks: Name, purpose, amount                 │
└────────────┬─────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────┐
│ 3. NEEDS ASSESSMENT (MASTER)                   │
│    Extracts loan requirements                  │
│    Updates state with:                         │
│    - customer_name                             │
│    - requested_amount                          │
│    - purpose                                   │
│    - tenure preference                         │
└────────────┬─────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────┐
│ 4. CUSTOMER VERIFICATION (VERIFICATION AGENT)  │
│    Step 1: Verify identity                     │
│    Step 2: Phone OTP verification              │
│    Step 3: Address confirmation                │
└────────────┬─────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────┐
│ 5. CREDIT ASSESSMENT (UNDERWRITING AGENT)      │
│    Fetch credit score from bureau              │
│    Check eligibility                           │
│    Calculate risk score                        │
└────────────┬─────────────────────────────────┘
             │
          ┌──┴──┐
          │     │
          ▼     ▼
     ┌─────┐ ┌─────────────┐
     │EASY │ │CONDITIONAL  │
     │APR  │ │APR - NEEDS  │
     └──┬──┘ │DOCUMENTS    │
        │    └──┬──────────┘
        │       │
        │       ▼
        │   ┌──────────────────────┐
        │   │ 5B. SALARY UPLOAD    │
        │   │ Customer uploads     │
        │   │ salary slip          │
        │   │ Agent verifies       │
        │   └────────┬─────────────┘
        │            │
        └────┬───────┘
             │
             ▼
┌────────────────────────────────────────────────┐
│ 6. LOAN OFFERS (SALES AGENT)                   │
│    Generate 3 personalized offers              │
│    Different tenure/rate combinations          │
│    Customer selects preferred offer            │
└────────────┬─────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────┐
│ 7. FINAL UNDERWRITING (UNDERWRITING AGENT)     │
│    Make final approval decision                │
│    Eligible → APPROVED                         │
│    Not eligible → REJECTED                     │
└────────────┬─────────────────────────────────┘
             │
        ┌────┴─────┐
        │           │
    ┌───▼──┐    ┌───▼──┐
    │REJECT│    │APPROV│
    └───┬──┘    └───┬──┘
        │           │
        ▼           ▼
    ┌────────┐ ┌─────────────────────────┐
    │Closure │ │8. SANCTION LETTER GEN   │
    │Message │ │ Generate PDF            │
    └────────┘ │ Create reference number │
               │ Send congratulations    │
               └────────┬────────────────┘
                        │
                        ▼
               ┌──────────────────────┐
               │9. CUSTOMER CLOSURE   │
               │ Thank you message    │
               │ Next steps info      │
               │ Support contact      │
               └──────────────────────┘
```

### 📊 State Evolution Example

```python
# STEP 1: Initial State
state = {
    "session_id": "sess_123",
    "messages": []
}

# STEP 2: After Greeting
state = {
    ...
    "current_stage": "needs_assessment",
    "messages": [
        {"role": "user", "content": "I want to borrow ₹5 lakhs"},
        {"role": "assistant", "content": "Great! I can help..."}
    ]
}

# STEP 3: After Needs Assessment
state = {
    ...
    "customer_id": "CUST001",
    "customer_name": "Raj Kumar",
    "phone": "9876543210",
    "email": "raj@example.com",
    "requested_amount": 500000,
    "purpose": "Home renovation",
    "tenure_preference": "3-5 years"
}

# STEP 4: After Verification
state = {
    ...
    "kyc_verified": True,
    "phone_verified": True,
    "address_verified": True,
    "current_stage": "underwriting"
}

# STEP 5: After Underwriting
state = {
    ...
    "application_status": "approved",
    "approved_amount": 500000,
    "interest_rate": 10.5,
    "tenure_months": 60,
    "monthly_emi": 10560,
    "current_stage": "sanction_generation"
}

# STEP 6: After Sanction
state = {
    ...
    "sanction_letter_url": "docs/sanction_CUST001.pdf",
    "reference_number": "SAN/2024/001234",
    "current_stage": "closure"
}
```

---

## Tools & Utilities

### 🛠️ Credit Tools (src/tools/credit_tools.py)

```python
def fetch_credit_score(customer_id: str) -> Dict:
    """
    Fetch credit score from bureau
    
    Args:
        customer_id: Customer identifier
    
    Returns:
        {
            "success": bool,
            "credit_score": 750,
            "rating": "Excellent"
        }
    """

def check_eligibility(customer_id: str, requested_amount: float, 
                     monthly_salary: float = None) -> Dict:
    """
    Check if customer meets eligibility criteria
    
    Returns:
        {
            "decision": "approved|rejected|needs_documents",
            "approved_amount": float,
            "conditions": [],
            "recommendations": [],
            "reason": str
        }
    """

def calculate_risk_score(customer_id: str, requested_amount: float) -> float:
    """
    Calculate risk score (0-100)
    
    Factors:
    - Credit score (40%)
    - Income stability (30%)
    - Debt ratio (20%)
    - Collateral (10%)
    """

def analyze_salary_slip(file_path: str) -> Dict:
    """
    Extract and validate salary information from slip
    
    Returns:
        {
            "success": bool,
            "monthly_salary": float,
            "annual_salary": float,
            "employer": str,
            "designation": str
        }
    """
```

### 👥 CRM Tools (src/tools/crm_tools.py)

```python
def get_customer_by_id(customer_id: str) -> Dict:
    """
    Retrieve customer data from CRM
    
    Returns:
        {
            "customer_id": str,
            "name": str,
            "email": str,
            "phone": str,
            "credit_score": int,
            "monthly_salary": float,
            "kyc_status": str,
            "existing_loans": int,
            "total_emi": float
        }
    """

def get_customer_context(customer_id: str) -> str:
    """Generate contextual summary of customer"""

def calculate_total_existing_emi(customer_id: str) -> float:
    """Sum of all existing EMI obligations"""

def verify_customer_details(customer_id: str, **details) -> Dict:
    """Verify customer details against CRM records"""

def get_customer_loan_history(customer_id: str) -> List[Dict]:
    """Get past loan history of customer"""
```

### 💰 Calculation Tools (src/tools/calculation_tools.py)

```python
def calculate_emi(principal: float, rate: float, 
                 tenure_months: int) -> float:
    """
    Calculate monthly EMI using formula:
    EMI = P * r * (1+r)^n / ((1+r)^n - 1)
    
    Where:
    P = Principal amount
    r = Monthly interest rate (annual_rate / 12 / 100)
    n = Tenure in months
    """

def generate_loan_offers(customer_id: str, 
                        requested_amount: float) -> List[Dict]:
    """
    Generate multiple loan offer scenarios
    
    Returns list of offers with:
    - Different tenure options (12, 24, 36, 48, 60 months)
    - Corresponding rates based on risk
    - Calculated EMIs
    - Total cost
    """

def compare_loan_scenarios(offers: List[Dict]) -> Dict:
    """Compare different loan scenarios"""

def negotiate_rate(current_rate: float, discount_percentage: float,
                  customer_segment: str) -> Dict:
    """
    Apply rate negotiation within acceptable margins
    
    Margins by segment:
    - Premium: ±0.5%
    - Standard: ±0.25%
    - Budget: ±0.1%
    """
```

**EMI Calculation Example**:

```
Principal: ₹5,00,000
Rate: 10.5% per annum
Tenure: 60 months

Monthly Rate (r) = 10.5 / 12 / 100 = 0.00875

EMI = 500000 * 0.00875 * (1.00875)^60 / ((1.00875)^60 - 1)
EMI = ₹10,560

Total Payable = 10,560 * 60 = ₹6,33,600
Total Interest = 6,33,600 - 5,00,000 = ₹1,33,600
```

### 📄 Document Tools (src/tools/document_tools.py)

```python
def generate_sanction_letter(customer_id: str, loan_amount: float,
                           tenure_months: int, interest_rate: float,
                           monthly_emi: float) -> Dict:
    """
    Generate PDF sanction letter with:
    - Customer details
    - Loan terms and conditions
    - EMI schedule
    - Validity date
    - Reference number
    
    Returns:
        {
            "success": bool,
            "file_path": str,
            "reference_number": str,
            "validity_date": str
        }
    """

def get_document_download_url(file_path: str) -> str:
    """Generate downloadable URL for document"""

def save_uploaded_document(file_path: str, destination: str) -> Dict:
    """Save uploaded file with validation"""

def verify_document(file_path: str, document_type: str) -> Dict:
    """Verify uploaded document authenticity"""
```

### 🔐 OTP Tools (src/tools/otp_tools.py)

```python
def simulate_otp_generation(phone: str) -> str:
    """
    Generate 6-digit OTP for demo
    
    In production: Use Twilio or AWS SNS
    """

def send_otp_sms(phone: str, otp: str) -> Dict:
    """Send OTP via SMS"""

def verify_otp(provided_otp: str, stored_otp: str) -> bool:
    """Verify OTP with max 3 attempts"""

def is_twilio_configured() -> bool:
    """Check if Twilio is properly configured"""
```

---

## API Integration

### 🌐 Mock API Services (src/api/mock_services.py)

The system includes FastAPI-based mock services that simulate real banking/credit bureau APIs:

```python
# Endpoints
GET    /api/crm/customer/{customer_id}
POST   /api/crm/customer/verify
GET    /api/credit-bureau/score/{customer_id}
GET    /api/credit-bureau/eligibility
POST   /api/offers/generate
POST   /api/documents/sanction-letter
GET    /api/documents/{reference_number}
```

**Starting Mock API**:

```bash
python src/api/mock_services.py
# Starts on http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### 📡 API Response Examples

**Credit Score Endpoint**:

```json
GET /api/credit-bureau/score/CUST001

{
  "customer_id": "CUST001",
  "credit_score": 750,
  "rating": "Excellent",
  "last_updated": "2024-01-15T10:30:00Z"
}
```

**Eligibility Check**:

```json
POST /api/credit-bureau/eligibility
{
  "customer_id": "CUST001",
  "requested_amount": 500000
}

{
  "decision": "approved",
  "pre_approved_limit": 600000,
  "approved_amount": 500000,
  "max_tenure": 60,
  "min_rate": 9.5,
  "max_rate": 12.0
}
```

**Loan Offer Generation**:

```json
POST /api/offers/generate
{
  "customer_id": "CUST001",
  "requested_amount": 500000,
  "base_rate": 10.5
}

{
  "offers": [
    {
      "tenure_months": 36,
      "rate": 10.5,
      "monthly_emi": 15639,
      "total_interest": 63000
    },
    {
      "tenure_months": 60,
      "rate": 10.5,
      "monthly_emi": 10560,
      "total_interest": 133600
    }
  ]
}
```

---

## UI/UX Layer

### 🎨 Streamlit Interface (src/ui/chatbot_app.py)

The web interface built with Streamlit provides:

```
┌─────────────────────────────────────────┐
│          HEADER & NAVIGATION             │
│  FinTech NBFC - Personal Loan Assistant │
├──────────────────┬──────────────────────┤
│                  │                      │
│   SIDEBAR        │     MAIN CONTENT     │
│   - Customer     │   ┌──────────────┐   │
│     Selection    │   │  Chat Area   │   │
│   - Progress     │   │              │   │
│     Indicator    │   │ Messages...  │   │
│   - Customer     │   │              │   │
│     Info         │   └──────────────┘   │
│   - Documents    │   ┌──────────────┐   │
│                  │   │ Input Box    │   │
│                  │   │              │   │
│                  │   │ [Send] [📎]  │   │
│                  │   └──────────────┘   │
└──────────────────┴──────────────────────┘
```

**Key Features**:

1. **Session Management**
   - Unique session per conversation
   - Persistent session history
   - State restoration on refresh

2. **Customer Selection**
   - Pre-loaded demo customers
   - Customer info display
   - Quick-start scenarios

3. **Chat Interface**
   - Message threading
   - User/Assistant distinction
   - Real-time updates
   - Markdown support

4. **Document Upload**
   - Salary slip upload
   - File validation
   - Progress indication

5. **Progress Tracking**
   - Stage indicators
   - Visual status badges
   - Application timeline

**Component Code Structure**:

```python
# Page Configuration
st.set_page_config(...)

# Custom CSS/Styling
st.markdown("""<style>...</style>""")

# Session Initialization
initialize_session()

# Sidebar Components
with st.sidebar:
    st.header("Loan Application")
    customer_id = st.selectbox("Select Customer", DEMO_CUSTOMERS)
    display_customer_info()
    display_progress_indicator()

# Main Content
with st.container():
    st.title("💰 Personal Loan Assistant")
    
    # Chat Display
    display_chat_history()
    
    # User Input
    user_input = st.text_input("You:")
    
    if user_input:
        # Process through workflow
        response = process_user_message(state, user_input)
        
        # Update and display
        update_state(response)
        display_response(response)
```

---

## Testing & Validation

### ✅ Test Scenarios (tests/test_scenarios.py)

```python
class TestScenarios:
    """Test complete workflows with demo customers"""
    
    def test_easy_approval_flow(self):
        """Test CUST001 - Easy approval scenario"""
        # Should: Instant approval, no documents needed
        # Expected: APPROVED status
    
    def test_conditional_approval_flow(self):
        """Test CUST002 - Conditional approval"""
        # Should: Request salary slip
        # Expected: NEEDS_DOCUMENTS then APPROVED
    
    def test_rejection_flow(self):
        """Test CUST003 - Rejection scenario"""
        # Should: Decline with improvement tips
        # Expected: REJECTED status

# Run tests
pytest tests/test_scenarios.py -v
pytest tests/test_scenarios.py -v --cov  # With coverage
```

### 🔧 Helper Scripts

**Check Available Models**:

```bash
python check_models_rest.py
# Lists all available Google Gemini models
```

**Check Eligibility**:

```bash
python scripts/check_eligibility.py
# Checks eligibility for demo customers
```

**Reproduce Workflow**:

```bash
python scripts/repro_workflow.py
# Runs through complete workflow scenarios
```

---

## Deployment

### 🚀 Local Development

```bash
# Terminal 1: Start Mock API
python src/api/mock_services.py

# Terminal 2: Start Streamlit UI
streamlit run src/ui/chatbot_app.py

# Access at: http://localhost:8501
```

### 🐳 Docker Deployment

**Dockerfile**:

```dockerfile
FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1

CMD ["streamlit", "run", "src/ui/chatbot_app.py", "--server.port=8501"]
```

**Build & Run**:

```bash
docker build -t loan-assistant .
docker run -p 8501:8501 \
  -e GOOGLE_API_KEY=$GOOGLE_API_KEY \
  loan-assistant
```

### ☁️ Cloud Deployment (Streamlit Cloud)

```bash
# Push to GitHub
git push origin main

# Connect to Streamlit Cloud:
# 1. Go to share.streamlit.io
# 2. Connect GitHub repo
# 3. Select main branch and app file
# 4. Set secrets in dashboard:
#    GOOGLE_API_KEY = ...
#    OPENAI_API_KEY = ...
```

### 🔐 Environment Secrets

In Streamlit Cloud, add to secrets.toml:

```toml
GOOGLE_API_KEY = "your_key_here"
OPENAI_API_KEY = "your_key_here"
ANTHROPIC_API_KEY = "your_key_here"
ENVIRONMENT = "production"
```

---

## Troubleshooting

### ❌ Common Issues & Solutions

**Issue**: `ModuleNotFoundError: No module named 'langchain'`

```bash
# Solution: Install dependencies
pip install -r requirements.txt

# Or individually
pip install langchain langgraph streamlit
```

**Issue**: `No module named 'dotenv'`

```bash
# Solution: Install python-dotenv
pip install python-dotenv
```

**Issue**: `404 models/gemini-pro is not found`

```bash
# Solution: Use supported model
# Run: python check_models_rest.py
# Update .env with gemini-2.5-pro or gemini-2.5-flash
GOOGLE_MODEL=gemini-2.5-pro
```

**Issue**: `API rate limit exceeded`

```
Solution:
1. Use Free API keys have rate limits (e.g., Gemini: 60 req/min)
2. Implement exponential backoff in retries
3. Upgrade to paid tier for production
4. Use API key pooling/rotation
```

**Issue**: `Streamlit keeps rerunning on every input`

```bash
# Solution: Use st.session_state properly
# Ensure state variables are initialized before use
if 'variable' not in st.session_state:
    st.session_state.variable = default_value
```

**Issue**: `OTP not sending` (in production)

```python
# Need Twilio configuration:
# 1. Sign up: https://www.twilio.com
# 2. Get: Account SID, Auth Token, Phone Number
# 3. Add to .env:
#    TWILIO_ACCOUNT_SID=...
#    TWILIO_AUTH_TOKEN=...
#    TWILIO_PHONE_NUMBER=...
```

### 🔍 Debugging

**Enable Debug Mode**:

```bash
# In .env
DEBUG=True

# In code
if os.getenv("DEBUG"):
    print(f"Debug: {variable}")
```

**Check Logs**:

```bash
# Streamlit logs
tail -f ~/.streamlit/logs/streamlit_error.log

# FastAPI logs
# Check terminal output where mock_services.py is running
```

**Inspect State**:

```python
# In master_agent.py or any agent
print(f"[DEBUG] Current state: {state}")
print(f"[DEBUG] Stage: {state.get('current_stage')}")
print(f"[DEBUG] Customer: {state.get('customer_id')}")
```

---

## Development Guidelines

### 📝 Code Style

**Follow PEP 8**:

```bash
pip install black pylint

# Format code
black src/

# Lint code
pylint src/
```

**Type Hints**:

```python
from typing import Dict, List, Optional, Any

def process_loan(state: LoanApplicationState, 
                amount: float) -> Dict[str, Any]:
    """Process loan with proper type hints"""
    pass
```

### 🧪 Adding New Features

**1. New Tool**:

```python
# Create: src/tools/my_tool.py
def my_tool_function(param: str) -> Dict:
    """
    Tool description
    
    Args:
        param: Parameter description
    
    Returns:
        Result dictionary
    """
    pass

# Import in agents
from src.tools.my_tool import my_tool_function
```

**2. New Agent**:

```python
# Create: src/agents/my_agent.py
class MyAgent:
    def __init__(self, model_name: Optional[str] = None):
        self.llm = get_llm(temperature=0.5, model=model_name)
        self.system_prompt = self._create_system_prompt()
    
    def _create_system_prompt(self) -> str:
        return """Your role definition"""
    
    def process(self, state: LoanApplicationState) -> Dict[str, Any]:
        """Main processing method"""
        pass

def create_my_agent() -> MyAgent:
    return MyAgent()
```

**3. Update Workflow**:

```python
# In src/workflow/graph.py
def create_loan_workflow():
    graph.add_node("my_agent", my_agent_process)
    graph.add_edge("previous", "my_agent", condition=...)
```

### 📚 Documentation

**Docstring Format** (Google Style):

```python
def function(arg1: str, arg2: int) -> Dict:
    """
    Brief description.
    
    Longer description if needed.
    
    Args:
        arg1: Description of arg1
        arg2: Description of arg2
    
    Returns:
        Description of return value:
        {
            "key": "value",
            ...
        }
    
    Raises:
        ValueError: When invalid input provided
    
    Example:
        >>> function("test", 5)
        {"success": True}
    """
    pass
```

### 🔄 Git Workflow

```bash
# Create feature branch
git checkout -b feature/my-feature

# Make changes
git add .

# Commit
git commit -m "feat: description of feature"

# Push
git push origin feature/my-feature

# Create Pull Request on GitHub
```

---

## Summary

This comprehensive guide covers:

✅ Complete project architecture and design
✅ Detailed setup and configuration instructions
✅ In-depth explanation of each agent and component
✅ Tool and utility documentation
✅ API integration details
✅ UI/UX layer specifications
✅ Testing methodologies
✅ Deployment options
✅ Troubleshooting guide
✅ Development guidelines

**To recreate this project**:

1. Follow the [Installation & Setup](#installation--setup) section
2. Configure [Environment Variables](#configuration)
3. Understand the [Multi-Agent System](#multi-agent-system)
4. Review the [Tools & Utilities](#tools--utilities)
5. Study the [Workflow & State Management](#workflow--state-management)
6. Launch via [Deployment](#deployment) section

For questions or issues, refer to [Troubleshooting](#troubleshooting) or consult the additional documentation in `docs/` directory.

---

**Last Updated**: November 9, 2025
**Project Status**: Active Development
**Version**: 1.0.0
