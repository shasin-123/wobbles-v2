#include<Wire.h>
const int MPU=0X68;
int16_t AcX, AcY, AcZ, Tmp, GyX, GyY, GyZ;
void setup() {
  // put your setup code here, to run once:
  Wire.begin();
  Wire.beginTransmission(MPU);
  Wire.write(0x6B);
  Wire.write(0);
  Wire.endTransmission(true);
  Serial.begin(9600);

}
void loop() {
  // put your main code here, to run repeatedly:
  Wire.beginTransmission(MPU);
  Wire.write(0x3B);
  Wire.endTransmission(false);
  Wire.requestFrom(MPU, 12, true);
  AcX = Wire.read()<<8|Wire.read();
  AcY = Wire.read()<<8|Wire.read();
  AcZ = Wire.read()<<8|Wire.read();
  GyX = Wire.read()<<8|Wire.read();
  GyY = Wire.read()<<8|Wire.read();
  GyZ = Wire.read()<<8|Wire.read();
  
  // Serial.print("Accelerometer: ");
 Serial.print("AcX:"); Serial.print(AcX);
 Serial.print(",");
 Serial.print("AcY:"); Serial.print(AcY);
 Serial.print(",");
 Serial.print("AcZ:"); Serial.print(AcZ);
 Serial.print(",");
 



  // Serial.print("Gyroscope: ");
 Serial.print("GyX:"); Serial.print(GyX);
 Serial.print(",");
 Serial.print("GyY:"); Serial.print(GyY);
 Serial.print(",");
 Serial.print("GyZ:"); Serial.print(GyZ);
 Serial.println();
  delay(50);



}
