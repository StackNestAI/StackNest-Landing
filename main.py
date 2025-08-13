#!/usr/bin/env python3
"""
Simple HTTP server for serving the Stacknest landing page static files.
This is specifically designed for Replit deployment.
"""
import http.server
import socketserver
import os
import sys

def main():
    """Start the HTTP server."""
    # Set the port for the server
    PORT = 5000
    
    # Change to the directory containing the HTML files
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Use the simple HTTP request handler
    Handler = http.server.SimpleHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
            print(f"Serving Stacknest landing page at http://0.0.0.0:{PORT}/")
            print("Press Ctrl+C to stop the server")
            httpd.serve_forever()
    except OSError as e:
        if e.errno == 98:  # Address already in use
            print(f"Port {PORT} is already in use. Server may already be running.")
            sys.exit(1)
        else:
            print(f"Error starting server: {e}")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\nServer stopped.")
        sys.exit(0)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()