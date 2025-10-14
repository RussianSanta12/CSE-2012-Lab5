from flask import Flask, request, jsonify


# Define the Flask app
app = Flask(__name__)

subscribers = {}
stored_subject = "Weather Alert"

def home():
  return "Hello from Flask!"

@app.route('/', methods=['GET'])
def root():
  print(f"Hello at the root")
  return jsonify({'main endpoint':'Ack'})

@app.route('/list-subscribers', methods=['GET'])
def listSubscribers():
  return jsonify(subscribers)
# curl -X GET http://localhost:5000/list-subscribers
# Windows> curl -X POST -H "Content-Type: application/json" -d "{\"name\":\"Alice\",\"URI\":\"http://good.site.com\"}" http://localhost:5000/add-subscriber
# Windows> curl -X POST -H "Content-Type: application/json" -d "{\"name\":\"Alice\"}" http://localhost:5000/delete-subscriber
# Windows> curl -X POST -H "Content-Type: application/json" -d "{\"subject\":\"New Weather Alert\"}" http://localhost:5000/update-subject
@app.route('/add-subscriber', methods=['POST'])
def addSubscriber():
  data = request.json
  name = data.get('name')
  URI = data.get('URI')
  subscribers[name] = URI
  print(f"You entered: Name={name}, Address={URI}")
  return jsonify({'message': f'You sent name: {name} and address: {URI}'})

@app.route('/delete-subscriber', methods=['POST'])
def delete_subscriber():
  data = request.json
  name = data.get('name')
  if name in subscribers:
      del subscribers[name]
      return jsonify({'message': f'Subscriber {name} deleted successfully.'})
  else:
      return jsonify({'error': f'Subscriber {name} not found.'}), 404

@app.route('/update-subject', methods=['POST'])
def update_subject():
  global stored_subject
  data = request.json
  subject = data.get('subject')
  stored_subject = subject
  for name, uri in subscribers.items():
    print(f"Notifying {name} at {uri} about new subject: {stored_subject}")

  return jsonify({'message': f'Subject updated to: {stored_subject} and notifications sent.'})




if __name__ == '__main__':
  app.run(host='0.0.0.0', port=5000, debug=True)