import os
from app import create_app
print("Current working dir:",os.getcwd())

app=create_app()

if __name__=='__main__':
    print("running on flask app on http://127.0.0.1:5000/")
    app.run(host='127.0.0.1',port=5000,debug=True)



