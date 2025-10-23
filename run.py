#!/usr/bin/env python
"""
Simple script to run the Flask application locally
"""
from app import app

if __name__ == '__main__':
    print("Starting YouTube Transcriber API...")
    print("API will be available at http://localhost:5000")
    print("\nEndpoints:")
    print("  GET /v1/transcripts?id=VIDEO_ID&lang=LANG_CODE")
    print("  GET /v1/metadata?id=VIDEO_ID")
    print("  GET /v1/translations?id=VIDEO_ID&lang=LANG_CODE")
    print("\nPress CTRL+C to stop the server\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
