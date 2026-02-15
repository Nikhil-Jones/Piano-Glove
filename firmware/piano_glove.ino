#include <Wire.h>
#include <MPU6050.h>

MPU6050 mpu;

// Configuration
int fingers[5] = {2, 3, 4, 5, 6}; // finger pins (D2-D6)
int currentScale = 1; // default scale (1-4)
bool fingerPressed[5] = {false, false, false, false, false}; // debounce tracking
unsigned long lastPress[5] = {0, 0, 0, 0, 0}; // timing for debounce
const int DEBOUNCE_DELAY = 200; // milliseconds

// MPU6050 calibration values (adjust these after calibration)
int16_t accelX_offset = 0;
int16_t accelY_offset = 0;
int16_t accelZ_offset = 0;

void setup() {
  Serial.begin(9600);
  
  // MPU6050 initialization
  Wire.begin();
  mpu.initialize();
  
  if (!mpu.testConnection()) {
    Serial.println("ERROR: MPU6050 connection failed!");
    while(1); // halt execution
  } else {
    Serial.println("MPU6050 connected successfully");
  }
  
  // Configure finger sensor pins
  for (int i = 0; i < 5; i++) {
    pinMode(fingers[i], INPUT_PULLUP);
  }
  
  // Calibrate MPU6050 (keep glove flat during startup)
  calibrateMPU6050();
  
  Serial.println("Piano Glove ready!");
  Serial.println("Scales: Flat=1, Tilt-Left=2, Forward=3, Backward=4");
}

void loop() {
  updateScale();
  checkFingers();
  delay(10); // small delay for stability
}

void calibrateMPU6050() {
  Serial.println("Calibrating MPU6050... Keep glove flat!");
  delay(2000);
  
  long sumX = 0, sumY = 0, sumZ = 0;
  const int samples = 100;
  
  for (int i = 0; i < samples; i++) {
    int16_t ax, ay, az;
    mpu.getAcceleration(&ax, &ay, &az);
    sumX += ax;
    sumY += ay;
    sumZ += az;
    delay(10);
  }
  
  accelX_offset = sumX / samples;
  accelY_offset = sumY / samples;
  accelZ_offset = (sumZ / samples) - 16384; // 16384 = 1g in MPU6050 scale
  
  Serial.println("Calibration complete!");
}

void updateScale() {
  int16_t ax, ay, az;
  mpu.getAcceleration(&ax, &ay, &az);
  
  // Apply calibration offsets
  ax -= accelX_offset;
  ay -= accelY_offset;
  az -= accelZ_offset;
  
  // Scale detection based on tilt (adjust thresholds as needed)
  int newScale = currentScale;
  
  if (abs(ax) > abs(ay)) {
    // Primary tilt is in X direction
    if (ax > 8000) newScale = 2;      // tilt right
    else if (ax < -8000) newScale = 1; // tilt left
  } else {
    // Primary tilt is in Y direction
    if (ay > 8000) newScale = 3;      // forward
    else if (ay < -8000) newScale = 4; // backward
  }
  
  if (newScale != currentScale) {
    currentScale = newScale;
    Serial.print("SCALE_CHANGE:");
    Serial.println(currentScale);
  }
}

void checkFingers() {
  unsigned long currentTime = millis();
  
  for (int i = 0; i < 5; i++) {
    bool isPressed = (digitalRead(fingers[i]) == LOW);
    
    if (isPressed && !fingerPressed[i] && 
        (currentTime - lastPress[i] > DEBOUNCE_DELAY)) {
      // Finger just pressed
      fingerPressed[i] = true;
      lastPress[i] = currentTime;
      playNote(i + 1);
    } else if (!isPressed) {
      // Finger released
      fingerPressed[i] = false;
    }
  }
}

void playNote(int note) {
  // Send "NOTE:scale:note" to laptop
  Serial.print("NOTE:");
  Serial.print(currentScale);
  Serial.print(":");
  Serial.println(note);
}