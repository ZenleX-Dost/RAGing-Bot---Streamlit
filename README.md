# RAGing Bot - Streamlit

A cloud-powered RAG (Retrieval-Augmented Generation) application using Streamlit and Google Gemini API for intelligent document question-answering.

## Features

- Intelligent document QA using Google Gemini 2.5 Flash model
- Support for PDF and DOCX file uploads
- Vector embeddings with HuggingFace transformers
- FAISS vector database for efficient similarity search
- Real-time chat interface with conversation history
- Session-based state management for seamless interactions

## Technology Stack

- Streamlit: Web application framework
- LangChain: LLM orchestration and RAG pipeline
- Google Gemini API: Large language model
- FAISS: Vector similarity search
- HuggingFace Embeddings: Document embedding
- Python-dotenv: Environment variable management

## Prerequisites

- Python 3.10 or higher
- Google API key with Gemini access
- 2GB+ available disk space (for embeddings model)

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd RAGing-Bot---Streamlit
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure API Key:
   - Create a `.env` file in the project root
   - Add your Google API key:
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```
   - Get your API key from https://makersuite.google.com/app/apikey

## Running the Application

Start the Streamlit app:
```bash
streamlit run app.py
```

The app will be available at:
- Local: http://localhost:8501
- Network: http://<your-ip>:8501

## Usage

1. Open the app in your browser
2. In the left sidebar, upload one or more PDF or DOCX files
3. Click "Process Documents" to prepare the documents for QA
4. In the main chat area, type your questions about the uploaded documents
5. The AI will retrieve relevant sections and provide answers based on document content

## Project Structure

```
RAGing-Bot---Streamlit/
├── app.py              # Main Streamlit application
├── rag_engine.py       # RAG pipeline and LLM integration
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (not tracked)
├── .env.example       # Example environment file
└── README.md          # This file
```

## Configuration

The application uses these main components:

- **Document Loaders**: PyPDFLoader for PDFs, Docx2txtLoader for Word documents
- **Text Splitter**: RecursiveCharacterTextSplitter with 1000 token chunks
- **Embeddings**: HuggingFace all-MiniLM-L6-v2 model
- **Vector Store**: FAISS for efficient semantic search
- **LLM**: Gemini 2.5 Flash for fast, accurate responses

## Security

- The `.env` file is excluded from version control via `.gitignore`
- Never commit API keys or sensitive information
- Use `.env.example` as a template for deployment
- API key is only loaded at application startup

## Troubleshooting

- If documents fail to process, ensure PDF/DOCX files are valid and not corrupted
- For slow responses, check your internet connection to Google API
- Clear Streamlit cache if experiencing issues: `streamlit cache clear`
- Verify API key has proper permissions for Gemini model access

## Performance Notes

- First document processing may take time while embedding model downloads
- Subsequent operations are cached for better performance
- Embedding model (all-MiniLM-L6-v2) is approximately 80MB
- Vector search typically completes in under 500ms

## License

This project is part of the RAGing Bot series. See LICENSE file for details.

## Support

For issues or questions, please create an issue on the repository.

