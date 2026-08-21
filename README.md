# NexaHome AI Customer Support

NexaHome AI Customer Support is a multi-agent AI customer-support system that provides grounded answers to customer queries using an intent-based agent architecture, Retrieval-Augmented Generation (RAG), FAISS semantic search, and Google Gemini.

The system is designed around a fictional smart-home company, NexaHome, and uses a company knowledge base containing product, pricing, warranty, shipping, refund, installation, FAQ, and user-manual documents.

---

## Features

- User authentication
- AI-powered customer support chat
- Intent classification
- Multi-agent routing
- Specialized customer-support agents
- Retrieval-Augmented Generation (RAG)
- PDF-based knowledge base
- Semantic search using FAISS
- Sentence Transformer embeddings
- Grounded Gemini responses
- Source/citation display
- Human-support escalation
- Local fallback responses
- Conversation history
- Responsive web interface
- Error handling and fallback support

---

## System Architecture

```text
Customer
   |
   v
React Frontend
   |
   v
FastAPI Backend
   |
   v
Intent Detection
   |
   v
Agent Router
   |
   +------------------+
   |        |         |
   v        v         v
Billing  Product   Technical
Agent    Agent     Agent
   |
   +------------------+
   |        |         |
   v        v         v
Complaint FAQ    Other Agents
Agent    Agent
   |
   v
RAG Pipeline
   |
   +----------------------+
   |                      |
   v                      v
PDF Knowledge Base   Query Embedding
   |                      |
   v                      v
Chunking              FAISS Search
   |                      |
   +----------+-----------+
              |
              v
       Relevant Context
              |
              v
        Google Gemini
              |
              v
       Final Response
              |
              v
       Frontend Chat UI


Technology Stack
Frontend
React.js
JavaScript
HTML5
CSS3
Responsive CSS
Backend
Python
FastAPI
Uvicorn
AI / NLP
Google Gemini
Sentence Transformers
all-MiniLM-L6-v2
Intent classification
Multi-agent routing
RAG
PyMuPDF
Text chunking
Sentence Transformer embeddings
FAISS
Semantic retrieval
Database
MongoDB
Development Tools
VS Code
Git
GitHub
Python virtual environment
npm
Project Structure
customer-support-ai/
│
├── backend/
│   │
│   ├── agents/
│   │   ├── billing.py
│   │   ├── complaint.py
│   │   ├── faq.py
│   │   ├── order.py
│   │   ├── product.py
│   │   ├── technical.py
│   │   ├── router.py
│   │   ├── intent_classifier.py
│   │   └── ...
│   │
│   ├── api/
│   │
│   ├── database/
│   │
│   ├── models/
│   │
│   ├── rag/
│   │   ├── pdf_loader.py
│   │   ├── chunker.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── faiss_retriever.py
│   │   ├── retriever.py
│   │   └── documents.py
│   │
│   ├── services/
│   │   └── agent_service.py
│   │
│   ├── dependencies/
│   ├── utils/
│   └── main.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── .gitignore
│
├── knowledge_base/
│   ├── faq.pdf
│   ├── products.pdf
│   ├── pricing.pdf
│   ├── refund_policy.pdf
│   ├── shipping_policy.pdf
│   ├── warranty.pdf
│   ├── installation_guide.pdf
│   └── user_manual.pdf
│
├── vector_store/
│   ├── nexahome.index
│   └── chunks.pkl
│
└── README.md
Knowledge Base

The system uses a fictional NexaHome company knowledge base.

The knowledge base contains:

FAQ
Products
Pricing
Refund and return policy
Shipping and delivery policy
Warranty policy
Installation guide
User manual

These documents are processed before being used by the RAG pipeline.

The assignment specifically requires a company knowledge base containing documents such as FAQ, User Manual, Refund Policy, Shipping Policy, Warranty, Pricing, Products, and Installation Guide.

RAG Pipeline

The RAG pipeline follows these steps:

Knowledge Base PDFs
        |
        v
PDF Text Extraction
        |
        v
Text Chunking
        |
        v
Sentence Transformer Embeddings
        |
        v
FAISS Vector Index
        |
        v
User Query
        |
        v
Query Embedding
        |
        v
Semantic Retrieval
        |
        v
Top Relevant Chunks
        |
        v
Gemini
        |
        v
Grounded Customer Response

The project uses:

Embedding Model:
sentence-transformers/all-MiniLM-L6-v2


Vector Store:
FAISS


Embedding Dimension:
384

The assignment recommends sentence-transformers/all-MiniLM-L6-v2 and FAISS as supported choices.

AI Agent Architecture

The system contains specialized agents for different customer-support categories.

Billing Agent

Handles:

Payment issues
Billing
Invoices
Transfer-related problems
Payment failures
Product Agent

Handles:

Product information
Pricing
Product availability
Product-related questions
Technical Support Agent

Handles:

Installation
Technical errors
Device issues
Connection problems
Troubleshooting
Complaint Agent

Handles:

Complaints
Refund-related complaints
Escalation
Customer dissatisfaction
FAQ Agent

Handles:

General questions
Account-related questions
Company policies
Frequently asked questions
Order Agent

Handles:

Order status
Delivery
Shipment tracking
Delivery issues

The assignment requires intent detection, an agent router, and specialized Billing, Technical, Product, Complaint, and FAQ agents.

LLM Integration

Google Gemini is used to generate the final customer-facing response.

The retrieved knowledge-base context is provided to Gemini together with the user's query.

The prompt instructs the model to:

Use the knowledge base as the factual source
Avoid unsupported information
Answer only the current question
Avoid unrelated product information
Keep responses concise
Recommend customer support when the available information is insufficient
Avoid exposing internal implementation details

A local fallback mechanism is also available when Gemini cannot generate a response.

Human Support Escalation

The system detects requests such as:

"I want to talk to a human"
"I want a human agent"
"Speak to a representative"
"Escalate this issue"

Such requests are directly marked for escalation to NexaHome Customer Support.

The system also detects escalation recommendations in generated responses.

Setup Instructions
1. Clone the repository
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd customer-support-ai
2. Backend Setup

Open a terminal in the backend directory:

cd backend

Create a virtual environment:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt
3. Environment Variables

Create a .env file in the project root.

GEMINI_API_KEY=your_gemini_api_key

Do not commit .env or API keys to GitHub.

4. Build the Vector Store

After adding or modifying knowledge-base PDFs, rebuild the FAISS vector store:

cd backend
python -m rag.vector_store

A successful build generates:

vector_store/
├── nexahome.index
└── chunks.pkl
5. Test RAG Retrieval

Run:

python -m rag.test_retriever

This tests semantic retrieval against the NexaHome knowledge base.

6. Start the Backend

From the backend directory:

uvicorn main:app --reload

The FastAPI backend will start locally.

7. Frontend Setup

Open another terminal:

cd frontend

Install dependencies:

npm install

Start the development server:

npm run dev

Open the local frontend URL displayed by Vite.

Example Queries
Product Pricing
What is the price of NexaBulb Pro?

Expected information:

NexaBulb Pro — INR 1,499
Delivery
How long does delivery take?

Expected information:

3–7 business days
Warranty
What is the warranty for NexaLock?

Expected information:

2 years
Refund
I want a refund for my NexaSense.

The system retrieves the refund policy and provides the relevant refund requirements.

Technical Support
My NexaBulb Pro cannot connect.

The system retrieves relevant installation and troubleshooting information.

Human Escalation
I want to speak to a human.

The system escalates the request to NexaHome Customer Support.

Testing

The project was tested at multiple levels.

RAG Retrieval Testing

The retrieval system was tested using queries related to:

Password reset
Card/order delivery
Refunds
Delivery time
Warranty
Product pricing
Device connectivity

The rebuilt vector store currently contains:

Total chunks: 25
Embedding dimension: 384
FAISS vectors: 25
End-to-End Testing

The frontend chat interface was tested with NexaHome queries covering:

Product pricing
Delivery information
Refund requests
Product warranty
Technical troubleshooting
Human-support escalation
Security

Sensitive configuration values are stored in environment variables.

The following files should not be committed:

.env
.env.*
node_modules/
dist/
__pycache__/
*.log
Future Enhancements

Possible future improvements include:

Voice-enabled customer support
Multilingual support
Sentiment-based routing
Automatic ticket creation
Email/WhatsApp integration
AI-generated conversation summaries
Knowledge-base management dashboard
Customer satisfaction analytics

These are enhancement ideas identified in the project brief rather than mandatory Version 1 functionality.
```
