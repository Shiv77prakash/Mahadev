# Real vs AI Detection with Blockchain

A web application that uses deep learning to detect AI-generated images and videos, and stores verified real media hashes on a blockchain for authenticity verification.

## Features

- **AI Detection**: Upload images or videos to check if they are real or AI-generated using a ResNet18-based CNN model.
- **Blockchain Storage**: Store hashes of verified real media on a simulated blockchain (can be upgraded to real Ethereum).
- **Batch Processing**: Support for multiple file uploads.
- **Modern UI**: Responsive, hackathon-ready interface with progress indicators and status badges.
- **API Endpoints**: RESTful APIs for integration with other applications.

## Tech Stack

- **Backend**: Python, Flask
- **AI/ML**: PyTorch, ResNet18 model
- **Blockchain**: Solidity (smart contract), Web3.py (for real integration)
- **Frontend**: HTML5, CSS3, JavaScript
- **Other**: Pillow for image processing, Hashlib for hashing

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/real-vs-ai-detection.git
   cd real-vs-ai-detection
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Train the model (optional, if you have dataset):
   ```bash
   python train_model.py
   ```

5. Run the app:
   ```bash
   python app.py
   ```

6. Open in browser: `http://localhost:5000`

## Usage

1. Upload an image or video file.
2. Click "Verify" to check if it's real or AI-generated.
3. If real, click "Store on Blockchain" to save its hash.

## Project Structure

- `app.py`: Main Flask application
- `model.py`: AI model loading and inference
- `blockchain.py`: Blockchain simulation/storage
- `train_model.py`: Model training script
- `contract/VideoHash.sol`: Solidity smart contract
- `templates/`: HTML templates
- `static/`: CSS and JS files
- `dataset/`: Training data (images/videos)

## Contributing

Contributions are welcome! Please fork the repo and submit a pull request.

## License

MIT License - see LICENSE file for details.

## Demo

[Add screenshots or video link here if available]

For hackathons, this project demonstrates AI ethics, blockchain for media authenticity, and full-stack development.