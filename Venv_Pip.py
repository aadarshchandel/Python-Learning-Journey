#for create virtual environ
# python -m venv venv
#Activat it:
#Windows: venv\Scripts\activate
#macOS/linux: source venv/bin/activate

#Once activated your shell prompt shows (venv)
#Install packages inside the isolated environment
#pip install requests
#pip install pandas=2.2.0 # specific version 
#pip install "numpy>=1.20" #version range

#List of installed pacakages
#pip list
#pip shows requests

# save current dependencies to a file 
#pip  freeze > requirements.txt

#Install all dependencies from a requirements file(e.g. on a new machine)
#pip install -r requirements.txt

#uninstall a pacakage
#pip uninstall requests

#Deactive the environment when done 
#deactivate
#Ex requirements.txt content:
# requests==2.31.0
# pandas==2.2.0
# numpy>=1.20