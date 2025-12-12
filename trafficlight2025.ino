int redpin = 11;   
int greenpin = 10;  
int buttonPin = 13;

bool mode = false;     // false = fade, true = fast switch
bool lastButton = HIGH;
unsigned long lastDebounce = 0;
const unsigned long debounceDelay = 50;

void setup() { 
    pinMode(redpin, OUTPUT); 
    pinMode(greenpin, OUTPUT); 
    pinMode(buttonPin, INPUT_PULLUP); // knapp mellan pin13 och GND
} 

void loop() {

    // --- Läs knapp med debounce ---
    bool reading = digitalRead(buttonPin);

    if (reading != lastButton) {
        lastDebounce = millis();
    }

    if ((millis() - lastDebounce) > debounceDelay) {
        // knapptryck när pin går LOW
        if (reading == LOW && lastButton == HIGH) {
            mode = !mode;   // byt läge!
        }
    }

    lastButton = reading;

    // --- Kör valt läge ---
    if (!mode) {
        // ★ LÄGE 1: Fade mellan röd och grön ★
        for(int val = 255; val > 0; val--) {  
            analogWrite(redpin, val);          
            analogWrite(greenpin, 255 - val);  
            delay(15);
        }
        for(int val = 0; val < 255; val++) {  
            analogWrite(redpin, val);          
            analogWrite(greenpin, 255 - val);  
            delay(15);
        }
    } else {
        // ★ LÄGE 2: Fast grön eller röd ★
        analogWrite(redpin, 0);      // röd av
        analogWrite(greenpin, 255);  // grön på
        delay(20);
    }
}
