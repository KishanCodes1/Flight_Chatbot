import random
from flask import Flask, request, jsonify, send_from_directory

routes = ["delhi to mumbai","mumbai to delhi","goa to mumbai","mumbai to goa","kolkata to goa","kolkata to delhi","bangalore to delhi","delhi to bangalore","bangalore to goa","bangalore to kota","darjeeling to mumbai","siliguri to goa"]

flight = ["air india","indigo","vistara","spicejet"]

app = Flask(__name__)

def get_response(user_input):
    user_input = user_input.lower()

    if user_input == "bye":
        return "Goodbye! Have a nice day ☺️"

    elif user_input == 'hi':
        return "Hey! Type 'book flight', 'ticket enquiry', or 'help'"

    elif user_input == 'ticket enquiry':
        return ("Enter your query:\n"
                "1. How to check flight/PNR status?\n"
                "2. Direct or stopover?\n"
                "3. Meaning of RQ, OK, SA")

    elif ("flight status" in user_input or "pnr status" in user_input):
        return "You can check PNR on airline websites or apps like Goibibo."

    elif ("direct" in user_input or "stopover" in user_input):
        return "Direct flight may have stops, connecting requires plane change."

    elif user_input == "book flight":
        return "Enter route like: \n\tdelhi to mumbai\n\t","mumbai to delhi\n\t","goa to mumbai\n\t","mumbai to goa\n\t","kolkata to goa\n\t","kolkata to delhi\n\t","bangalore to delhi\n\t","delhi to bangalore\n\t","bangalore to goa\n\t","bangalore to kota\n\t","darjeeling to mumbai\n\t","siliguri to goa\n\t"

    elif user_input in routes:
        return "Choose airline: air india, indigo, vistara, spicejet"

    elif user_input in flight:
        return "Choose class: economy or business_class"

    elif "economy" in user_input:
        return f"Price: ₹{random.randint(4000,8000)}"

    elif "business_class" in user_input:
        return f"Price: ₹{random.randint(15000,30000)}"

    elif user_input == "help":
        return "You can ask about booking or documents"

    elif "modify" in user_input:
        return "Yes, booking can be modified depending on airline policy"

    elif "documents" in user_input:
        return "Domestic: Aadhaar/PAN | International: Passport, Visa"
    
    elif ("rq" in user_input or "ok" in user_input or "sa" in user_input):
        return "OK: confirmed | RQ: requested | SA: standby"

    else:
        return "Sorry, I didn't understand."
    



@app.route("/")
def home():
    return send_from_directory('.', 'html.html')


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message")
    response = get_response(user_message)
    return jsonify({"reply": response})


if __name__ == "__main__":
    print("Chatbot running at http://127.0.0.1:5000")
    app.run(debug=True)