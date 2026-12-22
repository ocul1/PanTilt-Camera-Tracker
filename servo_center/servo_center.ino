#include <Servo.h>

Servo axis1;

void setup()
{
    axis1.attach(9);
    axis1.write(90);
}

void loop()
{
}