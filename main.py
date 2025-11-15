import os
import sys

# Add the application directory to the path so we can import the package
sys.path.append(os.path.dirname(__file__))

from AI_Guide_App.app import AIGuideApp

if __name__ == '__main__':
    AIGuideApp().run()