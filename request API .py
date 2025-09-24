import requests

response = requests.get('https://www.ram.com.br/picapes/3500.html')
status = response.status_code
if status == 200:
   print ("seu site está correto!")
else: 
    
    print ("solicitição invalida")
