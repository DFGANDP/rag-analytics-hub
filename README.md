# Advanced Multi-Modal RAG System with Intelligent Routing

A sophisticated Retrieval-Augmented Generation (RAG) system that demonstrates advanced AI engineering capabilities, featuring intelligent query routing, multi-source data integration, and production-ready observability.

## 🚀 Key Features

### **Intelligent Query Routing**
- **Smart Router**: Automatically classifies queries into SQL, PDF, or fallback categories
- **Confidence Scoring**: Routes queries with confidence thresholds (0.6+) for optimal accuracy
- **Context-Aware Processing**: Different handling strategies based on query type

### **Multi-Source Data Integration**
- **SQL Database Integration**: PostgreSQL with Steam gaming data analysis
- **PDF Document Processing**: Market research reports with semantic search
- **Few-Shot Learning**: Dynamic SQL generation using example-based learning

### **Production-Ready Architecture**
- **LangGraph State Machine**: Robust workflow orchestration with error handling
- **Vector Database**: ChromaDB for efficient similarity search and retrieval
- **Observability**: Phoenix tracing for monitoring and debugging
- **Modular Design**: Clean separation of concerns with typed interfaces

## 🏗️ Technical Architecture

### **Core Technologies**
- **LangChain & LangGraph**: Advanced AI orchestration and workflow management
- **OpenAI Embeddings**: `text-embedding-3-large` for SQL examples, `text-embedding-3-small` for documents
- **DeepSeek LLM**: Cost-effective language model for generation tasks
- **ChromaDB**: High-performance vector database for embeddings storage
- **PostgreSQL**: Relational database for structured gaming data

### **System Components**

```mermaid
graph TD
    A[User Query] --> B[Router Node]
    B --> C{Query Type}
    C -->|SQL| D[Few-Shot Retrieval]
    C -->|PDF| E[Document Retrieval]
    C -->|Fallback| F[General Chat]
    D --> G[SQL Generation]
    G --> H[SQL Execution]
    H --> I[Synthesis]
    E --> I
    F --> J[End]
    I --> J
```

### **Data Processing Pipeline**

1. **PDF Processing**: 
   - Text extraction using `pdfplumber`
   - Intelligent chunking with `RecursiveCharacterTextSplitter`
   - Semantic embedding with overlap handling

2. **SQL Few-Shot Learning**:
   - Example-based query generation
   - Dynamic prompt construction
   - SQL validation and safety checks

3. **Vector Storage**:
   - Deduplication using SHA256 hashing
   - Incremental updates for efficiency
   - Metadata-rich document storage

## 📊 Performance Features

### **Efficient Retrieval**
- **Chunk Size Optimization**: 500 tokens with 50-token overlap
- **Smart Caching**: Prevents duplicate embeddings
- **Batch Processing**: Optimized for large document collections

### **Query Processing**
- **Multi-Modal Routing**: Handles quantitative (SQL) and qualitative (PDF) queries
- **Context Synthesis**: Combines retrieved information with LLM generation
- **Error Handling**: Graceful fallbacks for edge cases

## 🛠️ Installation & Setup

### **Prerequisites**
```bash
# Python 3.8+
pip install -r requirements.txt
```

### **Environment Configuration**
```bash
export OPENAI_API_KEY="your_openai_key"
export DeepSeek_KEY="your_deepseek_key"
```

### **Database Setup**
```python
# PostgreSQL connection
db_user = "your_user"
db_password = "your_password"
db_host = "localhost"
db_port = 5432
db_name = "your_database"
```

## 🎯 Use Cases Demonstrated

### **Gaming Market Analysis**
- **Steam Data Queries**: Top tags, publisher analysis, category insights
- **Market Research**: Financial projections, growth trends, market segmentation
- **Real-time Analytics**: Dynamic SQL generation for business intelligence

### **Document Intelligence**
- **Report Analysis**: Automated extraction from market research PDFs
- **Semantic Search**: Context-aware information retrieval
- **Citation Tracking**: Source attribution and verification

## 🔧 Technical Highlights

### **Advanced Prompt Engineering**
- **Few-Shot Learning**: Dynamic example selection for SQL generation
- **Context-Aware Routing**: Intelligent query classification
- **Multi-Language Support**: Polish and English processing

### **Production Monitoring**
- **Phoenix Integration**: Comprehensive tracing and observability
- **Error Tracking**: Detailed logging for debugging and optimization
- **Performance Metrics**: Query processing time and accuracy tracking

### **Scalability Features**
- **Incremental Updates**: Efficient vector store management
- **Batch Processing**: Optimized for large-scale data ingestion
- **Modular Architecture**: Easy to extend and maintain

## 📈 Business Value

This system demonstrates expertise in:
- **AI/ML Engineering**: Advanced RAG implementation with production considerations
- **Data Engineering**: Multi-source integration and processing pipelines
- **Software Architecture**: Scalable, maintainable system design
- **Domain Knowledge**: Gaming industry analytics and market research

## 🚀 Future Enhancements

- **Multi-Modal Support**: Image and video processing capabilities
- **Real-Time Updates**: Streaming data integration
- **Advanced Analytics**: Predictive modeling and trend analysis
- **API Development**: RESTful service architecture


## Examples

![Answers](img/answers.png)

### Pheonix dashobard

![pheonix](img/rag_phoenix.png)

![pheonix](img/rag_phoenix2.png)
---

*This project showcases demo of advanced AI engineering capabilities with a focus on production-ready RAG systems, intelligent query routing, and comprehensive data processing pipelines.*
