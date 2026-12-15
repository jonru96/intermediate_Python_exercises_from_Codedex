sent_message = 'Hey there! This is a secret message.'

with open('sent_message.txt', 'w') as file:
  file.write(sent_message)
with open('sent_message.txt', 'r+') as file:
  # Read the sent message from the file
  original_message = file.read()
      
  # Move the cursor to the beginning of the file
  file.seek(0)
 # file.truncate(1) si lo pongo aquí, 1. El truncate(1) deja una letra. Con un número entre paréntesis, truncate recorta el fichero para que mida ese número de caracteres. Con 1 se queda la H de "Hey", y luego tu write escribe encima. Aquí no se nota, pero es un fallo escondido. Está antes del write. El resultado final sí sería correcto, pero te lo explico igualmente: sin número, truncate() corta desde el cursor. Si lo pones justo después de seek(0), el cursor está al principio y vacía todo el fichero. Después escribes el mensaje nuevo en un fichero vacío. Funciona, pero es mejor entender la otra opción.
  # Modify the message to simulate unsending
  unsent_message = 'This message has been unsent.'
  file.write(unsent_message)
  file.truncate()  # Truncate the file to remove any remaining content after the new message