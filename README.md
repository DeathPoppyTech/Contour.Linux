## Contour for Linux (Source Setup)

To run Contour directly from the source code without compiling a heavy binary package, open your terminal and run the following command block:

```bash
# 1. Clone the repository framework
git clone [https://github.com/yourusername/Contour.git](https://github.com/yourusername/Contour.git)
cd Contour

# 2. Install the native GTK and WebKit system dependencies
sudo apt update
sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-3.0 gir1.2-webkit2-4.1

# 3. Give execution permissions and launch the app
chmod +x launcher.py
./launcher.py
