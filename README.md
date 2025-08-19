SMART PLANT MONITORING SYSTEM

Abstract
The Smart Plant Monitoring System is an IoT-based project that enables real-time monitoring of plant
health parameters such as soil moisture, temperature, and humidity. Using an ESP8266 Wi-Fi board, the
system collects sensor data and transmits it to a mobile interface, allowing the user to manually control a
water pump. This approach ensures optimized water usage and promotes sustainable agriculture. The
system is suitable for both small-scale home gardening and large-scale agricultural fields.
1. Introduction
Agriculture and plant care often face challenges due to a lack of real-time monitoring of environmental
conditions. Overwatering or underwatering plants can lead to poor growth and reduced yield. The Smart
Plant Monitoring System addresses this issue by using sensors to measure soil moisture, temperature,
and humidity. Data is displayed in real-time on a mobile interface, empowering users to make informed
decisions. This system merges the concepts of electronics, IoT, and sustainability to create a practical
solution for plant care.
2. Problem Statement
Farmers and gardeners lack an efficient method to monitor plant health remotely. Traditional irrigation
methods often waste water and fail to adapt to changing environmental conditions. The need for a
cost-effective, scalable, and easy-to-use monitoring system is critical to improving plant health and
resource management.
3. Objectives
- Monitor soil moisture, temperature, and humidity in real-time.
- Allow manual control of a water pump via mobile interface.
- Reduce water wastage through informed irrigation decisions.
- Provide a scalable solution for both small and large agricultural setups.
4. Block Diagram
[Block Diagram Image Here]
5. Circuit Diagram
[Circuit Diagram Image Here]
6. Hardware Requirements
- ESP8266 Wi-Fi board
- Soil Moisture Sensor
- DHT11 Temperature and Humidity Sensor
- Relay Module
- Water Pump
- Power Supply (USB/5V)
7. Software Requirements
- Arduino IDE for programming ESP8266
- Mobile app or dashboard for data display and pump control
- Wi-Fi network for connectivity
8. Working Principle
The ESP8266 reads sensor values and transmits them to a mobile application through Wi-Fi. The user
monitors the live readings and decides whether to activate the pump. The relay module acts as a switch
between the pump and the power supply, enabling remote control via the app.
9. Applications
- Home gardening automation
- Greenhouse monitoring
- Large-scale farm irrigation management
- Educational IoT projects
10. Advantages
- Saves water by preventing over-irrigation
- Low-cost and scalable
- User-friendly interface
- Real-time monitoring from anywhere
11. Limitations
- Dependent on Wi-Fi connectivity
- Limited by range of sensors
- Manual decision-making may delay irrigation
12. Results
The prototype successfully measured soil moisture, temperature, and humidity, transmitting the data to a
mobile device in real time. The manual pump control feature worked efficiently, and the system was
stable throughout testing.
13. Conclusion
The Smart Plant Monitoring System is an effective, low-cost solution for improving plant care and
irrigation efficiency. It combines IoT, electronics, and sustainability to empower users with real-time
information and control.
14. Future Scope
- Add automatic pump triggering based on sensor data
- Integrate solar power for energy independence
- Enable cloud data logging for long-term analysis
- Add AI for predictive irrigation scheduling
15. References
1. ESP8266 Documentation – Espressif Systems
2. DHT11 Sensor Datasheet
3. Soil Moisture Sensor Module Guide
