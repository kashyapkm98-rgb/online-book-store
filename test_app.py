#!/usr/bin/env python3
"""
Test script to debug the online book store application
"""

try:
    print("Importing bookstore app...")
    from bookstore.app import app
    print("App imported successfully!")
    
    print("Starting Flask application...")
    app.run(debug=True, host='0.0.0.0', port=5000)
    
except Exception as e:
    print(f"Error occurred: {e}")
    import traceback
    traceback.print_exc()
