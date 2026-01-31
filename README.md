# Sifaris Patra - Document Automation System

A FastAPI-based web application for automating Nepali Sifaris Patra (recommendation letter) generation with PDF export capabilities.

## Features

- 📝 **Web-based Form**: Clean, Bootstrap-styled interface with Nepali language support
- 👁️ **Live Preview**: Verify document content before generating PDF
- 📥 **PDF Generation**: High-quality PDF output with proper Nepali Unicode font rendering
- 🐳 **Docker Support**: Containerized deployment with all dependencies included
- 🎨 **Professional Design**: Modern, responsive UI with gradient styling

## Technology Stack

- **Backend**: FastAPI + Uvicorn
- **Template Engine**: Jinja2
- **PDF Generation**: WeasyPrint
- **Frontend**: Bootstrap 5 + Custom CSS
- **Fonts**: Noto Sans/Serif Devanagari
- **Containerization**: Docker + Docker Compose

## Quick Start

### Using Docker (Recommended)

1. **Build and run the application**:
   ```bash
   docker-compose up --build
   ```

2. **Access the application**:
   Open your browser to [http://localhost:8000](http://localhost:8000)

3. **Stop the application**:
   ```bash
   docker-compose down
   ```

### Manual Setup (Without Docker)

1. **Install system dependencies** (Ubuntu/Debian):
   ```bash
   sudo apt-get update
   sudo apt-get install -y libpango-1.0-0 libpangocairo-1.0-0 libcairo2 \
                           libgdk-pixbuf2.0-0 shared-mime-info libffi-dev \
                           fonts-noto-sans fonts-noto-serif
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

4. **Access the application**:
   Open your browser to [http://localhost:8000](http://localhost:8000)

## Usage

1. **Fill the Form**: Enter all required information in Nepali
   - Document details (Date, Chalani No)
   - Recipient information
   - Applicant details
   - Land information
   - Officer details

2. **Preview**: Click "पूर्वावलोकन गर्नुहोस्" to see the rendered document

3. **Download PDF**: Click "PDF डाउनलोड गर्नुहोस्" to generate and download the PDF

## Project Structure

```
sifaris-automation/
├── main.py                 # FastAPI application
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose configuration
├── templates/             # Jinja2 templates
│   ├── index.html        # Input form
│   ├── preview.html      # Preview page
│   └── sifaris_1.html    # Sifaris document template
└── static/               # Static assets
    └── css/
        └── style.css     # Custom styles
```

## API Endpoints

- `GET /` - Display input form
- `POST /preview` - Render document preview
- `POST /download` - Generate and download PDF

## Font Support

The application uses Noto fonts for proper Nepali/Devanagari Unicode rendering:
- Noto Sans Devanagari
- Noto Serif Devanagari

These fonts are automatically installed in the Docker container.

## Development

To modify the application with hot reload:

1. Start the container:
   ```bash
   docker-compose up
   ```

2. Edit files in your local directory - changes will be reflected immediately

## Troubleshooting

**PDF fonts not rendering correctly?**
- Ensure Noto fonts are installed
- Check font cache: `fc-cache -f -v`
- Verify fonts: `fc-list | grep -i noto`

**Container won't start?**
- Check logs: `docker-compose logs -f`
- Rebuild: `docker-compose up --build --force-recreate`

## License

MIT License - Feel free to use and modify as needed.
